"""Write the hand-checked source data to CSV. Every row carries a source id (see data/sources.csv)."""
import csv, pathlib
D = pathlib.Path(__file__).resolve().parents[1] / "data"

sources = [
 ("S1","Micron 8-K, fiscal Q4 2026 press release (SEC)","https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000018/a2026q4ex991-pressrelease.htm"),
 ("S2","Micron 8-K, fiscal Q3 2026 press release (SEC)","https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000013/a2026q3ex991-pressrelease.htm"),
 ("S3","Micron 8-K, fiscal Q2 2026 press release (SEC)","https://www.sec.gov/Archives/edgar/data/723125/000072312526000004/a2026q2ex991-pressrelease.htm"),
 ("S4","SK hynix newsroom, 3Q26 financial results","https://news.skhynix.com/en/q3-2026-business-results/"),
 ("S5","SK hynix 3Q26 results via PR Newswire (QoQ, YoY table)","https://www.streetinsider.com/PRNewswire/SK+hynix+Announces+3Q26+Financial+Results/27242979.html"),
 ("S6","Samsung Newsroom, third quarter 2026 results","https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results"),
 ("S7","Samsung Q3 2026 earnings call transcript (StockAnalysis)","https://stockanalysis.com/quote/krx/005930/transcripts/718820-q3-2026/"),
 ("S8","Gotrade: Micron fiscal Q1 2027 guidance and Dec 17 date","https://www.heygotrade.com/en/news/micron-earnings-preview-revenue-guidance/"),
 ("S9","I/O Fund: memory valuations as of 3 Dec 2026","https://io-fund.com/ai-stocks/micron-stock-2028-memory-outlook"),
 ("S10","BigGo Finance: memory forward P/E, Nov 2026","https://finance.biggo.com/news/51807d70-5b3c-4d23-bd1d-49b0e308e60f"),
 ("S11","CoinDesk: OpenAI revenue shortfall selloff, 4 Dec 2026","https://www.coindesk.com/markets/2026/12/04/openai-revenue-said-to-fall-short-of-target-sparking-global-ai-selloff"),
 ("S12","BigGo Finance: KOSPI close 4 Dec 2026","https://finance.biggo.com/news/bd4130fd-201c-4f4c-9697-d8c314e7aa56"),
 ("S13","Matrix News: Samsung -6.07%, SK hynix -6.28% on 4 Dec","https://web.matrixnews.in/news/vnjedfzdufgdg/samsung-and-sk-hynix-shares-fall-amid-ai-investment-concerns"),
 ("S14","SK hynix Form 6-K: Solidigm IPO review discontinued (SEC)","https://www.sec.gov/Archives/edgar/data/0002120882/000119312526429184/d159239d6k.htm"),
 ("S15","Blocks & Files: Solidigm US fab cost estimate","https://www.blocksandfiles.com/flash/2026/10/23/sk-hynix-shelves-solidigm-ipo-idea/5304938"),
 ("S16","INDmoney: Micron FY2026 free cash flow and cash","https://www.indmoney.com/blog/us-stocks/micron-stock-bigger-buybacks-free-cash-flow"),
 ("S17","Benzinga: Micron CFO on capital return from 9 Dec","https://www.benzinga.com/markets/earnings/26/10/62098102"),
 ("S18","TipRanks: Micron buyback authorisation, EV/sales history","https://www.tipranks.com/news/article/sk-hynix-vs-micron-one-ai-memory-stock-is-worth-buying-the-other-is-worth-waiting-on-says-top-investor"),
 ("S19","Shattered.io (DRAMeXchange quotes): Nov 2026 contract prices","https://shattered.io/nand-contract-price-falls-8-percent-first-drop-23-months-pc-dram-record-dec-3/"),
 ("S20","Shattered.io: retail DDR5 kit prices, Gartner device forecast","https://shattered.io/dram-prices-q4-2026-trendforce-ddr5-450-micron-54b-2026/"),
 ("S21","Chip Market Brief: TrendForce Q4 PC DRAM forecast","https://www.ebee.com/blog/pc-dram-contract-prices-forecast-st-price-reports-nov-12-2026/"),
 ("S22","Micron proxy statement FY2027: HBM 2027 supply agreements (SEC)","https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000034/mu-20261124.htm"),
 ("S23","Predictionmarkets.org: Samsung Q3 2026 net profit vs estimates","https://www.predictionmarkets.org/results-deep-dive-samsung-electronics-q3-2026-memory-booms-as-business-divisions-diverge-net-profit-misses/"),
 ("S24","Longhand Research: The Memory War (market values, Sep 2026)","https://longhandresearch.github.io/reports/The_Memory_War.pdf"),
 ("S25","TrendForce DRAM research index (Nov 2026 notes)","https://www.trendforce.com/research/category/Semiconductors/DRAM"),
 ("S26","BigGo Finance: Bank of America says the memory cycle is not over","https://finance.biggo.com/news/6028bb9d-b18e-45d1-a70a-e33b91f93884"),
]

