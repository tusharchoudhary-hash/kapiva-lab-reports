# Kapiva — Batch-wise Lab Reports

Prototype of the lab reports experience for kapiva.in, replacing `kapivalife.com/digital-lab-certificate`.
Target: next sprint, live by 15 Dec 2026.

Two views in one page:

- **Check your batch:** customer enters the batch number on the pack and views and downloads that batch's lab report PDF. The page shows only product, batch and category; tests, results, dates and lab details stay in the PDF (see docs/lab-report-qa-findings.md).
- **All reports:** a Drive-style library (category → product → batch PDFs) with search, filters, a grid or list view, and bulk .zip download.

## Run

Open `index.html` in a browser. No server or install is needed.

Real data: `src/catalog.js` is a snapshot of Kapiva's public lab-reports API (`https://dashboard.kapiva.tech/kapiva/lab-reports?productId=<UC code>`, read-only, the endpoint kapivalife.com uses) for every SKU in "D2C skus.xlsx": 38 of 135 SKUs have reports, 1,223 batch PDFs in all. SKUs are grouped into kapiva.in's concern categories by keywords in their names. To refresh, fetch the API for each UC code into a JSON file and run `python scripts/build_catalog.py <file>`, then rebuild.

Test batches: `KAGC-138`, `KSGR-107`, `DF260301`, `VHKP26KJ008` (real PDFs), `KSGC-999` (not found), `ERR-10` (network error), `AB` (bad format).

## Structure

```
index.html            built single-file app (both views); open this
src/
  shared.css          Kapiva design tokens + shared components
  partials.html       site header, lab sub-nav, footer
  data.js             prototype catalogue (replace with API)
  viewer.js           full-screen PDF viewer (new tab on phones)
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
- [ ] Fix the source PDFs listed in docs/lab-report-qa-findings.md (mixed batches, conflicting results, manufacturer CoAs).
- [ ] Official certification logos and usage rights (assets/certs/).
- [ ] Real pack photos showing where the batch number is printed.
- [ ] FAQ copy approved by QA/legal; confirm "every batch tested" and "100%" claims.
- [ ] Confirm the folder taxonomy (Shilajit under Men's Health is taken from its kapiva.in URL).
- [ ] 301 redirect from kapivalife.com/digital-lab-certificate.
- [ ] Remove the "Prototype notes" button.
