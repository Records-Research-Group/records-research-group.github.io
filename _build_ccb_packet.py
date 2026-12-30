#!/usr/bin/env python3
# provenance: author=devin-session; created=2026-12-30; source=hand-written;
# purpose=build the CCB FY2024-FY2027YTD register packet
# (data/reconciliation/ccb_fy2024_2027ytd/) — the Construction Contractors
# Board's fee-waived production (response_070_07.eml, "Copy of PRR- Records
# Research Group 1.xlsx", received 2026-12-29) normalized and reconciled
# against the transparency portal's CCB rows (y9g9-xsxs agency=915);
# intent=build-tool
"""Build the CCB FY2024–FY2027-YTD reconciliation packet.

The agency export is a pivot-style sum: FUND x VENDOR_NAME x
BATCH_DATE -> "Sum of SFMS_TRANS_AMT". Payment-level granularity
(per-transaction-date rows) but no document number, invoice, or
expenditure class. Fiscal year is assigned by BATCH_DATE (the agency
payment-date convention).

Window: register rows run 2023-07-06 .. 2026-12-14 = FY2024 through
FY2027-to-date — matching the confirmed ask (FY24+FY25+FY26+FY27TD;
the FY26 addition was the agency's own scope catch, 2026-11-25).
"""
import csv, json, re, urllib.request
from collections import defaultdict
from pathlib import Path

import openpyxl

AI_HUB = Path(r"C:\Users\jesse\Documents\PythonDev\ai-hub")
SITE = Path(r"C:\Users\jesse\Documents\PythonDev\records-research\records-research-group.github.io")
OUT = SITE / "data" / "reconciliation" / "ccb_fy2024_2027ytd"
WORKBOOK = AI_HUB / "Artifacts" / "data" / "records_responses" / "resp070_PRR_Records_Research_Group_1.xlsx"
PORTAL = ("https://data.oregon.gov/resource/y9g9-xsxs.json"
          "?agency=915&$limit=50000")


def fy_of(dt):
    return dt.year + 1 if dt.month >= 7 else dt.year


def payee_key(name):
    return re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9 ]", "", (name or "").upper())).strip()


def load_register():
    wb = openpyxl.load_workbook(WORKBOOK, read_only=True)
    ws = wb.active
    rows = []
    for fund, vendor, batch_date, amt in ws.iter_rows(min_row=2, values_only=True):
        if not vendor or batch_date is None:
            continue
        rows.append({
            "vendor": str(vendor).strip(),
            "amount": round(float(amt or 0), 2),
            "batch_date": batch_date.date().isoformat(),
            "fund": str(fund).strip(),
            "fiscal_year": fy_of(batch_date),
        })
    return rows


