# Arundel Cellars & Brewing: draft website

Draft only. Not the live arundelcellars.com site.

- Pages (`*.html`) are built by `_source/build.py` from `data/*.csv`.
- `data/*.csv` is sent here by the Arundel Events & Menu Google Sheet (only rows that belong on the website: Approved rows, and taps marked On tap or Coming soon), about a minute after an edit.
- `.github/workflows/build.yml` rebuilds the pages when new data arrives, nightly, or by hand.
