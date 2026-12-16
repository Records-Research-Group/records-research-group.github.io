#!/usr/bin/env python3
# provenance: author=devin-session; created=2026-12-16; source=hand-written;
# purpose=build the ODOE FY2024-2026 portal<->register reconciliation packet
# (data/reconciliation/odoe_fy2024_2026/) supporting finding F9;
# intent=build-tool
"""Build the ODOE reconciliation packet: pulls the transparency-portal
extract (data.oregon.gov y9g9-xsxs, agency=330 ENERGY DEPT OF, FY2024-26),
extracts the agency register rows from the produced workbook, and writes
per-FY reconciliation components plus payee-level unmatched lists.

Matching rules mirror data/reconciliation/owrd_fy2025/MATCHING_RULES.md:
payee key = uppercase, strip non-[A-Z0-9 space], collapse whitespace.
Register FY = Oregon fiscal year (Jul-Jun) by Effective Date, Batch Date
fallback."""
import csv, io, json, re, urllib.request
from pathlib import Path

import openpyxl

AI_HUB = Path(r"C:\Users\jesse\Documents\PythonDev\ai-hub")
SITE = Path(r"C:\Users\jesse\Documents\PythonDev\records-research\records-research-group.github.io")
OUT = SITE / "data" / "reconciliation" / "odoe_fy2024_2026"
WORKBOOK = AI_HUB / "Artifacts" / "data" / "records_responses" / "resp034_Copy_of_PRR_070123_063026.xlsx"
PORTAL = ("https://data.oregon.gov/resource/y9g9-xsxs.json"
          "?$where=agency%3D%27330%27%20AND%20fiscal_year%20in(%272024%27,%272025%27,%272026%27)"
          "&$limit=50000")
FYS = ("2024", "2025", "2026")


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
        (batch, eff, doc, pca, aobj, amt, inv, invdsc, vendor, cpo, invdt, rcvd) = v[:12]
        eff = eff or batch
        rows.append({
            "vendor": vendor or "", "amount": amt or 0.0, "effective_date": eff,
            "batch_date": batch, "doc_number": doc or "", "pca": pca or "",
            "aobj": aobj or "", "invoice": inv or "", "invoice_desc": invdsc or "",
            "contract_po_emp_acct": cpo or "", "fiscal_year": fy_of(eff) if eff else "",
        })
    return [r for r in rows if r["fiscal_year"] in FYS]


def load_portal():
    data = json.loads(urllib.request.urlopen(PORTAL, timeout=120).read().decode())
    out = []
    for r in data:
        out.append({
            "agency": r.get("agency", ""), "agency_1": r.get("agency_1", ""),
            "budget_class": r.get("budget_class", ""), "budget_class_1": r.get("budget_class_1", ""),
            "expend_class": r.get("expend_class", ""), "expend_class_1": r.get("expend_class_1", ""),
            "vendor": r.get("vendor", ""), "vendor_st": r.get("vendor_st", ""),
            "expense": float(r.get("expense", 0) or 0), "fiscal_year": r.get("fiscal_year", ""),
        })
    return out


def tot(rows, fy):
    return round(sum(r["amount"] if "amount" in r else r["expense"] for r in rows if r["fiscal_year"] == fy), 2)


