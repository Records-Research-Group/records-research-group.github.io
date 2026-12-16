# ODOE FY2024–FY2026 register↔portal reconciliation

Reproduction materials for finding F9 (certified register reconciles to
12–28% of the agency's own transparency-portal totals). Published
2026-12-16.

## Inputs

- **Agency production** — `Copy of PRR 070123 063026.xlsx` (Oregon
  Department of Energy response to RRG-34, corrected production received
  2026-12-16 after the agency acknowledged sending the wrong first
  attachment; payment-level register, fields: `Batch Date`,
  `Effective Date`, `Doc Number`, `PCA`, `AOBJ`, `Amount`, `Invoice #`,
  `Invoice Description`, `Vendor`, `Contract/PO/PR/EMP/Acct`,
  `Invoice Date`, `Date Received`). Filename denotes the export window
  2023-07-01 → 2026-06-30 (FY2024–FY2026); verified against row dates.
  3,939 populated rows: 3,725 nonzero + 214 zero-amount rows.
  `agency_extract_odoe_fy2024_2026.csv` is the full 3,939-row extract.
- **Portal extract** — `data.oregon.gov` Socrata dataset `y9g9-xsxs`
  ("Agency Expenditures — Multi-Year Report"), rows where `agency = 330`
  (ENERGY, DEPT OF) and `fiscal_year in (2024, 2025, 2026)`. Pulled
  2026-12-16; 1,572 vendor×expend-class rows — the granularity the
  portal publishes (vendor aggregates, not payment-level).

## Result

| Fiscal year | Register (produced) | Portal (proactive) | Register ÷ portal |
|---|---:|---:|---:|
| FY2024 | $4,693,382.65 | $38,965,419.98 | 12.0% |
| FY2025 | $7,912,481.62 | $40,319,950.61 | 19.6% |
| FY2026 | $10,827,755.40 | $38,359,957.17 | 28.2% |

The produced register — supplied as the complete answer to an identical
canonical vendor-payments request — covers 12–28% of the dollars the
same agency self-reports on the state's own expenditure portal for the
same years. The gap runs **both directions**: each surface names payees
absent from the other.

- Portal-only (largest FY2025): `OREGON STATE TREASURY` **$12.55M** vs
  $19,857 in register; a weatherization-rebate contractor class
  (~$6.5M combined) with zero register rows — an entire
  program-disbursement channel the register does not carry.
- Register-only (largest FY2026): `CITY OF FOREST GROVE` **$684,596**
  (June 2026) with zero portal rows.
- 96 shared payee keys carry nonzero deltas (fiscal-year boundary and
  partial-universe effects both directions).

## Files

- `agency_extract_odoe_fy2024_2026.csv` — agency register, 3,939 rows.
- `portal_extract_odoe_fy2024_2026.csv` — portal rows, 1,572.
- `reconciliation.csv` — signed component totals per fiscal year.
- `unmatched_portal_only.csv` — payee keys + totals in portal only.
- `unmatched_production_only.csv` — payee keys + totals in register only.
- `shared_vendor_delta.csv` — per-payee register−portal delta, both-in.
- `MATCHING_RULES.md` — deterministic payee-key + FY rules.
- `RRG_F9_VERIFICATION_PACKET.md` — single-file snapshot of inputs.
- `payee_blank_rows.csv` — the 433 register rows carrying no vendor
  field ($2,808,341.66, ~12% of register dollars); listed separately
  because they reconcile only at the total level, never by payee.

## Method notes

- Register FY = Oregon fiscal year (Jul–Jun) by `Effective Date`;
  `Batch Date` used for the 68 rows lacking an effective date.
- Portal FY = the dataset's own `fiscal_year` tag (transaction-date
  based).
- Payee matching is normalized name equality; no manual reconciliation.
- Builder: `_build_odoe_recon_packet.py` (repo root) — re-pulls the
  portal extract and regenerates every file in this folder.
- What this does not establish: which channel each dollar belongs to
  administratively. The register may carry an intended instrument scope
  (e.g., vendor payments excluding pass-through disbursements); the
  portal may aggregate from a broader feeder set. Either way, the
  requester asking for "all vendor payments FY2024–FYTD" receives a
  register covering ~$23.4M while the same agency publicly reports
  ~$117.6M over the same period — the requester cannot tell which
  universe the production represents without asking. An
  instrument-scope question is pending on the request thread; the
  answer will be appended here and to finding F9.