def load_portal():
    req = urllib.request.Request(PORTAL, headers={"User-Agent": "records-research"})
    raw = json.loads(urllib.request.urlopen(req, timeout=60).read())
    rows = []
    for r in raw:
        rows.append({
            "fiscal_year": int(r["fiscal_year"]),
            "vendor": r["vendor"].strip(),
            "expense": float(r["expense"]),
            "expend_class": r.get("expend_class", ""),
            "expend_class_1": r.get("expend_class_1", ""),
        })
    return rows


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    reg = load_register()
    port = load_portal()

    with open(OUT / "agency_extract_ccb_fy2024_2027ytd.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["vendor", "amount", "batch_date", "fund", "fiscal_year"])
        w.writeheader(); w.writerows(reg)

    with open(OUT / "portal_extract_ccb.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["fiscal_year", "vendor", "expense", "expend_class", "expend_class_1"])
        w.writeheader(); w.writerows(port)

    payee = defaultdict(lambda: [0, 0.0])
    for r in reg:
        k = payee_key(r["vendor"])
        payee[k][0] += 1; payee[k][1] += r["amount"]
    with open(OUT / "payee_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["payee_key", "rows", "amount_usd"])
        for k, (n, a) in sorted(payee.items(), key=lambda x: -x[1][1]):
            w.writerow([k, n, round(a, 2)])

    # reconciliation: per-FY register vs portal + two-direction payee absences
    reg_fy = defaultdict(float); reg_fy_n = defaultdict(int)
    for r in reg:
        reg_fy[r["fiscal_year"]] += r["amount"]; reg_fy_n[r["fiscal_year"]] += 1
    port_fy = defaultdict(float); port_fy_n = defaultdict(int)
    port_vend_fy = defaultdict(lambda: defaultdict(float))
    for r in port:
        port_fy[r["fiscal_year"]] += r["expense"]; port_fy_n[r["fiscal_year"]] += 1
        port_vend_fy[r["fiscal_year"]][payee_key(r["vendor"])] += r["expense"]
    reg_vend_fy = defaultdict(lambda: defaultdict(float))
    for r in reg:
        reg_vend_fy[r["fiscal_year"]][payee_key(r["vendor"])] += r["amount"]

    lines = ["component,n,count_unit,signed_amount_usd,basis"]
    for fy in sorted(reg_fy):
        rt, pt = round(reg_fy[fy], 2), round(port_fy.get(fy, 0.0), 2)
        lines.append(f'register_fy{fy}_total,{reg_fy_n[fy]},source_row,{rt},"agency register rows, FY by Batch Date"')
        if fy in port_fy:
            lines.append(f"portal_fy{fy}_total,{port_fy_n[fy]},source_row,{pt},data.oregon.gov y9g9-xsxs agency=915 fiscal_year")
        else:
            lines.append(f"portal_fy{fy}_total,0,source_row,0,data.oregon.gov y9g9-xsxs agency=915 fiscal_year={fy} (zero rows at pull)")
        lines.append(f"gap_fy{fy}_register_minus_portal,,,{round(rt - pt, 2)},register_total - portal_total")
        rv, pv = reg_vend_fy[fy], port_vend_fy[fy]
        ro = {k: v for k, v in rv.items() if k not in pv}
        po = {k: v for k, v in pv.items() if k not in rv}
        shared = {k: rv[k] - pv[k] for k in rv.keys() & pv.keys()}
        lines.append(f"component_fy{fy}_register_only_payees,{len(ro)},payee_key,{round(sum(ro.values()), 2)},payees in register extract absent from portal extract")
        lines.append(f"component_fy{fy}_portal_only_payees,{len(po)},payee_key,{round(-sum(po.values()), 2)},payees in portal extract absent from register extract")
        lines.append(f"component_fy{fy}_shared_net_delta,{len(shared)},payee_key,{round(sum(shared.values()), 2)},sum(register - portal) over payee keys present in both")
    (OUT / "reconciliation.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # unmatched payee lists (all FY24-27 pooled, like the OWRD packet shape)
    rv_all = defaultdict(float); pv_all = defaultdict(float)
    for r in reg: rv_all[payee_key(r["vendor"])] += r["amount"]
    for r in port:
        if r["fiscal_year"] >= 2024: pv_all[payee_key(r["vendor"])] += r["expense"]
    with open(OUT / "register_only_payees.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["payee_key", "amount_usd"])
        for k in sorted(set(rv_all) - set(pv_all), key=lambda k: -rv_all[k]):
            w.writerow([k, round(rv_all[k], 2)])
    with open(OUT / "portal_only_payees.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["payee_key", "amount_usd"])
        for k in sorted(set(pv_all) - set(rv_all), key=lambda k: -pv_all[k]):
            w.writerow([k, round(pv_all[k], 2)])

    print(f"register rows: {len(reg)}  total ${sum(reg_fy.values()):,.2f}")
    print(f"portal rows: {len(port)} (FY{min(p['fiscal_year'] for p in port)}-FY{max(p['fiscal_year'] for p in port)})")
    print("packet ->", OUT)


if __name__ == "__main__":
    main()
