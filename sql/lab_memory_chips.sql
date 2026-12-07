/* =====================================================================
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
INSERT INTO dbo.mem_sources (source_id, title, url) VALUES
  (N'S1', N'Micron 8-K, fiscal Q4 2026 press release (SEC)', N'https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000018/a2026q4ex991-pressrelease.htm'),
  (N'S2', N'Micron 8-K, fiscal Q3 2026 press release (SEC)', N'https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000013/a2026q3ex991-pressrelease.htm'),
  (N'S3', N'Micron 8-K, fiscal Q2 2026 press release (SEC)', N'https://www.sec.gov/Archives/edgar/data/723125/000072312526000004/a2026q2ex991-pressrelease.htm'),
  (N'S4', N'SK hynix newsroom, 3Q26 financial results', N'https://news.skhynix.com/en/q3-2026-business-results/'),
  (N'S5', N'SK hynix 3Q26 results via PR Newswire (QoQ, YoY table)', N'https://www.streetinsider.com/PRNewswire/SK+hynix+Announces+3Q26+Financial+Results/27242979.html'),
  (N'S6', N'Samsung Newsroom, third quarter 2026 results', N'https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results'),
  (N'S7', N'Samsung Q3 2026 earnings call transcript (StockAnalysis)', N'https://stockanalysis.com/quote/krx/005930/transcripts/718820-q3-2026/'),
  (N'S8', N'Gotrade: Micron fiscal Q1 2027 guidance and Dec 17 date', N'https://www.heygotrade.com/en/news/micron-earnings-preview-revenue-guidance/'),
  (N'S9', N'I/O Fund: memory valuations as of 3 Dec 2026', N'https://io-fund.com/ai-stocks/micron-stock-2028-memory-outlook'),
  (N'S10', N'BigGo Finance: memory forward P/E, Nov 2026', N'https://finance.biggo.com/news/51807d70-5b3c-4d23-bd1d-49b0e308e60f'),
  (N'S11', N'CoinDesk: OpenAI revenue shortfall selloff, 4 Dec 2026', N'https://www.coindesk.com/markets/2026/12/04/openai-revenue-said-to-fall-short-of-target-sparking-global-ai-selloff'),
  (N'S12', N'BigGo Finance: KOSPI close 4 Dec 2026', N'https://finance.biggo.com/news/bd4130fd-201c-4f4c-9697-d8c314e7aa56'),
  (N'S13', N'Matrix News: Samsung -6.07%, SK hynix -6.28% on 4 Dec', N'https://web.matrixnews.in/news/vnjedfzdufgdg/samsung-and-sk-hynix-shares-fall-amid-ai-investment-concerns'),
  (N'S14', N'SK hynix Form 6-K: Solidigm IPO review discontinued (SEC)', N'https://www.sec.gov/Archives/edgar/data/0002120882/000119312526429184/d159239d6k.htm'),
  (N'S15', N'Blocks & Files: Solidigm US fab cost estimate', N'https://www.blocksandfiles.com/flash/2026/10/23/sk-hynix-shelves-solidigm-ipo-idea/5304938'),
  (N'S16', N'INDmoney: Micron FY2026 free cash flow and cash', N'https://www.indmoney.com/blog/us-stocks/micron-stock-bigger-buybacks-free-cash-flow'),
  (N'S17', N'Benzinga: Micron CFO on capital return from 9 Dec', N'https://www.benzinga.com/markets/earnings/26/10/62098102'),
  (N'S18', N'TipRanks: Micron buyback authorisation, EV/sales history', N'https://www.tipranks.com/news/article/sk-hynix-vs-micron-one-ai-memory-stock-is-worth-buying-the-other-is-worth-waiting-on-says-top-investor'),
  (N'S19', N'Shattered.io (DRAMeXchange quotes): Nov 2026 contract prices', N'https://shattered.io/nand-contract-price-falls-8-percent-first-drop-23-months-pc-dram-record-dec-3/'),
  (N'S20', N'Shattered.io: retail DDR5 kit prices, Gartner device forecast', N'https://shattered.io/dram-prices-q4-2026-trendforce-ddr5-450-micron-54b-2026/'),
  (N'S21', N'Chip Market Brief: TrendForce Q4 PC DRAM forecast', N'https://www.ebee.com/blog/pc-dram-contract-prices-forecast-st-price-reports-nov-12-2026/'),
  (N'S22', N'Micron proxy statement FY2027: HBM 2027 supply agreements (SEC)', N'https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000034/mu-20261124.htm'),
  (N'S23', N'Predictionmarkets.org: Samsung Q3 2026 net profit vs estimates', N'https://www.predictionmarkets.org/results-deep-dive-samsung-electronics-q3-2026-memory-booms-as-business-divisions-diverge-net-profit-misses/'),
  (N'S24', N'Longhand Research: The Memory War (market values, Sep 2026)', N'https://longhandresearch.github.io/reports/The_Memory_War.pdf'),
  (N'S25', N'TrendForce DRAM research index (Nov 2026 notes)', N'https://www.trendforce.com/research/category/Semiconductors/DRAM'),
  (N'S26', N'BigGo Finance: Bank of America says the memory cycle is not over', N'https://finance.biggo.com/news/6028bb9d-b18e-45d1-a70a-e33b91f93884');
INSERT INTO dbo.mem_quarterly (company, period, calendar_quarter, currency, unit, revenue, operating_income, op_margin_pct, gross_margin_pct, is_derived, source_id) VALUES
  (N'MU', N'FQ3 2025', N'2025Q2', N'USD', N'bn', 9.301, NULL, 23.3, 37.7, 0, N'S2'),
  (N'MU', N'FQ4 2025', N'2025Q3', N'USD', N'bn', 11.315, NULL, 32.3, 44.7, 0, N'S1'),
  (N'MU', N'FQ1 2026', N'2025Q4', N'USD', N'bn', 13.643, NULL, NULL, 56.0, 0, N'S3'),
  (N'MU', N'FQ2 2026', N'2026Q1', N'USD', N'bn', 23.86, NULL, 67.6, 74.4, 0, N'S2'),
  (N'MU', N'FQ3 2026', N'2026Q2', N'USD', N'bn', 41.456, 33.318, 80.4, 84.6, 0, N'S2'),
  (N'MU', N'FQ4 2026', N'2026Q3', N'USD', N'bn', 54.229, NULL, 80.7, 86.8, 0, N'S1'),
  (N'HYNIX', N'3Q25', N'2025Q3', N'KRW', N'tn', 24.4489, 11.3834, NULL, NULL, 0, N'S5'),
  (N'HYNIX', N'2Q26', N'2026Q2', N'KRW', N'tn', 79.3187, 60.5426, NULL, NULL, 0, N'S5'),
  (N'HYNIX', N'3Q26', N'2026Q3', N'KRW', N'tn', 104.6155, 83.3338, NULL, NULL, 0, N'S4'),
  (N'SAMSUNG', N'3Q25', N'2025Q3', N'KRW', N'tn', 86.1, 12.2, NULL, NULL, 0, N'S6'),
  (N'SAMSUNG', N'2Q26', N'2026Q2', N'KRW', N'tn', 171.3, 89.5, 52.0, NULL, 1, N'S7'),
  (N'SAMSUNG', N'3Q26', N'2026Q3', N'KRW', N'tn', 195.3, 107.4, 55.0, NULL, 0, N'S6'),
  (N'SAMSUNG_DS', N'3Q26', N'2026Q3', N'KRW', N'tn', 147.1, 106.5, NULL, NULL, 0, N'S6');
INSERT INTO dbo.mem_valuation (as_of, company, metric, value, source_id) VALUES
  (N'2026-12-03', N'MU', N'forward_pe', 4.3, N'S9'),
  (N'2026-12-03', N'HYNIX', N'forward_pe', 5.18, N'S9'),
  (N'2026-12-03', N'MU', N'forward_ps', 3.11, N'S9'),
  (N'2026-12-03', N'HYNIX', N'forward_ps', 3.6, N'S9'),
  (N'2026-11-20', N'SAMSUNG', N'forward_pe', 2.5, N'S10'),
  (N'2026-11-20', N'MU', N'forward_pe', 3.8, N'S10'),
  (N'2026-11-20', N'HYNIX_ADS', N'forward_pe', 3.1, N'S10'),
  (N'2026-09-30', N'SAMSUNG', N'market_value_usd_bn', 1374, N'S24'),
  (N'2026-09-30', N'MU', N'market_value_usd_bn', 1237, N'S24'),
  (N'2026-09-30', N'HYNIX', N'market_value_usd_bn', 969, N'S24'),
  (N'cycle', N'DRAM_SECTOR', N'ev_sales_low', 0.7, N'S18'),
  (N'cycle', N'DRAM_SECTOR', N'ev_sales_high', 3.2, N'S18');
INSERT INTO dbo.mem_events (event_date, company, event_text, price_move_pct, lens, source_id) VALUES
  (N'2026-10-22', N'HYNIX', N'Solidigm pre-IPO and IPO review discontinued; a US fab for Solidigm is estimated at USD 15-30bn', NULL, N'liquidity', N'S14'),
  (N'2026-10-28', N'HYNIX', N'3Q26: revenue KRW 104.6tn, operating profit KRW 83.3tn, first quarter above KRW 100tn revenue', NULL, N'sell_side', N'S4'),
  (N'2026-10-29', N'SAMSUNG', N'3Q26: operating profit KRW 107.4tn; FX cut operating profit by about KRW 10tn vs 2Q', NULL, N'sell_side', N'S7'),
  (N'2026-12-04', N'SAMSUNG', N'WSJ: OpenAI ended November about 20% below its internal revenue target; AI selloff', -6.07, N'liquidity', N'S13'),
  (N'2026-12-04', N'HYNIX', N'Same day: SK hynix falls with the AI selloff', -6.28, N'liquidity', N'S13'),
  (N'2026-12-04', N'KOSPI', N'KOSPI closes at 5,241.55, ending a six-session winning streak', -5.01, N'liquidity', N'S12'),
  (N'2026-12-09', N'MU', N'Micron can step up buybacks from this date, under its CHIPS Act agreements', NULL, N'liquidity', N'S17'),
  (N'2026-12-17', N'MU', N'Fiscal Q1 2027 results; guidance USD 61.5bn +/- 1.5bn revenue', NULL, N'buy_side', N'S8');
INSERT INTO dbo.mem_consumer (as_of, item, value, unit, change_pct, change_basis, lens, source_id) VALUES
  (N'2026-11', N'DDR4 8Gb PC DRAM contract price', 28.0, N'USD', 1.8, N'MoM %, record high', N'consumer', N'S19'),
  (N'2026-11', N'128Gb MLC NAND contract price', 28.2, N'USD', -8.0, N'MoM %, first fall in 23 months', N'consumer', N'S19'),
  (N'2026-Q4', N'PC DRAM contract price forecast', NULL, NULL, 15.5, N'QoQ %, midpoint of 13-18%', N'consumer', N'S21'),
  (N'2026-11', N'32GB DDR5-6000 retail kit, US', 444.0, N'USD', NULL, N'midpoint of 438-450', N'consumer', N'S20'),
  (N'forecast', N'PC shipments (Gartner)', NULL, NULL, -10.4, N'%', N'consumer', N'S20'),
  (N'forecast', N'Smartphone shipments (Gartner)', NULL, NULL, -8.4, N'%', N'consumer', N'S20');
INSERT INTO dbo.mem_liquidity (as_of, company, item, value, unit, source_id) VALUES
  (N'2026-09-03', N'MU', N'Cash, marketable investments and restricted cash', 73.48, N'USD bn', N'S16'),
  (N'FY2026', N'MU', N'Adjusted free cash flow', 62.31, N'USD bn', N'S16'),
  (N'FQ4 2026', N'MU', N'Adjusted free cash flow', 33.2, N'USD bn', N'S16'),
  (N'2026', N'MU', N'Share repurchase authorisation', 35.16, N'USD bn', N'S18'),
  (N'FY2026', N'MU', N'Spent on public buybacks', 0.65, N'USD bn', N'S16'),
  (N'2026-10', N'HYNIX', N'Planned shareholder returns incl. Kioxia gains', 100.0, N'KRW tn', N'S4');
GO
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
