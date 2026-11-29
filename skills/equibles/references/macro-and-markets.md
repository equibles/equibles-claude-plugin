# Macro and markets

Read [the Equibles MCP contract](mcp-contract.md). Answer with the series as published, dated, and with the transform named.

## Fetch by question

- **Today's dashboard:** `GetLatestEconomicIndicators` with `category` (`InterestRates`, `YieldSpreads`, `CorporateBondSpreads`, `Inflation`, employment, GDP, housing and more) and `country` (`US` or `CA`).
- **One series over time:** `SearchEconomicIndicators` to find the series id (rates, inflation, jobs, GDP, housing, market indicators; US and Canadian), then `GetEconomicIndicator` with `seriesId`, dates and `transform: yoy` for year-over-year change (in points for a series already in percent).
- **The yield curve:** the Treasury series for each tenor, or the spread series (for example 10-year minus 2-year), from the same tools.
- **What's coming:** `GetEconomicCalendar` with dates, `minImportance: high` for the market movers (CPI, PPI, jobs report, GDP, FOMC) and `country`.
- **Fear gauge:** `GetVixHistory`; `GetPutCallRatios` for options sentiment.
- **Futures positioning:** `SearchCftcMarkets` to find a contract, `GetCftcPositioning` for its commercial and non-commercial positions over time, `GetLatestCftcPositioning` with `category` for the latest snapshot across contracts.
- **Is the market open:** `GetMarketStatus`; `GetMarketHolidayCalendar` for holidays and early closes.
- **Market breadth and moves:** `ScreenStocks` with an `index` and sort keys such as `change30d`; index ETFs (`SPY`, `QQQ`, `IWM`) in [price and returns](price-and-returns.md).

## Read

- Each observation has a reference period and a release date; say which you quote. Recent values can be revised.
- Monthly and quarterly series lag. "Inflation is 3.1%" needs "year over year in October, released in November".
- Seasonally adjusted and not adjusted series differ; the series id tells which.
- Commitments of Traders data is as of Tuesday, published Friday; contract counts, not dollars.
- Macro data describes conditions; don't turn it into a market forecast.

## Output

Lead with the reading and its date, then the trend over the requested window, and one or two sentences of context drawn from the series themselves.

**Card (when asked, or unasked only after a bracketed Show line):** `ShowEconomicChart`, when the user asks to see or chart a series or when "how has X moved" is the question, with the same series, dates and transform (the indicator answer names it). For VIX history, `ShowPriceChart` with symbol `VIX`.
