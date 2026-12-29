# Plotting data

Nonlocality-induced critical-length hierarchy from non-Hermitian competition

This repository contains plotting scripts and selected datasets for Figures 1–3.

- `fig1.py`: finite-size complex-energy curves and the open-boundary band-edge gap in Fig. 1(b1,b2,c).
- `fig2.py`: the theoretical critical-length curves in Fig. 2(d–f).
- `fig3.py`: the theoretical hierarchy-boundary curves in Fig. 3.

The corresponding data are in `fig1_data/`, `fig2_data/` and `fig3_data/`.

## Usage

```bash
pip install -r requirements.txt
python fig1.py
python fig2.py
python fig3.py
```

Each script reads the supplied CSV files and saves the corresponding plots as PDFs.