def vendor_rollup(rows, fy, amt_field, name_field):
    agg = {}
    for r in rows:
        if r["fiscal_year"] != fy:
            continue
        k = payee_key(r[name_field]) or "(BLANK)"
        agg[k] = round(agg.get(k, 0.0) + r[amt_field], 2)
    return agg


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    reg = load_register()
    por = load_portal()
    n_blank_eff = sum(1 for r in reg if r["effective_date"] == r["batch_date"] and r["effective_date"])

    with (OUT / "agency_extract_odoe_fy2024_2026.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["vendor", "amount", "effective_date", "batch_date",
                                          "doc_number", "pca", "aobj", "invoice", "invoice_desc",
                                          "contract_po_emp_acct", "fiscal_year"])
        w.writeheader()
        for r in reg:
            rr = dict(r)
            rr["effective_date"] = rr["effective_date"].date().isoformat() if rr["effective_date"] else ""
            rr["batch_date"] = rr["batch_date"].date().isoformat() if rr["batch_date"] else ""
            w.writerow(rr)

    with (OUT / "portal_extract_odoe_fy2024_2026.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["agency", "agency_1", "budget_class", "budget_class_1",
                                          "expend_class", "expend_class_1", "vendor", "vendor_st",
                                          "expense", "fiscal_year"])
        w.writeheader()
        w.writerows(por)

    comp_rows, unmatched_p, unmatched_a, shared = [], [], [], []
    for fy in FYS:
        rt, pt = tot(reg, fy), tot(por, fy)
        ra, pa = vendor_rollup(reg, fy, "amount", "vendor"), vendor_rollup(por, fy, "expense", "vendor")
        only_a = {k: v for k, v in ra.items() if k not in pa}
        only_p = {k: v for k, v in pa.items() if k not in ra}
        delta = round(sum(ra[k] - pa[k] for k in ra if k in pa), 2)
        comp_rows += [
            (f"register_fy{fy}_total", sum(1 for r in reg if r["fiscal_year"] == fy), "source_row", rt,
             "agency register rows, FY by Effective Date (Batch Date fallback)"),
            (f"portal_fy{fy}_total", sum(1 for r in por if r["fiscal_year"] == fy), "source_row", pt,
             "data.oregon.gov y9g9-xsxs agency=330 fiscal_year"),
            (f"gap_fy{fy}_register_minus_portal", "", "", round(rt - pt, 2), "register_total - portal_total"),
            (f"component_fy{fy}_register_only_payees", len(only_a), "payee_key", round(sum(only_a.values()), 2),
             "payees in register extract absent from portal extract"),
            (f"component_fy{fy}_portal_only_payees", len(only_p), "payee_key", round(-sum(only_p.values()), 2),
             "payees in portal extract absent from register extract"),
            (f"component_fy{fy}_shared_net_delta", sum(1 for k in ra if k in pa and abs(ra[k] - pa[k]) > 0.005),
             "payee_key", delta, "sum(register - portal) over payee keys present in both"),
        ]
        for k, v in sorted(only_p.items(), key=lambda kv: -kv[1]):
            unmatched_p.append((k, fy, v))
        for k, v in sorted(only_a.items(), key=lambda kv: -kv[1]):
            unmatched_a.append((k, fy, v))
        for k in sorted(set(ra) & set(pa)):
            d = round(ra[k] - pa[k], 2)
            if abs(d) > 0.005:
                shared.append((k, fy, ra[k], pa[k], d))

    with (OUT / "reconciliation.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["component", "n", "count_unit", "signed_amount_usd", "basis"])
        w.writerows(comp_rows)
    with (OUT / "unmatched_portal_only.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["payee_key", "fiscal_year", "portal_total_usd"])
        w.writerows(unmatched_p)
    with (OUT / "unmatched_production_only.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["payee_key", "fiscal_year", "register_total_usd"])
        w.writerows(unmatched_a)
    with (OUT / "shared_vendor_delta.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["payee_key", "fiscal_year", "register_usd", "portal_usd", "delta_register_minus_portal"])
        w.writerows(shared)
    with (OUT / "payee_blank_rows.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["doc_number", "fiscal_year", "effective_date", "amount", "pca", "aobj", "invoice_desc"])
        for r in reg:
            if not r["vendor"].strip():
                w.writerow([r["doc_number"], r["fiscal_year"],
                            r["effective_date"].date().isoformat() if r["effective_date"] else "",
                            r["amount"], r["pca"], r["aobj"], r["invoice_desc"]])

    sect = ["reconciliation.csv", "unmatched_portal_only.csv", "unmatched_production_only.csv",
            "shared_vendor_delta.csv", "payee_blank_rows.csv",
            "agency_extract_odoe_fy2024_2026.csv", "portal_extract_odoe_fy2024_2026.csv"]
    pkt = ["# RRG F9 verification packet — 2026-12-16", "",
           "Self-contained reproduction bundle for the ODOE FY2024–FY2026",
           "register-vs-portal reconciliation (finding F9). Everything needed",
           "to recompute is inline.", "",
           "Portal source: data.oregon.gov Socrata dataset `y9g9-xsxs` (\"Agency",
           "Expenditures — Multi-Year Report\"), `agency=330` (ENERGY, DEPT OF),",
           "`fiscal_year in (2024, 2025, 2026)` — pulled 2026-12-16. Register",
           "source: ODOE's produced payment export (RRG-34, corrected attachment",
           "`Copy of PRR 070123 063026.xlsx`, received 2026-12-16).", "",
           "Questions for the reviewer:",
           "1. Do the stated matching rules + the two extracts reproduce the",
           "   per-FY totals in reconciliation.csv (register $4.69M/$7.91M/$10.83M;",
           "   portal $38.97M/$40.32M/$38.36M)?",
           "2. Are the largest portal-only payees (OREGON STATE TREASURY,",
           "   weatherization-rebate contractors) truly absent from the register",
           "   extract — and CITY OF FOREST GROVE's $684,596 truly absent from the",
           "   portal extract?",
           "3. Any remaining reason the finding overclaims what these inputs",
           "   support (instrument-scope ambiguity is disclosed, not resolved)?", "",
           "---", "", "## Method: README", ""]
    pkt.append((OUT / "README.md").read_text(encoding="utf-8"))
    pkt += ["---", "", "## Method: MATCHING_RULES", ""]
    pkt.append((OUT / "MATCHING_RULES.md").read_text(encoding="utf-8"))
    for name in sect:
        pkt += ["---", "", f"## Data: {name}", "", "```csv",
                (OUT / name).read_text(encoding="utf-8"), "```", ""]
    (OUT / "RRG_F9_VERIFICATION_PACKET.md").write_text("\n".join(pkt), encoding="utf-8")

    print(f"register_rows={len(reg)} portal_rows={len(por)}")
    for fy in FYS:
        print(f"FY{fy}: register=${tot(reg, fy):,.2f} portal=${tot(por, fy):,.2f} "
              f"ratio={tot(reg, fy)/tot(por, fy):.1%}")
    print(f"unmatched: portal_only={len(unmatched_p)} register_only={len(unmatched_a)} shared_delta_rows={len(shared)}")


if __name__ == "__main__":
    main()
