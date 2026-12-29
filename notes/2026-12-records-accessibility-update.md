# Records accessibility study — December 7 update

*Research note. Posted 2026-12-07. Status: requests and petitions in flight.*

This is a compact status update, not a new finding. It brings the
public narrative level with the request ledger after the 2026-11-23
publication build.

## Ledger snapshot as of 2026-12-07

| Measure | Count |
|---|---:|
| Sent requests in the 166-row ledger | 164 |
| Distinct agencies, bounce re-sends deduplicated | 129 |
| Requests with a recorded first response | 77 |
| Rows marked produced/completed in the scoreboard | 25 |
| Rows with a recorded numeric fee estimate | 12 |
| First-recorded fee estimates across those rows | $5,320.39 |
| Fees paid | $0 |
| Fee waivers/reductions requested | 25 |
| Waivers/reductions granted | 3 |
| Waivers/reductions denied | 7 |
| No-response rows | 51 |
| Hard bounces / address failures | 13 |
| Petition identifiers filed | 18 (19 filings) |
| Petition orders received | 0 |

The fee total is a first-recorded-quote measure. Some threads carry
multiple invoices or revised invoices; the scoreboard's notes column
identifies the known multi-invoice case rather than adding superseded
quotes together.

## What changed after the first publication build

- **Decoded and post-waiver payment exports arrived.** OWRD supplied a
  decoded re-export with program/object title columns at no charge
  (14,358 rows in the working normalized table). The Oregon State Fire
  Marshal produced a 3,958-row vendor export after its fee waiver was
  approved, also at no charge. The Criminal Justice Commission supplied
  a 3,429-row accounts-payable extract at no charge.
- **The Columbia River Gorge Commission produced a small-agency manual
  workbook.** The Commission said it does not use accounting software.
  Its workbook covers FY2024, FY2025, and FY2027-to-date, with 1,368
  nonzero rows totaling $2,262,504.41. It is machine-readable, but it
  lacks fund, department, and payment-document fields. The workbook is
  a useful contrast case: an agency can produce clean Excel and still
  leave the public without the context needed to connect payments to
  accounts, contracts, or decisions.
- **The Eugene millrace custodianship question substantially
  resolved.** The City produced six no-charge purchase-order lines for
  the current diversion-study project and four no-charge
  contract-register PDFs. The contract file includes the 1968 Millrace
  agreement register file, later path/stormwater agreements, and the
  2018 purchase and sale agreement under which the City bought the
  millrace and Riverfront Parkway parcel from the University of Oregon
  for $3,718,000. Finding F8 has been rewritten accordingly.
- **The millrace performance-record question remains open.** The
  released PRR-2026-981 files are contract records, not visible records
  of post-1977 performance such as annual channel cleaning, City-owned
  bridge maintenance, or the University/EWEB energy-exchange account.
  On 2026-12-07 RRG sent a narrow completeness/search-scope challenge
  asking which custodians and record series were searched. No payment
  was authorized.
- **The PERS fee posture is narrower but still unpaid.** PERS reported
  that its FY2025 payment-level review was complete and that substituting
  a vendor-level summary would not reduce the completed-review fee; its
  lowest stated fee remains $112.50. RRG replied with a count-first /
  top-vendor narrowing question and expressly did not authorize payment
  or additional work.
- **The working payment corpus grew, but row-level republication remains
  undecided.** Internally, the normalized table now holds 230,212 rows
  across 12 agency/record-kind slices. Before publishing row-level data,
  RRG is separating payments from purchase-order lines, checking
  person-payee republication risk, documenting fiscal-year gaps, and
  deciding whether the public dataset should be row-level, aggregated,
  or both.

## Methods caveat now visible in the corpus

The canonical wave-2 wording asked for FY2024, FY2025, and the current
fiscal year to date. Because the current fiscal year is now FY2027,
several compliant productions contain FY2024, FY2025, and FY2027-to-date
but no FY2026 rows. That is a request-template artifact, not evidence
of agency evasion. Future asks need to name FY2026 explicitly.

## What this update does not claim

These counts describe this request corpus, not all Oregon records
practice. A produced-status row can denote a full payment export, a
small contract file, a completeness certification, or production through
an existing public link; the per-request row and request page control
the meaning. No nonresponse count, fee count, or completeness challenge
here is, standing alone, evidence of bad faith.

## Near-term publication path

1. Keep the scoreboard current as responses arrive.
2. Publish the millrace custody update with the corrected F8 analysis.
3. Decide the normalized-payments publication format before releasing
   row-level payment data.
4. Wait for two interpretive responses before extending the analysis:
   the Department of Administrative Services portal-feed specification
   request and the City of Eugene millrace completeness response.
5. Publish the next digest after those responses or at the next monthly
   boundary, whichever comes first.

## 2026-12-16 update — ODOE reconciliation gap (F9)

The Department of Energy acknowledged its first attachment was the
wrong workbook and produced the corrected register (3,939 rows,
$23,433,619.67, FY2024–FY2026). Reconciled against the agency's own
transparency-portal totals ($38.97M / $40.32M / $38.36M for the same
three fiscal years), the produced register covers only 12–28% — and
the gap runs both directions: the portal carries a ~$12.5M/yr State
Treasury disbursement and a ~$6.5M/yr weatherization-rebate contractor
class with zero register rows, while the register's $684,596 payment
to the City of Forest Grove has zero portal rows. Published as finding
F9 with both extracts, the payee-level decomposition, and
deterministic matching rules at
`data/reconciliation/odoe_fy2024_2026/`. An instrument-scope question
and the FY2027-to-date extension are pending on the request thread.

Same mail run: the Board of Pharmacy FY24-backfilled register (1,433
rows, $4.54M) was absorbed into the normalized corpus (now 235,370
rows across 12 agencies); Oregon PERS confirmed closure with its
2,374-row report unreleased behind the $112.50 fee floor; Eugene SD 4J
acknowledged under ORS 192.324(2); and the City of Eugene corrected a
"3h" typo — 6h controls on millrace INV-1 ($266.11 after the 20%
public-interest reduction). The scoreboard snapshot now dates
2026-12-16.

## 2026-12-28 update — ODOE FY27 extension (F9 addendum) + millrace item-3 close

ODOE answered the FY2027-to-date extension ask with a 607-row register
($8,122,763.82, invoice dates 2026-07-01 through 2026-12-22 —
invoice-date keyed, stated in the packet). Cumulative produced
coverage is now FY2024 → FY2027-YTD, $31,556,383.49 in 4,546 rows.
The portal had no FY2027 rows posted at pull time, so a same-period
check for FY27 isn't possible yet — but the gap's mechanism is now
measurable without one: the FY27 file is the same export extended and
the classes missing from the FY2024–26 register stay missing (State
Treasury register rows total $3,156.66 against the portal's ~$12.5M/yr
disbursement class). The divergence is an instrument-scope property,
not a timing artifact; the consolidated scope question is the open
step. Packet: `data/reconciliation/odoe_fy2027_ytd/`.

Same mail run closed the City of Eugene millrace completeness item:
after three narrowing rounds the City held its existence-research
estimate at $133.06 — a count unknowable until the priced search ran —
so the charge was declined, item 3 withdrawn, and closure of
PRR-2026-981 requested (items 1, 2, and 4 satisfied by the November
24 release). The fee-floor datum is recorded on the request page.
The scoreboard snapshot now dates 2026-12-28.