# company, period (company's own label), calendar quarter, currency, unit, revenue, operating income, op margin %, gross margin %, is_derived, source
quarterly = [
 ("MU","FQ3 2025","2025Q2","USD","bn",9.301,None,23.3,37.7,0,"S2"),
 ("MU","FQ4 2025","2025Q3","USD","bn",11.315,None,32.3,44.7,0,"S1"),
 ("MU","FQ1 2026","2025Q4","USD","bn",13.643,None,None,56.0,0,"S3"),
 ("MU","FQ2 2026","2026Q1","USD","bn",23.860,None,67.6,74.4,0,"S2"),
 ("MU","FQ3 2026","2026Q2","USD","bn",41.456,33.318,80.4,84.6,0,"S2"),
 ("MU","FQ4 2026","2026Q3","USD","bn",54.229,None,80.7,86.8,0,"S1"),
 ("HYNIX","3Q25","2025Q3","KRW","tn",24.4489,11.3834,None,None,0,"S5"),
 ("HYNIX","2Q26","2026Q2","KRW","tn",79.3187,60.5426,None,None,0,"S5"),
 ("HYNIX","3Q26","2026Q3","KRW","tn",104.6155,83.3338,None,None,0,"S4"),
 ("SAMSUNG","3Q25","2025Q3","KRW","tn",86.1,12.2,None,None,0,"S6"),
 ("SAMSUNG","2Q26","2026Q2","KRW","tn",171.3,89.5,52.0,None,1,"S7"),
 ("SAMSUNG","3Q26","2026Q3","KRW","tn",195.3,107.4,55.0,None,0,"S6"),
 ("SAMSUNG_DS","3Q26","2026Q3","KRW","tn",147.1,106.5,None,None,0,"S6"),
]

# as_of, company, metric, value, source
valuation = [
 ("2026-12-03","MU","forward_pe",4.30,"S9"),
 ("2026-12-03","HYNIX","forward_pe",5.18,"S9"),
 ("2026-12-03","MU","forward_ps",3.11,"S9"),
 ("2026-12-03","HYNIX","forward_ps",3.60,"S9"),
 ("2026-11-20","SAMSUNG","forward_pe",2.5,"S10"),
 ("2026-11-20","MU","forward_pe",3.8,"S10"),
 ("2026-11-20","HYNIX_ADS","forward_pe",3.1,"S10"),
 ("2026-09-30","SAMSUNG","market_value_usd_bn",1374,"S24"),
 ("2026-09-30","MU","market_value_usd_bn",1237,"S24"),
 ("2026-09-30","HYNIX","market_value_usd_bn",969,"S24"),
 ("cycle","DRAM_SECTOR","ev_sales_low",0.7,"S18"),
 ("cycle","DRAM_SECTOR","ev_sales_high",3.2,"S18"),
]

# date, company, event, price move % (NULL if none), lens, source
events = [
 ("2026-10-22","HYNIX","Solidigm pre-IPO and IPO review discontinued; a US fab for Solidigm is estimated at USD 15-30bn",None,"liquidity","S14"),
 ("2026-10-28","HYNIX","3Q26: revenue KRW 104.6tn, operating profit KRW 83.3tn, first quarter above KRW 100tn revenue",None,"sell_side","S4"),
 ("2026-10-29","SAMSUNG","3Q26: operating profit KRW 107.4tn; FX cut operating profit by about KRW 10tn vs 2Q",None,"sell_side","S7"),
 ("2026-12-04","SAMSUNG","WSJ: OpenAI ended November about 20% below its internal revenue target; AI selloff",-6.07,"liquidity","S13"),
 ("2026-12-04","HYNIX","Same day: SK hynix falls with the AI selloff",-6.28,"liquidity","S13"),
 ("2026-12-04","KOSPI","KOSPI closes at 5,241.55, ending a six-session winning streak",-5.01,"liquidity","S12"),
 ("2026-12-09","MU","Micron can step up buybacks from this date, under its CHIPS Act agreements",None,"liquidity","S17"),
 ("2026-12-17","MU","Fiscal Q1 2027 results; guidance USD 61.5bn +/- 1.5bn revenue",None,"buy_side","S8"),
]

# as_of, item, value, unit, change, change_basis, lens, source
consumer = [
 ("2026-11","DDR4 8Gb PC DRAM contract price",28.00,"USD",1.8,"MoM %, record high","consumer","S19"),
 ("2026-11","128Gb MLC NAND contract price",28.20,"USD",-8.0,"MoM %, first fall in 23 months","consumer","S19"),
 ("2026-Q4","PC DRAM contract price forecast",None,None,15.5,"QoQ %, midpoint of 13-18%","consumer","S21"),
 ("2026-11","32GB DDR5-6000 retail kit, US",444.0,"USD",None,"midpoint of 438-450","consumer","S20"),
 ("forecast","PC shipments (Gartner)",None,None,-10.4,"%","consumer","S20"),
 ("forecast","Smartphone shipments (Gartner)",None,None,-8.4,"%","consumer","S20"),
]

# as_of, company, item, value, unit, source
liquidity = [
 ("2026-09-03","MU","Cash, marketable investments and restricted cash",73.48,"USD bn","S16"),
 ("FY2026","MU","Adjusted free cash flow",62.31,"USD bn","S16"),
 ("FQ4 2026","MU","Adjusted free cash flow",33.20,"USD bn","S16"),
 ("2026","MU","Share repurchase authorisation",35.16,"USD bn","S18"),
 ("FY2026","MU","Spent on public buybacks",0.65,"USD bn","S16"),
 ("2026-10","HYNIX","Planned shareholder returns incl. Kioxia gains",100.0,"KRW tn","S4"),
]

def w(name, header, rows):
    with open(D / name, "w", newline="", encoding="utf-8") as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)

w("sources.csv", ["source_id","title","url"], sources)
w("quarterly_results.csv", ["company","period","calendar_quarter","currency","unit","revenue","operating_income","op_margin_pct","gross_margin_pct","is_derived","source_id"], quarterly)
w("valuation_snapshot.csv", ["as_of","company","metric","value","source_id"], valuation)
w("market_events.csv", ["event_date","company","event_text","price_move_pct","lens","source_id"], events)
w("consumer_prices.csv", ["as_of","item","value","unit","change_pct","change_basis","lens","source_id"], consumer)
w("liquidity.csv", ["as_of","company","item","value","unit","source_id"], liquidity)
print("written", sorted(p.name for p in D.iterdir()))
