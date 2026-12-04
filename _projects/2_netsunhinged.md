---
layout: page
title: NetsUnhinged
description: Web app that predicts whether a framework material (MOF, ZIF, zeolite and other nets) is potentially flexible, using a rigid-body and hinge model.
importance: 2
github: https://github.com/JBWeiss-chem/netsunhinged
pypi: https://pypi.org/project/netsunhinged/
img: assets/img/tools/netsunhinged.webp # animated preview: breathing mode of MIL-53(Ga), recorded from the web app
redirect: https://jbweiss-chem.github.io/netsunhinged/ # the card opens the web app directly
---

**NetsUnhinged** predicts whether a framework material (MOFs, ZIFs, zeolites and other nets) is **potentially flexible** by treating it as a periodic network of rigid bodies joined by hinges and pivots. It implements and generalizes the approach of [Sarkisov _et al._, _J. Am. Chem. Soc._ **2014**, 136, 2228](https://doi.org/10.1021/ja411673b).

**→ [Open NetsUnhinged in the browser](https://jbweiss-chem.github.io/netsunhinged/)** · [Source code on GitHub](https://github.com/JBWeiss-chem/netsunhinged)

**Features**

- Reads CIF files, including several files or structures at once (symmetry expansion, removal of guests, H and other dangling atoms)
- 3D view of the structure, colored by element, rigid body, or degrees of freedom
- Click atoms and bonds to choose what is flexible
- Analyzes the resulting mechanism both infinitesimally (exact linear algebra) and with the finite deformation test of the original paper

**Get it**

- **Run in the browser (no installation):** [jbweiss-chem.github.io/netsunhinged](https://jbweiss-chem.github.io/netsunhinged/)
- Code: [github.com/JBWeiss-chem/netsunhinged](https://github.com/JBWeiss-chem/netsunhinged)
- Install from [PyPI](https://pypi.org/project/netsunhinged/) and run: `uvx netsunhinged` (or `pip install netsunhinged`), then open the app in your browser
- Docker: `docker run --rm -p 8765:8765 ghcr.io/jbweiss-chem/netsunhinged`
