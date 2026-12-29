# ODOE FY2027-YTD register — extension production (F9 addendum)

Reproduction materials extending finding F9 to the FY2027-to-date
register. Published 2026-12-28. Companion packet:
[`../odoe_fy2024_2026/`](../odoe_fy2024_2026/).

## Input

- **Agency production** — `PRR 070126 through 122826.xlsx` (Oregon
  Department of Energy response to RRG-34's FY27-YTD extension ask,
  received 2026-12-28, filed as `response_034_03.eml`). Filename window
  denotes 2026-07-01 → 2026-12-28; verified against row dates
  (invoice dates 2026-07-01 .. 2026-12-22). 607 populated rows;
  `agency_extract_odoe_fy2027_ytd.csv` is the full extract.
- **Portal extract** — `data.oregon.gov` Socrata `y9g9-xsxs`,
  `agency = 330` (ENERGY, DEPT OF), `fiscal_year = 2027`. Pulled
  2026-12-28: **zero rows** — the portal has not yet posted FY2027
  agency aggregates, so a same-period register-vs-portal check is not
  yet possible for FY27.

## Methodology difference vs the FY2024–26 packet

This export carries a narrower column set — `PCA`, `AOBJ`, `Amount`,
`Invoice #`, `Vendor #/Suffix`, `Vendor`, `Invoice Date`,
`Date Received` — no `Batch Date`, `Effective Date`, `Doc Number`,
`Invoice Description`, or `Contract/PO/PR/EMP/Acct`. Fiscal year is
assigned by **Invoice Date** here; the FY2024–26 packet used
`Effective Date` (Batch Date fallback). Both are agency payment-date
conventions; the difference is stated rather than normalized away.

## Result

| Period | Register (produced) | Portal (proactive) |
|---|---:|---:|
| FY2024–FY2026 (prior packet) | $23,433,619.67 | $117,644,843.76 |
| FY2027 to date (this file) | $8,122,763.82 | no FY27 rows posted |

Cumulative produced coverage FY2024 → FY2027-YTD: **$31,556,383.49**
across 4,546 register rows.

Reads (the addendum's finding-level interpretation lives on the F9
page):

- **The gap is structural, not timing.** The FY27 file is the same
  export extended, and the classes missing from the FY2024–26 register
  stay missing: `OREGON STATE TREASURY` register rows total $3,156.66
  in FY27-YTD ($19,856.74 across FY2024–26) against the portal's
  ~$12.5M/yr Treasury disbursement class.
- **The register is accelerating on its own terms.** FY27's half-year
  register total is already 75% of FY2026's full-year register total;
  the top FY27 payees are program-grant shaped (Energy Trust of Oregon
  $778K, Klamath Community College $720K, Warm Springs Power
  Enterprises $592K, Oregon Parks & Recreation $547K, Confederated
  Tribes of Umatilla $300K).
- One register row carries no vendor field (vs 433 rows / $2.81M in
  FY2024–26 — see the prior packet's `payee_blank_rows.csv`).

## Files

- `agency_extract_odoe_fy2027_ytd.csv` — agency register, 607 rows.
- `reconciliation.csv` — component totals (register vs portal check
  recorded at pull time).
- `payee_summary.csv` — payee-key rollups (119 keys) for FY27-YTD.
- `README.md` — this file.
- Matching rules and the payee-level decomposition methodology:
  [`../odoe_fy2024_2026/MATCHING_RULES.md`](../odoe_fy2024_2026/MATCHING_RULES.md).
