---
layout: page
title: xPDFsim
description: Simulation of X-ray and neutron pair distribution functions (PDFs) from CIF files, with an interactive browser interface.
importance: 1
github: https://github.com/JBWeiss-chem/xPDFsim
pypi: https://pypi.org/project/xPDFsim/
docs: https://xpdfsim.readthedocs.io/en/latest/
img: assets/img/tools/xpdfsim.webp # animated preview (converted from docs/gui_highlight.gif of the xPDFsim repo)
redirect: https://jbweiss-chem.github.io/xPDFsim/ # the card opens the web app directly
---

**xPDFsim** simulates X-ray and neutron pair distribution functions (PDFs) from crystal structures in CIF format. Results open in an interactive graphical user interface in the browser, with a 3D structure viewer and interactive graphs.

**→ [Open xPDFsim in the browser](https://jbweiss-chem.github.io/xPDFsim/)** · [Source code on GitHub](https://github.com/JBWeiss-chem/xPDFsim)

**Features**

- Simulation of R(r), ρ(r), g(r), G<sub>K</sub>(r), G(r), D(r), T(r) and N(r), as defined by [Peterson _et al._ (2021)](https://doi.org/10.1107/S1600576720015630)
- X-ray and neutron PDFs, including all element–element partial PDFs
- Highlighting of the atom pairs that contribute most to a region of the PDF, with their share of it
- Export of the simulated PDFs to CSV

**Get it**

- **Run in the browser (no installation):** [jbweiss-chem.github.io/xPDFsim](https://jbweiss-chem.github.io/xPDFsim/)
- Code: [github.com/JBWeiss-chem/xPDFsim](https://github.com/JBWeiss-chem/xPDFsim)
- Documentation: [xpdfsim.readthedocs.io](https://xpdfsim.readthedocs.io/en/latest/)
- Install from [PyPI](https://pypi.org/project/xPDFsim/): `pip install xPDFsim`, then run `xPDFsim example.cif`
