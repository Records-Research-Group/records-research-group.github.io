#!/usr/bin/env python3
# provenance: author=devin-session; created=2026-12-28; source=hand-written;
# purpose=build the ODOE FY2027-YTD register packet
# (data/reconciliation/odoe_fy2027_ytd/) extending finding F9 — the
# agency's FY27-to-date extension production (response_034_03.eml,
# "PRR 070126 through 122826.xlsx") normalized and reconciled against
# the transparency portal's FY2027 rows (verified absent at pull time);
# intent=build-tool
"""Build the ODOE FY2027-YTD reconciliation packet.

The FY27 extension workbook is the same agency export run through
present, but carries a *narrower* column set than the FY2024-26
workbook: PCA / AOBJ / Amount / Invoice # / Vendor #+Suffix / Vendor /
Invoice Date / Date Received — no Batch/Effective Date, Doc Number,
Invoice Description, or Contract/PO/PR/EMP/Acct. Fiscal year is
therefore assigned by **Invoice Date** (FY24-26 used Effective Date,
Batch Date fallback). Both are agency payment-date conventions; the
difference is documented, not hidden.

Filename window denotes 2026-07-01 -> 2026-12-28; verified against
row dates (max invoice date observed: 2026-12-22).
"""
import csv, json, re, urllib.request
from pathlib import Path

import openpyxl

AI_HUB = Path(r"C:\Users\jesse\Documents\PythonDev\ai-hub")
SITE = Path(r"C:\Users\jesse\Documents\PythonDev\records-research\records-research-group.github.io")
OUT = SITE / "data" / "reconciliation" / "odoe_fy2027_ytd"
WORKBOOK = AI_HUB / "Artifacts" / "data" / "records_responses" / "resp034_PRR_070126_through_122826.xlsx"
PORTAL_FY27 = ("https://data.oregon.gov/resource/y9g9-xsxs.json"
               "?$where=agency%3D%27330%27%20AND%20fiscal_year%3D%272027%27"
               "&$limit=50000")


def fy_of(dt):
    return str(dt.year + 1) if dt.month >= 7 else str(dt.year)


def payee_key(name):
    return re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9 ]", "", (name or "").upper())).strip()


def load_register():
    wb = openpyxl.load_workbook(WORKBOOK, read_only=True)
    ws = wb.active
    rows = []
    for v in ws.iter_rows(min_row=2, values_only=True):
        if all(c is None for c in v):
            continue
        (pca, aobj, amt, inv, vendno, vendor, invdt, rcvd, _extra) = (list(v) + [None])[:9]
        rows.append({
            "vendor": vendor or "", "amount": amt or 0.0,
            "invoice_date": invdt, "date_received": rcvd,
            "invoice": inv or "", "vendor_number_suffix": vendno or "",
            "pca": pca or "", "aobj": aobj or "",
            "fiscal_year": fy_of(invdt) if invdt else "",
        })
    return [r for r in rows if r["fiscal_year"] == "2027"]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    reg = load_register()
    por = json.loads(urllib.request.urlopen(PORTAL_FY27, timeout=120).read().decode())

    with (OUT / "agency_extract_odoe_fy2027_ytd.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["vendor", "amount", "invoice_date", "date_received",
                                          "invoice", "vendor_number_suffix", "pca", "aobj",
                                          "fiscal_year"])
        w.writeheader()
        for r in reg:
            rr = dict(r)
            rr["invoice_date"] = rr["invoice_date"].date().isoformat() if rr["invoice_date"] else ""
            rr["date_received"] = rr["date_received"].date().isoformat() if rr["date_received"] else ""
            w.writerow(rr)

    agg = {}
    for r in reg:
        k = payee_key(r["vendor"]) or "(BLANK)"
        agg[k] = round(agg.get(k, 0.0) + r["amount"], 2)
    with (OUT / "payee_summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["payee_key", "rows", "amount_usd"])
        for k, v in sorted(agg.items(), key=lambda kv: -kv[1]):
            w.writerow([k, sum(1 for r in reg if (payee_key(r["vendor"]) or "(BLANK)") == k), v])

    n_reg, tot = len(reg), round(sum(r["amount"] for r in reg), 2)
    n_blank = sum(1 for r in reg if not r["vendor"])
    comp_rows = [
        ("register_fy2027ytd_total", n_reg, "source_row", tot,
         "agency register rows, FY2027 by Invoice Date (no Effective Date in export)"),
        ("portal_fy2027_total", len(por), "source_row",
         round(sum(float(r.get("expense", 0) or 0) for r in por), 2),
         "data.oregon.gov y9g9-xsxs agency=330 fiscal_year=2027 (zero rows at pull)"),
        ("register_blank_vendor_rows", n_blank, "source_row", "",
         "register rows carrying no vendor field"),
    ]
    with (OUT / "reconciliation.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["component", "n", "count_unit", "signed_amount_usd", "basis"])
        w.writerows(comp_rows)

    print(f"register rows={n_reg} total=${tot:,.2f} blank_vendor={n_blank} "
          f"portal_fy27_rows={len(por)} -> {OUT}")


if __name__ == "__main__":
    main()
