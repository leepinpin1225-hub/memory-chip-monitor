"""Generate sql/lab_memory_chips.sql (T-SQL for SSMS) from data/*.csv."""
import csv, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
def rows(n): return list(csv.DictReader(open(R/"data"/n, encoding="utf-8")))
def lit(v, numeric=False):
    if v in ("", None): return "NULL"
    return v if numeric else "N'" + v.replace("'", "''") + "'"
def ins(table, data, cols, numeric):
    vals = ",\n".join("  (" + ", ".join(lit(r[c], c in numeric) for c in cols) + ")" for r in data)
    return f"INSERT INTO dbo.{table} ({', '.join(cols)}) VALUES\n{vals};\n"

head = """/* =====================================================================
   SSMS lab: memory chips (Micron, Samsung Electronics, SK hynix)
   Five lenses from the daily news brief: buy side, sell side, consumer,
   valuation and liquidity. Run top to bottom in SQL Server Management Studio.
   Data: data/*.csv in this repository; every row carries a source_id.
   ===================================================================== */
IF DB_ID('MemoryLab') IS NULL CREATE DATABASE MemoryLab;
GO
USE MemoryLab;
GO
DROP TABLE IF EXISTS dbo.mem_quarterly, dbo.mem_valuation, dbo.mem_events, dbo.mem_consumer, dbo.mem_liquidity, dbo.mem_sources;

CREATE TABLE dbo.mem_sources   (source_id VARCHAR(5) PRIMARY KEY, title NVARCHAR(200), url NVARCHAR(400));
CREATE TABLE dbo.mem_quarterly (company VARCHAR(12), period VARCHAR(10), calendar_quarter CHAR(6), currency CHAR(3), unit VARCHAR(3),
                                revenue DECIMAL(12,4), operating_income DECIMAL(12,4), op_margin_pct DECIMAL(5,1), gross_margin_pct DECIMAL(5,1),
                                is_derived BIT, source_id VARCHAR(5) REFERENCES dbo.mem_sources(source_id),
                                PRIMARY KEY (company, calendar_quarter));
CREATE TABLE dbo.mem_valuation (as_of VARCHAR(10), company VARCHAR(12), metric VARCHAR(25), value DECIMAL(10,2), source_id VARCHAR(5) REFERENCES dbo.mem_sources(source_id));
CREATE TABLE dbo.mem_events    (event_date DATE, company VARCHAR(12), event_text NVARCHAR(300), price_move_pct DECIMAL(6,2), lens VARCHAR(12), source_id VARCHAR(5) REFERENCES dbo.mem_sources(source_id));
CREATE TABLE dbo.mem_consumer  (as_of VARCHAR(10), item NVARCHAR(100), value DECIMAL(10,2), unit VARCHAR(5), change_pct DECIMAL(6,2), change_basis NVARCHAR(60), lens VARCHAR(12), source_id VARCHAR(5) REFERENCES dbo.mem_sources(source_id));
CREATE TABLE dbo.mem_liquidity (as_of VARCHAR(10), company VARCHAR(12), item NVARCHAR(100), value DECIMAL(10,2), unit VARCHAR(10), source_id VARCHAR(5) REFERENCES dbo.mem_sources(source_id));
GO
"""
body = ins("mem_sources", rows("sources.csv"), ["source_id","title","url"], set())
body += ins("mem_quarterly", rows("quarterly_results.csv"),
   ["company","period","calendar_quarter","currency","unit","revenue","operating_income","op_margin_pct","gross_margin_pct","is_derived","source_id"],
   {"revenue","operating_income","op_margin_pct","gross_margin_pct","is_derived"})
body += ins("mem_valuation", rows("valuation_snapshot.csv"), ["as_of","company","metric","value","source_id"], {"value"})
body += ins("mem_events", rows("market_events.csv"), ["event_date","company","event_text","price_move_pct","lens","source_id"], {"price_move_pct"})
body += ins("mem_consumer", rows("consumer_prices.csv"), ["as_of","item","value","unit","change_pct","change_basis","lens","source_id"], {"value","change_pct"})
body += ins("mem_liquidity", rows("liquidity.csv"), ["as_of","company","item","value","unit","source_id"], {"value"})

