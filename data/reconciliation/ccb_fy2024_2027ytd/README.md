# CCB FY2024–FY2027-YTD vendor-payment register (F1 correction-path instance)

Reproduction materials for the Oregon Construction Contractors Board
sweep production — the second documented case of the F1 correction
path (deflection → documented rebuttal → production), and the first
completed through the fee-waiver route at zero cost. Published
2026-12-30.

## Input

- **Agency production** — `Copy of PRR- Records Research Group
  1.xlsx` (CCB response to RRG-70, received 2026-12-29, filed as
  `response_070_07.eml`). 1,912 populated rows;
  `agency_extract_ccb_fy2024_2027ytd.csv` is the full extract. Row
  dates run 2023-07-06 → 2026-12-14 — matching the confirmed window
  (FY2024 + FY2025 + FY2026 + FY2027-to-date; the FY2026 addition was
  the desk's own scope catch, accepted 2026-12-18).
- **Portal extract** — `data.oregon.gov` Socrata `y9g9-xsxs`,
  `agency = 915` (CONSTRUCTION CTR BRD). Pulled 2026-12-30: 806 rows,
  FY2019–FY2026; **zero FY2027 rows** posted at pull time, so a
  same-period check is not yet possible for FY27.

## Correspondence path (the accessibility record)

1. 2026-11-09 — links-only deflection to Oregon Transparency
   (`y9g9-xsxs`): vendor × expenditure-class × FY aggregates only, no
   payment-level rows or dates — verifiably not the requested record.
   Verified-facts rebuttal sent same day.
2. 2026-11-13 — fee estimate $112.50 (special-request rate ~2h, first
   30 min free). Public-interest waiver + narrowing reply sent.
3. 2026-11-25 — **fee waiver granted** ($112.50 voided); staff asked
   whether to add FY2026 (the ask template's gap). Confirmed
   2026-12-18 → full window FY2024–FY2027-YTD.
4. 2026-12-29 — production delivered, no charge.

## Format caveat

The export is a pivot-style sum — `FUND × VENDOR_NAME × BATCH_DATE →
Sum of SFMS_TRANS_AMT`. Rows are payment-level (per batch date) but
carry no document number, invoice reference, or expenditure class, and
the vendor field is the raw ledger/merchant string (card charges
appear as `AMAZON MARK*`, `CDW GOVT #AK3C73B`, etc.). Fiscal year is
assigned by Batch Date (the agency payment-date convention).

## Result

| Period | Register (produced) | Portal (proactive) | Register − portal |
|---|---:|---:|---:|
| FY2024 | $1,688,616.63 (540 rows) | $1,683,009.91 (86) | +$5,606.72 (+0.3%) |
| FY2025 | $1,898,472.12 (589 rows) | $1,854,670.88 (81) | +$43,801.24 (+2.4%) |
| FY2026 | $2,176,500.11 (527 rows) | $2,152,817.73 (82) | +$23,682.38 (+1.1%) |
| FY2027-YTD | $1,198,848.95 (256 rows) | no FY27 rows posted | — |

Cumulative produced FY2024 → FY2027-YTD: **$6,962,437.81** across
1,912 register rows; top payees DEPARTMENT OF ADMINISTRATIVE SERVICES
($2.83M), BEARDSLEY BUILDING LLC ($1.62M), STATE OF OREGON DEPARTMENT
OF JUSTICE ($663K).

Reads:

- **The register reconciles.** Unlike ODOE (F9: produced register =
  12–28% of portal totals), CCB's register lands within ~2.5% of the
  portal each shared year — a control case showing the ODOE gap is
  agency-specific, not an artifact of register production generally.
- **Two-direction payee absences persist anyway.** Over FY24–27 the
  register carries ~$400K of payees absent from the portal — almost
  entirely p-card merchant strings the portal appears to roll into
  `US BANK NATIONAL ASSOCIATION`. The portal carries ~$106K of payees
  absent from the register — headed by `CONSTRUCTION CONTRACTORS
  BOARD` itself ($45.4K) and `US BANK NATIONAL ASSOCIATION ND`
  ($27.4K), then a tail of **person payees** (TORIVIO M GARCIA $10.0K,
  RANDALL P PROBST, TERRY F ROACH, LEWIS A TOPINKA, et al.) — the
  claim-payout class the register export did not include. The F2
  person-payee exclusion appears here inverted: the persons are on
  the portal but not in the produced register.
- **The register is the more granular record.** 257 distinct register
  vendor strings vs 81 portal vendor keys over the shared window —
  the difference is mostly card-transaction detail.

## Files

- `agency_extract_ccb_fy2024_2027ytd.csv` — agency register, 1,912 rows.
- `portal_extract_ccb.csv` — portal pull, 806 rows (FY2019–FY2026).
- `reconciliation.csv` — signed component totals per fiscal year.
- `payee_summary.csv` — payee-key rollups (FY24–27, register).
- `register_only_payees.csv` / `portal_only_payees.csv` — the
  two-direction unmatched-payee lists (pooled FY2024+, portal side
  FY2024–26).
- `README.md` — this file.
- Matching rules and the payee-key methodology:
  [`../odoe_fy2024_2026/MATCHING_RULES.md`](../odoe_fy2024_2026/MATCHING_RULES.md).
