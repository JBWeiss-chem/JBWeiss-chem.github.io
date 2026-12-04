#!/usr/bin/env python3
"""Add new publications from an ORCID record to _bibliography/papers.bib.

Run weekly by .github/workflows/update-publications.yml; can also be run by hand:

    python3 bin/orcid_sync.py                # update _bibliography/papers.bib
    python3 bin/orcid_sync.py --dry-run      # only report what would be added

Rules:
  * Only works with a DOI are considered; metadata comes from Crossref.
  * Excluded: Zenodo records (DOI 10.5281/...) and the German edition of
    Angewandte Chemie (DOI 10.1002/ange...; the International Edition, 10.1002/anie..., is kept).
  * Preprints (e.g. ChemRxiv) are added only if no published version with a similar title
    exists, and only their newest version.
  * Entries already in papers.bib (same DOI or near-identical title) are skipped, so manual
    edits to existing entries are never overwritten.
Uses only the Python standard library.
"""

import argparse
import difflib
import json
import re
import sys
import unicodedata
import urllib.request

ORCID_ID = "0000-0002-8249-0749"
BIB_PATH = "_bibliography/papers.bib"
USER_AGENT = "academic-website-orcid-sync/1.0"

EXCLUDED_DOI_PREFIXES = (
    "10.5281/",  # Zenodo
    "10.1002/ange.",  # Angewandte Chemie, German edition
)
PREPRINT_DOI_PREFIXES = ("10.26434/", "10.48550/", "10.1101/", "10.31219/", "10.20944/")
TITLE_SIMILARITY = 0.85

# Journal abbreviations (ISO 4 / CASSI) for the venue badge. Journals not listed fall back to
# Crossref's short journal title; add new journals here when they first appear.
ABBR = {
    "Angewandte Chemie International Edition": "Angew. Chem. Int. Ed.",
    "Nature Materials": "Nat. Mater.",
    "Journal of the American Chemical Society": "J. Am. Chem. Soc.",
    "Nature Chemistry": "Nat. Chem.",
    "Advanced Functional Materials": "Adv. Funct. Mater.",
    "Nature Synthesis": "Nat. Synth.",
    "APL Materials": "APL Mater.",
    "Nature Communications": "Nat. Commun.",
    "Chemical Science": "Chem. Sci.",
    "Advanced Materials": "Adv. Mater.",
    "Chemistry of Materials": "Chem. Mater.",
    "Inorganic Chemistry": "Inorg. Chem.",
    "Chemical Communications": "Chem. Commun.",
    "Journal of Materials Chemistry A": "J. Mater. Chem. A",
    "Chemistry – A European Journal": "Chem. Eur. J.",
    "Dalton Transactions": "Dalton Trans.",
    "Nature": "Nature",
    "Science": "Science",
}


