# Matching rules — ODOE FY2024–FY2026 reconciliation

Deterministic rules used for every artifact in this folder. No manual
name reconciliation was applied; every unmatched payee is listed raw in
the `unmatched_*` files. Identical payee-key rule to the OWRD FY2025
workbook (`../owrd_fy2025/MATCHING_RULES.md`).

## Payee key

```
key(vendor) =
    uppercase(vendor_name)
    strip all non-[A-Z0-9 space] characters
    collapse runs of whitespace to single space
    trim
```

Applied identically to register `Vendor` and portal `VENDOR`. Register
rows with an empty `Vendor` field (433 rows, $2,808,341.66) are excluded
from payee-level matching entirely and listed separately in
`payee_blank_rows.csv`; they are included in all register totals.

## Fiscal-year definitions

- **Register side:** no agency FY tag exists in the export; FY is
  derived as Oregon fiscal year (Jul–Jun) from `Effective Date`, with
  `Batch Date` used for the 68 rows lacking an effective date. The
  export window (2023-07-01 → 2026-06-30) covers exactly
  FY2024–FY2026.
- **Portal side:** the dataset's `fiscal_year` field, which is
  transaction-date based.

## Components

- `register_only` = payee keys in agency extract absent from portal
  extract. Signed positive (register exceeds portal on that payee).
- `portal_only` = payee keys in portal extract absent from agency
  extract. Signed negative (portal exceeds register).
- `shared_net_delta` = Σ(register_total − portal_total) over payee keys
  present in both.
- Gap identity per FY: register_only + portal_only + shared_net_delta
  = register_total − portal_total. Verified for FY2024, FY2025, FY2026
  in `reconciliation.csv`.

## Known limits

- Payee-key matching is name-string equality after normalization; the
  same entity under two spellings counts as two payees. This shifts
  amounts between components but cannot change the total gap.
- The portal publishes vendor×expend-class×FY aggregates only;
  payment-level attributes (doc numbers, PCA, invoice detail) exist
  solely on the register side.
- The register's blank-`Vendor` rows reconcile only at the total level:
  $2.81M (~12% of register dollars) cannot be attributed to any payee
  and therefore cannot appear in either direction of the payee
  comparison.
- Direction note: this workbook measures a production that is
  *smaller* than the portal's self-reported total — the inverse of the
  OWRD workbook, where production exceeded the portal. The component
  signs therefore invert: `portal_only` dominates here.
