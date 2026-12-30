# Datasets — Records Research Group

All files are derived exclusively from public sources and dedicated to
the public domain under [CC0 1.0](../LICENSE).

**Citable deposit:** doi:[10.5281/zenodo.24485464](https://doi.org/10.5281/zenodo.24485464) (corpus deposit; earlier FAC-datasets deposit: doi:[10.5281/zenodo.23904505](https://doi.org/10.5281/zenodo.23904505))
— the three `or_*` CSVs as a versioned, DOI'd dataset on Zenodo (CERN).
Cite that DOI for stability; this directory is the working copy.

## `lane_county_housing_response_rollup.csv`

Aggregate totals of Lane County voucher-register payments to
homelessness-response and housing-assistance program lines,
CY2023–2025: one row per program line × year (expenditure account
code, program label, payment count, total dollars). Source: county
voucher payment register produced under the Oregon Public Records
Law; scope and caveats documented in the accompanying
[research note](../notes/2026-11-lane-county-housing-response-spend.html).
Aggregate published in place of the row-level register to limit
republishing of individual payee names.

## `wellpath_57233_contract_ladder.csv`

Per-instrument ladder for Lane County contract #57233 (Wellpath LLC —
medical, dental, and mental-health services at the Lane County Adult
Corrections facility): one row per executed instrument with its
increment and cumulative contract authority as stated in the
instrument itself, FY2023 base through Amendment 7 (term to
June 30, 2027). Source: complete executed instrument file released by
Lane County in two no-charge productions on public-records request
#26-1042 (ORS 192.311 et seq.). Figures are contract authority
(authorized ceiling), not payments made. Scope and caveats documented
in the accompanying
[research note](../notes/2026-11-wellpath-57233-contract.html).

## `accessibility_scoreboard.csv`

Per-request ledger for the Oregon records accessibility study: a
166-row ledger (164 sent requests) filed Oct–Nov 2026, with statuses
through 2026-12-07, across 129 bodies (state, county, municipal,
federal), with first responses, statuses, fees quoted vs paid,
fee-waiver outcomes (ORS 192.324(5)),
and petition filings.
Rendered at [`../scoreboard.html`](../scoreboard.html) with stable
per-row anchors (`#rrg-NN`). Regenerated from the study ledger by
[`../_build_scoreboard.py`](../_build_scoreboard.py); updated as
correspondence arrives.

## `findings.csv`

Machine-readable index of the published findings (F1–F8): title,
bodies covered, witness rows in the scoreboard, status, and page
anchor. Rendered at [`../findings/`](../findings/).

## `or_muni_fac_overlay.csv`

Oregon public entities (counties, cities, school districts, higher-ed,
special districts) cross-referenced against Federal Audit Clearinghouse
(FAC) Single Audit submissions, audit years 2018–2025. One row per
entity: EIN, entity type, audit-year coverage, finding counts
(including repeat, material-weakness, and noncompliance findings),
questioned costs, low-risk-auditee rate, and total federal expenditure
in the latest audited year. Source: GSA FAC public data
(`fac.gov` dissemination tables).

## `or_dhs_fy2024_vendors_fac.csv`

Oregon DHS/OHA FY2024 vendor-payment records joined against FAC Single
Audit data and Oregon Secretary of State business-registry records.
One row per vendor: payment amounts, entity resolution
(registry match tier/confidence), and FAC audit history. Sources:
state vendor-payment records, GSA FAC public data, Oregon SOS business
registry.

## `or_invisibility_index.csv`

Vendor-level public-record presence matrix for Oregon DHS/OHA payees:
each vendor's visibility across public corpora — SOS registry, FAC,
NPPES (health-care provider registry), FSRS sub-award data, and
ORS 418.259 quarterly reports — as raw per-corpus counts. Sources:
state vendor-payment records, Oregon SOS, GSA FAC, CMS NPPES,
USAspending/FSRS, ODHS quarterly reports.

## What's withheld

The published CSVs contain source data and factual join fields only.
Internally derived screening columns — `fraud_risk_score`,
`is_shell_company`, `fraud_flags`, `has_exclusion_match`,
`is_hcbs_provider`, `entity_class`, `corpus_resolved`,
`sos_mill_only`, `nppes_namesake_n`, `fsrs_namesake_n`,
`ors259_severe`, `dark_score` — are withheld pending validation;
they are unvalidated heuristics, not findings of fact. Columns named
`match_tier` / `match_conf` / `match_note` document how entity
resolution was performed and are retained as join provenance.

## `reconciliation/owrd_fy2025/`

Reproduction materials for findings F2/F3 — OWRD FY2025 portal vs.
production reconciliation: the agency extract (6,965 FY-tagged rows),
a dated portal pull (data.oregon.gov `y9g9-xsxs`, agency 690,
2026-11-23), deterministic matching rules, signed component totals
reconciling to $1,316,558.48 exactly, both unmatched-payee lists, the
per-vendor delta table, and the F2 person-payee lists for OWRD and
DSL. See [reconciliation/owrd_fy2025/](reconciliation/owrd_fy2025/README.md).

## `reconciliation/odoe_fy2024_2026/` and `reconciliation/odoe_fy2027_ytd/`

Reproduction materials for finding F9 — ODOE produced register vs.
portal totals (12–28% coverage; the divergence finding). FY2024–26
packet: full register extract, portal pull (agency 330), matching
rules, and the F9 verification packet. FY2027-YTD addendum: the
agency's narrower extension export (607 rows, FY27 register
accelerating; portal FY27 not yet posted). See
[reconciliation/odoe_fy2024_2026/](reconciliation/odoe_fy2024_2026/README.md)
and [reconciliation/odoe_fy2027_ytd/](reconciliation/odoe_fy2027_ytd/README.md).

## `reconciliation/ccb_fy2024_2027ytd/`

Reproduction materials for the Construction Contractors Board sweep
production (RRG-70): the fee-waived FY2024–FY2027-YTD register
(1,912 payment-level rows, $6.96M), a dated portal pull (agency 915,
FY2019–FY2026), signed component totals, and both unmatched-payee
lists. The reconciling control case to F9's divergence — and the
second documented F1 correction path (deflection → rebuttal →
production), the first at zero cost via the fee-waiver route. See
[reconciliation/ccb_fy2024_2027ytd/](reconciliation/ccb_fy2024_2027ytd/README.md).

## [`petition_transmissions.csv`](petition_transmissions.csv)

Send-audit transmission log for the 19 petition filings (18 identifiers
L1–L18; L7 = two distinct petitions) plus 2 supplements: send timestamp,
recipient address (Lane County DA / Oregon DOJ petition mailbox), and
request-body SHA-256 per filing. Source: `records_send_audit.jsonl`
`reply_send` events. The `order_received` column is a dated status
snapshot (none as of 2026-12-07), not a claim that none will arrive.