def get_json(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def norm_title(title):
    title = unicodedata.normalize("NFKD", title or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", re.sub(r"<[^>]+>", "", title)).strip()


def similar(a, b):
    return difflib.SequenceMatcher(None, norm_title(a), norm_title(b)).ratio() >= TITLE_SIMILARITY


def preprint_base(doi):
    """'10.26434/chemrxiv-2025-9m70m-v2' and '.../chemrxiv.15000963/v2' -> DOI without version."""
    return re.sub(r"([-/]v\d+)$", "", doi)


def preprint_version(doi):
    m = re.search(r"[-/]v(\d+)$", doi)
    return int(m.group(1)) if m else 1


def orcid_works(orcid_id):
    data = get_json(f"https://pub.orcid.org/v3.0/{orcid_id}/works")
    works = []
    for group in data.get("group", []):
        for summary in group.get("work-summary", []):
            ids = (summary.get("external-ids") or {}).get("external-id") or []
            doi = next((i["external-id-value"] for i in ids if i.get("external-id-type") == "doi"), None)
            if not doi:
                continue
            doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi.strip()).lower()
            title = ((summary.get("title") or {}).get("title") or {}).get("value", "")
            works.append({"doi": doi, "title": title, "type": summary.get("type", "")})
            break  # one summary per group is enough
    return works


def existing_entries(bib_text):
    dois = {d.strip().lower() for d in re.findall(r"^\s*doi\s*=\s*\{([^}]*)\}", bib_text, flags=re.M | re.I)}
    titles = re.findall(r"^\s*title\s*=\s*\{(.*)\},?\s*$", bib_text, flags=re.M | re.I)
    keys = set(re.findall(r"^@\w+\{([^,]+),", bib_text, flags=re.M))
    return dois, titles, keys


def bib_escape(text):
    text = re.sub(r"<[^>]+>", "", text or "")
    return text.replace("‐", "-").replace("‑", "-").replace("&", r"\&").replace("%", r"\%")


def make_entry(meta, doi, keys, preprint):
    authors = meta.get("author", [])
    first_family = authors[0].get("family", "anon") if authors else "anon"
    year = (meta.get("issued", {}).get("date-parts") or [[None]])[0][0] or ""
    title = (meta.get("title") or [""])[0]
    first_word = re.sub(r"[^a-z]", "", norm_title(title).split(" ")[0] if title else "")
    base_key = re.sub(r"[^a-z-]", "", unicodedata.normalize("NFKD", first_family.replace("ß", "ss")).encode("ascii", "ignore").decode().lower())
    key = f"{base_key}{year}{first_word}"
    while key in keys:
        key += "b"
    keys.add(key)

    journal = (meta.get("container-title") or [""])[0]
    if journal.startswith("Angewandte Chemie"):
        journal = "Angewandte Chemie International Edition"
    if preprint and not journal:
        journal = meta.get("institution", [{}])[0].get("name", "") if meta.get("institution") else ""
        journal = journal or ("ChemRxiv" if doi.startswith("10.26434/") else "Preprint")
    abbr = ABBR.get(journal) or (meta.get("short-container-title") or [""])[0] or ("Preprint" if preprint else "")

    author_str = " and ".join(
        bib_escape(f"{a.get('family', '')}, {a.get('given', '')}".strip(", ")) if a.get("family") else bib_escape(a.get("name", ""))
        for a in authors
    )
    fields = [("abbr", abbr), ("title", bib_escape(title)), ("author", author_str), ("journal", bib_escape(journal))]
    if meta.get("volume"):
        fields.append(("volume", meta["volume"]))
    if meta.get("issue"):
        fields.append(("number", meta["issue"]))
    pages = meta.get("page") or meta.get("article-number")
    if pages:
        fields.append(("pages", pages.replace("-", "--")))
    fields += [("year", str(year)), ("doi", doi), ("bibtex_show", "true")]
    entry_type = "misc" if preprint else "article"
    body = "\n".join(f"  {name:<17} = {{{value}}}," for name, value in fields if value)
    return f"@{entry_type}{{{key},\n{body}\n}}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--orcid", default=ORCID_ID)
    parser.add_argument("--bib", default=BIB_PATH)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    bib_text = open(args.bib, encoding="utf-8").read()
    have_dois, have_titles, keys = existing_entries(bib_text)

    works = [w for w in orcid_works(args.orcid) if not w["doi"].startswith(EXCLUDED_DOI_PREFIXES)]
    is_preprint = lambda w: w["type"] == "preprint" or w["doi"].startswith(PREPRINT_DOI_PREFIXES)
    published = [w for w in works if not is_preprint(w)]
    preprints = {}
    for w in filter(is_preprint, works):  # keep only the newest version of each preprint
        base = preprint_base(w["doi"])
        if base not in preprints or preprint_version(w["doi"]) > preprint_version(preprints[base]["doi"]):
            preprints[base] = w

    candidates = [(w, False) for w in published] + [(w, True) for w in preprints.values()]
    known_titles = list(have_titles)
    new_entries = []
    for work, preprint in candidates:
        if work["doi"] in have_dois or any(similar(work["title"], t) for t in known_titles):
            continue
        if preprint and any(similar(work["title"], p["title"]) for p in published):
            continue  # the published version is (or will be) listed instead
        try:
            meta = get_json(f"https://api.crossref.org/works/{work['doi']}")["message"]
        except Exception as exc:  # keep going; the work is retried next week
            print(f"skip {work['doi']}: Crossref lookup failed ({exc})", file=sys.stderr)
            continue
        if preprint and any(similar((meta.get("title") or [""])[0], t) for t in known_titles):
            continue
        new_entries.append(make_entry(meta, work["doi"], keys, preprint))
        known_titles.append((meta.get("title") or [work["title"]])[0])
        print(f"new: {work['doi']}  {work['title'][:90]}")

    if not new_entries:
        print("No new publications.")
        return
    if args.dry_run:
        print("".join("\n" + e for e in new_entries))
        return

    # Insert new entries above the first existing one (the list is grouped by year anyway).
    match = re.search(r"^@", bib_text, flags=re.M)
    pos = match.start() if match else len(bib_text)
    bib_text = bib_text[:pos] + "\n".join(new_entries) + "\n" + bib_text[pos:]
    with open(args.bib, "w", encoding="utf-8") as fh:
        fh.write(bib_text)
    print(f"Added {len(new_entries)} publication(s) to {args.bib}.")


if __name__ == "__main__":
    main()