queries = """GO
/* ---------- 0. Data checks: run these first ---------- */
-- 0a. Every row must point to a source (expect 0 rows)
SELECT 'quarterly' AS tbl, COUNT(*) AS missing FROM dbo.mem_quarterly WHERE source_id IS NULL
UNION ALL SELECT 'valuation', COUNT(*) FROM dbo.mem_valuation WHERE source_id IS NULL;
-- 0b. Fill operating margin where only income is given, then flag derived rows
SELECT company, calendar_quarter,
       COALESCE(op_margin_pct, CAST(100.0 * operating_income / revenue AS DECIMAL(5,1))) AS op_margin_pct,
       CASE WHEN is_derived = 1 THEN 'derived from stated growth rates' ELSE 'reported' END AS status
FROM dbo.mem_quarterly ORDER BY company, calendar_quarter;

/* ---------- 1. Buy side: is earnings momentum still rising? ---------- */
-- Revenue growth versus the previous reported quarter (LAG), each company in its own currency
SELECT company, period, calendar_quarter, revenue,
       LAG(revenue) OVER (PARTITION BY company ORDER BY calendar_quarter) AS prev_revenue,
       CAST(100.0 * (revenue / NULLIF(LAG(revenue) OVER (PARTITION BY company ORDER BY calendar_quarter), 0) - 1) AS DECIMAL(6,1)) AS growth_vs_prev_pct
FROM dbo.mem_quarterly WHERE company <> 'SAMSUNG_DS'
ORDER BY company, calendar_quarter;

/* ---------- 2. Sell side: same quarter a year apart (self-join) ---------- */
SELECT n.company,
       CAST(100.0 * (n.revenue / p.revenue - 1) AS DECIMAL(6,0)) AS revenue_yoy_pct,
       COALESCE(p.op_margin_pct, CAST(100.0 * p.operating_income / p.revenue AS DECIMAL(5,1))) AS op_margin_2025Q3,
       COALESCE(n.op_margin_pct, CAST(100.0 * n.operating_income / n.revenue AS DECIMAL(5,1))) AS op_margin_2026Q3
FROM dbo.mem_quarterly n
JOIN dbo.mem_quarterly p ON p.company = n.company AND p.calendar_quarter = '2025Q3'
WHERE n.calendar_quarter = '2026Q3';

-- How much of Samsung's operating profit came from the chip (DS) division?
SELECT CAST(100.0 * ds.operating_income / g.operating_income AS DECIMAL(5,1)) AS ds_share_of_group_op_pct
FROM dbo.mem_quarterly ds JOIN dbo.mem_quarterly g ON g.company = 'SAMSUNG' AND g.calendar_quarter = ds.calendar_quarter
WHERE ds.company = 'SAMSUNG_DS';

/* ---------- 3. Consumer: who pays for the memory boom? ---------- */
SELECT as_of, item, value, unit, change_pct, change_basis
FROM dbo.mem_consumer ORDER BY change_pct DESC;

/* ---------- 4. Valuation: forward P/E and P/S side by side (PIVOT) ---------- */
SELECT company, [forward_pe], [forward_ps],
       CAST(100.0 / [forward_pe] AS DECIMAL(5,1)) AS earnings_yield_pct
FROM (SELECT company, metric, value FROM dbo.mem_valuation WHERE as_of = '2026-12-03') s
PIVOT (MAX(value) FOR metric IN ([forward_pe], [forward_ps])) pv;

-- Where does a 3.1x-3.6x P/S sit against the DRAM sector's EV/sales range over past cycles?
SELECT MAX(CASE WHEN metric = 'ev_sales_low' THEN value END) AS cycle_low,
       MAX(CASE WHEN metric = 'ev_sales_high' THEN value END) AS cycle_high
FROM dbo.mem_valuation WHERE company = 'DRAM_SECTOR';

/* ---------- 5. Liquidity: cash returned vs cash generated; event-day moves ---------- */
SELECT MAX(CASE WHEN item = 'Spent on public buybacks' THEN value END) AS spent_bn,
       MAX(CASE WHEN item = 'Adjusted free cash flow' AND as_of = 'FY2026' THEN value END) AS fcf_bn,
       CAST(100.0 * MAX(CASE WHEN item = 'Spent on public buybacks' THEN value END)
            / MAX(CASE WHEN item = 'Adjusted free cash flow' AND as_of = 'FY2026' THEN value END) AS DECIMAL(5,1)) AS spent_pct_of_fcf
FROM dbo.mem_liquidity WHERE company = 'MU';

SELECT event_date, company, price_move_pct, event_text
FROM dbo.mem_events WHERE price_move_pct IS NOT NULL ORDER BY price_move_pct;

/* ---------- Interview practice ----------
Q1. Micron trades on about 4x forward earnings. Why might that not be cheap?
A1. Memory is cyclical. P/E looks lowest at the top of the cycle because the market does not expect peak
    earnings to last. Check it against price-to-sales or EV/sales versus past cycles and against how much of
    next year's supply is already under contract.
Q2. Samsung earned KRW 107.4tn of operating profit in 3Q26. What does query 2b tell a buy-side analyst?
A2. About 99% came from the DS division, so the group's earnings are now almost a pure memory bet;
    the phone and appliance businesses do not diversify it, and higher memory prices raise their costs.
Q3. Why compare companies on growth and margins rather than on revenue in one currency?
A3. Micron reports in USD on a fiscal year ending in early September, the Korean firms in KRW on calendar
    quarters. Converting at one exchange rate would mix currency moves with business moves; growth rates
    and margins are currency-neutral, and the calendar_quarter column lines up the periods.
*/
"""
(R/"sql"/"lab_memory_chips.sql").write_text(head + body + queries, encoding="utf-8")
print((R/"sql"/"lab_memory_chips.sql").stat().st_size)
