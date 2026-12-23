# Price and returns

Read [the Equibles MCP contract](mcp-contract.md). Answer how a stock has traded with settled data, labeled by date and currency.

## Fetch by question

- **Latest price:** `ShowStockSnapshot` when one stock's price is the question (intraday on plans that include it, else the settled close). For several, or beside a chart, `GetLatestClosingPrices` (up to 25 tickers) for the settled close, one-session change and 52-week closing range, or during a session `GetLiveQuote` (up to 25) for the last trade, session and time.
- **History and returns:** `ShowPriceChart` with `symbol`, `startDate` and `endDate`. For more than about a year use `interval: weekly` or `monthly`. When the answer is cut to 60 rows, its key figures still hold the first and last bar and the high and low; pass `maxResults` (up to 500) only when you need every bar. `GetStockPrices` takes the same dates for further tickers or beside another card.
- **Intraday:** `ShowPriceChart` with an intraday `interval` (`1min` to `240min`) and dates, or `GetIntradayStockPrices` for bars that feed a backtest; `session: extended` for pre-market and after-hours on US listings.
- **Splits:** `GetStockSplits` says whether stored prices are already restated across each split. A restated split needs no adjustment; an unconfirmed one is a break in the series.
- **Dividends:** `GetDividendHistory` for ex-dates and amounts per share.
- **What it trades with:** `GetCorrelatedStocks` with `scope` `Industry`, `Sector` or `Market` and `direction` `Positive` or `Negative`.
- **Technicals:** `ShowPriceChart` with `indicators` as ids and optional parameters (`rsi, sma(50), sma(200), macd(12,26,9), bbands`) on a daily chart: up to 10 indicators in one call, in one table by date. `GetTechnicalIndicators` takes the same ids for further tickers, beside another card or for values that only feed a calculation. `ListTechnicalIndicators` names every id (trend, momentum, volatility and volume families) with its parameters and columns. For a coin or a currency pair, set `market` ([crypto and forex](crypto-and-forex.md)); a bare `BTC` is a stock ticker here. For a quick read across many tickers, `ScreenStocks` with `tickers` and `columns: rsi, pricesma50, pricesma200, volatility, beta, relativevolume`.
- **The market itself:** `ShowPriceChart` with symbol `VIX` when volatility is the question, `GetVixHistory` beside a stock; an index ETF (`SPY`, `QQQ`, `IWM`) from `GetStockPrices` as the benchmark.

## Calculate

- Sort bars oldest first. Measure a return from the close on or before each anchor date to the close on or before the end date; name both dates.
- Price return excludes dividends. For total return, add the dividends whose ex-dates fall in the window and say the result is approximate (no reinvestment timing).
- Annualize only periods longer than a year, and say so.
- A non-US listing is in its trading currency. Convert with [crypto and forex](crypto-and-forex.md) rates only if asked, and state the rate's date.
- Volume on the latest session may still be settling.
- A listing outside the US can have a close newer than its newest full daily bar: the `Newer closes` rows of `GetLatestClosingPrices`, and the close `ShowStockSnapshot` leads with. Report it as the latest close with its date; open, high, low, volume and the 52-week range come from the older full bar, so date them separately.

## Output

Lead with the move (for example "+18.4% from the 2025-12-31 close to the 2026-11-27 close"), then the range, drawdown from the high, and any splits or dividends that matter. For comparisons, one table with the same window for every ticker.

**Card (first call):** `ShowPriceChart` with the symbol and dates, or `ShowStockSnapshot` for one stock's latest price. For several tickers, the main subject if there is one; the rest come from the data tools.
