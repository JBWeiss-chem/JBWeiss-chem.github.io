# My website: how to update it

Built on [al-folio](https://github.com/alshedivat/al-folio) (Jekyll). It has four pages: **about · publications · tools · cv**.

## Where the content lives

| What | File |
|---|---|
| Name, site URL, global settings | `_config.yml` |
| About page (bio, affiliation, photo) | `_pages/about.md`, photo: `assets/img/prof_pic.jpg` |
| Google Scholar / GitHub / LinkedIn icons | `_data/socials.yml` |
| Publications | `_bibliography/papers.bib` (`selected = {true}` also lists a paper on the about page) |
| Software tools | one Markdown file per tool in `_projects/` (copy `2_netsunhinged.md` as a template) |
| CV (web page and PDF) | `_data/cv.yml`; the PDF is generated into `assets/rendercv/rendercv_output/CV.pdf` |

## Preview locally

```bash
export PATH=/opt/homebrew/opt/ruby/bin:$PATH LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
bundle exec jekyll serve --livereload
```

Then open http://localhost:4000.

## Regenerate the CV PDF locally (optional)

On GitHub, the "Render a CV" workflow does this automatically when `_data/cv.yml` changes.

```bash
python3 -m venv .venv && .venv/bin/pip install "rendercv[full]"
cd _data && ../.venv/bin/rendercv render cv.yml --settings ../assets/rendercv/settings.yaml && rm ../assets/rendercv/rendercv_output/*.typ
```

## Publish on GitHub Pages (one-time setup)

1. Create a **public** GitHub repository named `JBWeiss-chem.github.io`.
2. Push this folder to its `main` branch.
3. In the repository, open **Settings → Actions → General → Workflow permissions** and choose "Read and write".
4. The "Deploy site" workflow builds the site into the `gh-pages` branch. Then open **Settings → Pages**, set Source to "Deploy from a branch", and pick `gh-pages` / root.
5. The site goes live at https://jbweiss-chem.github.io. Every push to `main` rebuilds it.

## Automatic publication updates (ORCID)

`.github/workflows/update-publications.yml` runs every Monday (and on demand under **Actions → Update publications from ORCID → Run workflow**). It runs `bin/orcid_sync.py`, which adds new works from ORCID 0000-0002-8249-0749 to `_bibliography/papers.bib`. Then it commits to `main` and redeploys the site.

- Skipped: Zenodo records, the German edition of Angewandte Chemie, preprints that already have a published version, and anything already in `papers.bib`.
- Existing entries are never changed, so manual edits (e.g. `selected`, `pdf`, `abstract`) are safe.
- Test locally: `python3 bin/orcid_sync.py --dry-run`

## Customizations of the theme

- `_includes/cv/` overrides the CV templates for experience and education, giving a plain list without the date and location column.
- `title` in `_config.yml` is set to the full name, so the name is not partly bold.
