# Kapiva — Batch-wise Lab Reports

Prototype of the lab reports experience for kapiva.in, replacing `kapivalife.com/digital-lab-certificate`.
Target: next sprint, live by 15 Dec 2026.

Two views in one page:

- **Check your batch:** customer enters the batch number on the pack and sees and downloads that batch's NABL lab reports.
- **All reports:** a Drive-style library (category → product → batch PDFs) with search, filters, a grid or list view, and bulk .zip download.

## Run

Open `index.html` in a browser. No server or install is needed.

Live data: batches and PDFs load read-only from `https://dashboard.kapiva.tech/kapiva/lab-reports?productId=<UC code>` (the public endpoint kapivalife.com uses) for CAP114, MIS033, JUI122 and JUI119 (UC codes from "D2C skus.xlsx"). Dia Free 2X Tablets (CAP128) has no reports yet and stays sample data. If the API fails, sample data is shown.

Test batches: `KSGC-130`, `KSGR-107`, `DF260301`, `VHKP26KJ008` (real PDFs), `KSGC-139` (not found), `ERR-10` (network error), `AB` (bad format).

## Structure

```
index.html            built single-file app (both views); open this
src/
  shared.css          Kapiva design tokens + shared components
  partials.html       site header, lab sub-nav, footer
  data.js             prototype catalogue (replace with API)
  lookup.src.html     batch lookup view
  library.src.html    all-reports library view
scripts/
  combine.py          merges the two views into src/combined.src.html
  build.py            builds index.html and dist/ (standalone pages)
assets/
  banner.jpg, icon64.png
  certs/              drop official certification logos here
```

Rebuild after editing anything in `src/` (needs Python 3 only):

```
python scripts/combine.py
python scripts/build.py
```

## Design sources

- Kapiva Design System (`tokens.css`) is the source of truth for colour, type, radius and spacing.
- Alchemy Figma design system: accordion, FAQ, toast and skeleton behaviour.
- Structure reference: Man Matters Honest Report.

## Before go-live

- [ ] Backend: lookup by batch number (today's API is by productId), per-batch PDFs, bulk-zip endpoint.
- [ ] Fix the KSGC-130 PDF, which also contains a Dia Free Juice (KDFJ-268) report.
- [ ] Replace sample folders, dates and parameter values with real data. Only KSGC-130 heavy metals and KDFJ-268 microbiology are real.
- [ ] Official certification logos and usage rights (assets/certs/).
- [ ] Real pack photos showing where the batch number is printed.
- [ ] FAQ copy approved by QA/legal; confirm "every batch tested" and "100%" claims.
- [ ] Confirm the folder taxonomy (Shilajit under Men's Health is taken from its kapiva.in URL).
- [ ] 301 redirect from kapivalife.com/digital-lab-certificate.
- [ ] Remove the "Prototype notes" button.
