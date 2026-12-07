# Memory Chip Monitor: Micron, Samsung Electronics and SK hynix

**Interactive page:** https://leepinpin1225-hub.github.io/#p9 · **Daily brief:** [report/memory_daily_brief.md](report/memory_daily_brief.md)

A daily-news style brief on the three memory makers after the 4 December 2026 AI selloff, read through five lenses: buy side, sell side, consumer, valuation and liquidity. Every figure is in a CSV with a source, and the whole dataset can be rebuilt in SQL Server.

## Findings (latest reported quarter, calendar Q3 2026)

| | Revenue vs a year earlier | Operating margin (a year earlier) | Forward P/E, 3 Dec 2026 |
|---|---|---|---|
| Micron | +379% | 80.7% (32.3%) | 4.3x |
| SK hynix | +328% | 79.7% (46.6%) | 5.2x |
| Samsung Electronics | +127% | 55.0% (14.2%) | about 2.5x (mid-Nov) |

- Samsung's chip division made 99.2% of group operating profit in 3Q26, so the group is now close to a pure memory bet.
- On 4 December, Samsung fell 6.07%, SK hynix 6.28% and the KOSPI 5.01% on a report that OpenAI's revenue was about 20% below target.
- Micron spent USD 0.65bn on buybacks in fiscal 2026, 1.0% of its USD 62.3bn adjusted free cash flow; it can step up buybacks from 9 December.
- Cheap on earnings, full on sales: forward P/S of 3.1-3.6x sits near the top of the DRAM sector's 0.7-3.2x EV/sales range over past cycles.
- The first price crack: 128Gb MLC NAND contract prices fell 8.0% in November, the first monthly fall in 23 months.

## Repository

```
data/*.csv                     quarterly results, valuation, events, consumer prices, liquidity; each row has a source_id
data/sources.csv               26 sources with links (SEC filings and company newsrooms first)
data/page_data.json            figures exported for the interactive page
src/build_data.py              writes the CSVs from hand-checked source figures
src/memory_report.py           growth, margins, profit share, buyback vs free cash flow
src/make_sql.py                generates the SSMS lab from the CSVs
sql/lab_memory_chips.sql       SSMS lab: data checks, LAG, self-join YoY, PIVOT, conditional aggregation
report/memory_daily_brief.md   the brief: headline, what happened, five lenses, what to watch
```

Run `python src/build_data.py && python src/memory_report.py && python src/make_sql.py`, then open the SQL file in SSMS and run it top to bottom.

## Method notes

- Companies are compared on growth rates and margins, not revenue, because Micron reports in USD on a fiscal year ending in early September and the Korean firms in KRW on calendar quarters. Micron's fiscal quarters are mapped to the nearest calendar quarter.
- Samsung's 2Q26 revenue and operating profit are derived from the stated 14% and 20% quarter-on-quarter growth and are flagged `is_derived = 1`.
- Valuation multiples come from third-party sources on the dates shown and move every day.

This is analysis for study, not investment advice. Built with Python and T-SQL, with Claude as a coding assistant. Every figure was checked against its source.

Pin-Hsuan (Jane) Lee, University of Warwick
