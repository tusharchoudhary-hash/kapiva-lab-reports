# Lab report PDFs: QA findings

Review date: 11 Dec 2026. We sampled 50 PDFs from Kapiva's public lab-reports API (`dashboard.kapiva.tech/kapiva/lab-reports`). The sample covers all 38 SKUs that have reports, plus 12 random extras. 41 of the 50 are scans, so each was read page by page.

## Why the page shows only product and batch

What the reports contain varies from batch to batch, even within one SKU. So any detail the page claims for a SKU would be wrong for some of its batches.

- **Tests.** For example, the 7 Dia Free Juice (JUI122) samples are inconsistent:
  - some cover microbiology only;
  - some have only heavy metals done by an outside lab, with the manufacturer's own certificate covering the rest;
  - one comes from a lab that is not NABL-accredited.
- **Labs.**
  - NAWaL, Hosur (TC-17375) issued most of them.
  - Jagdamba, Eureka (Bengaluru and Sonipat), Bureau Veritas, Lilaba and Herbal Health Research Consortium also appear.
- **NABL coverage.** Even NABL reports include pages without the NABL logo or a ULR, most often the assay, Pseudomonas and coliform pages.
- **Verdicts.** Most reports print no overall pass/fail statement.

## Issues to fix at the source

| # | Severity | SKU / batch | Issue |
|---|---|---|---|
| 1 | High | CAP114 / KSGC-130 | One PDF prints two different heavy-metal results under the same ULR (TC1737526000001029F). Page 1 shows all metals BLQ. Page 7 shows Pb 3.60, As 0.38, Cd 0.07 and Hg 0.91 mg/kg, against a limit of NMT 1.0. The PDF also bundles a Dia Free Juice (KDFJ-268) report, and page 1's sample ID matches that juice report. |
| 2 | High | GHE009 / KP-JF26016 | Only page 1, an adulteration test without NABL, is for this batch. Pages 2–3 are the NABL report for KP-JF26011. |
| 3 | High | JUI103 / KAMJ0292 | The PDF bundles three batches: KAMJ0291, KAMJ0292 and KAMJ0293. |
| 4 | Medium | CAP117 / KSGC-113, JUI137 / KDF2XJ104, OIL048 / LN26013 | These are manufacturer certificates of analysis, not third-party lab reports. They have no lab name, no NABL number and no ULR, and two of them say only "Pass". |
| 5 | Medium | JUI122 / DF2607xx | A NAWaL report covers heavy metals only. Microbiology and the other tests come from the manufacturer's (Ayushraj) own certificate. |
| 6 | Medium | JUI122 / KDFJ256 | Tested by Herbal Health Research Consortium, which is not NABL-accredited (it holds an AYUSH licence). Microbiology only. |
| 7 | Medium | CAP122 / KASE101, MIS041 / SSJ475 | Bureau Veritas pages say they are not under NABL accreditation. Withanolides are reported only as "Present". |
| 8 | Medium | COMBO_R_046, COMBO_R_047 | The combo SKUs' PDFs contain only one product: Liver Care Juice and Cholest Fit Juice respectively. |
| 9 | Medium | MIS033 / KSGR-110, MIS115 / KSER103 | Shilajit is assayed for withanolides (an ashwagandha marker) and not for fulvic acid. |
| 10 | Medium | JUI122 / KDFJ428 | Bile-tolerant bacteria are reported as "<10 MPN/ml" against a requirement of "Absent", yet the page still says the sample complies. |
| 11 | Low | Dia Free Juice; Ghee | The same product has different limits on different reports: Enterobacteriaceae max 100 vs 1000; ghee Pb max 2.5 vs 0.02. |
| 12 | Low | CAP133 / KSAT101 | Aflatoxins are printed in mg/kg, likely a typo for µg/kg. Fulvic acid has the unit "NA". |
| 13 | Low | Several | Heavy-metal limits are missing (JUI150 / VHKP26BX129, POW095, JUI119). |
| 14 | Low | API | Two Karela Jamun-style batches (VHKP26KJ371, VHKP26KJ372) are listed under Dia Free Juice (JUI122). |

## Coverage

- 135 SKUs in "D2C skus.xlsx".
- 38 have at least one report.
- 1,223 batch reports in total.
- 97 SKUs have no reports, including Dia Free 2X Tablets (CAP128).
