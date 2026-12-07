"""Compute the figures quoted in the brief from data/*.csv and export them for the web page.

Run:  python src/memory_report.py
"""
import csv, json, pathlib
D = pathlib.Path(__file__).resolve().parents[1] / "data"

def rows(name):
    with open(D / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))

num = lambda x: None if x in ("", None) else float(x)
q = rows("quarterly_results.csv")
for r in q:
    r["revenue"], r["operating_income"] = num(r["revenue"]), num(r["operating_income"])
    r["op_margin_pct"] = num(r["op_margin_pct"])
    if r["op_margin_pct"] is None and r["operating_income"] is not None:
        r["op_margin_pct"] = round(100 * r["operating_income"] / r["revenue"], 1)

def get(co, cq):
    return next(r for r in q if r["company"] == co and r["calendar_quarter"] == cq)

out = {}
# 1. Growth, same calendar quarter a year apart (each company in its own currency)
for co in ("MU", "HYNIX", "SAMSUNG"):
    now, before = get(co, "2026Q3"), get(co, "2025Q3")
    out[co] = {
        "rev_yoy_pct": round(100 * (now["revenue"] / before["revenue"] - 1)),
        "op_margin_now": now["op_margin_pct"], "op_margin_year_ago": before["op_margin_pct"],
    }
# 2. How much of Samsung's profit is the chip division
ds, grp = get("SAMSUNG_DS", "2026Q3"), get("SAMSUNG", "2026Q3")
out["SAMSUNG"]["ds_share_of_op_pct"] = round(100 * ds["operating_income"] / grp["operating_income"], 1)
out["SAMSUNG"]["ds_op_margin_pct"] = round(100 * ds["operating_income"] / ds["revenue"], 1)
# 3. Micron guidance vs last quarter
out["MU"]["guide_fq1_27_qoq_pct"] = round(100 * (61.5 / get("MU", "2026Q3")["revenue"] - 1), 1)
# 4. Liquidity: buyback authorisation as % of market value; FCF vs buybacks
liq = {(r["company"], r["item"], r["as_of"]): float(r["value"]) for r in rows("liquidity.csv")}
out["MU"]["buyback_spent_pct_of_fcf"] = round(100 * liq[("MU","Spent on public buybacks","FY2026")] / liq[("MU","Adjusted free cash flow","FY2026")], 1)

series = [{k: r[k] for k in ("company","period","calendar_quarter","currency","revenue","op_margin_pct","is_derived")} for r in q if r["company"] != "SAMSUNG_DS"]
page = {"metrics": out, "quarters": series,
        "valuation": rows("valuation_snapshot.csv"), "events": rows("market_events.csv"),
        "consumer": rows("consumer_prices.csv"), "liquidity": rows("liquidity.csv")}
(D / "page_data.json").write_text(json.dumps(page, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
