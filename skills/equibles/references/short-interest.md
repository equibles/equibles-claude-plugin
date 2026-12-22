# Short interest

Read [the Equibles MCP contract](mcp-contract.md). Short data comes in several kinds with different meanings and dates. Name the kind each time.

## Fetch by question

- **The short position:** `GetShortInterest` (FINRA, twice a month): shares short, change, average daily volume and days to cover per settlement date, restated onto today's split basis. Short interest as a percent of shares: `ScreenStocks` with `tickers` and `columns: shortinterest, daystocover, squeezescore`.
- **Daily short selling:** `GetShortVolume`: short volume as a share of volume reported to FINRA facilities (off-exchange) each day. It is not the short position and not consolidated volume; high readings are normal for many stocks because market makers short to fill buyers.
- **Dark pools and OTC:** `GetOffExchangeVolume` (weekly ATS and non-ATS volume).
- **Fails to deliver:** `GetFailsToDeliver` (SEC, twice a month): the outstanding balance on each settlement date. Never sum it across dates.
- **Squeeze candidates:** `GetShortSqueezeScores` ranks stocks by a peer-relative 0 to 100 score (short interest, days to cover, price against VWAP, short-volume trend, fails, catalysts); give `ticker` for one stock's score and factor breakdown. Set `minMarketCap` and `minDollarVolume` floors to drop illiquid names.
- **Market-wide:** `GetShortInterestSnapshot` (latest settlement, sorted by days to cover; set `minAvgDailyVolume` to drop capped illiquid rows) and `GetLargestShortVolume` for one day.
- **Outside the US:** `GetShortInterest` with the `MIC:TICKER` reads the totals regulators publish (CIRO for Canada, Norway, Sweden); `GetShortPositionDisclosures` reads the net short positions named holders disclosed to European registers. Disclosures are not total short interest: never add them up.

## Read

- Short interest lags: each settlement is published some days after its date. Say the settlement date, and how old it is when that matters.
- Days to cover depends on volume; a falling ratio can mean more trading, not fewer shorts.
- FINRA caps days to cover at 999.99; capped rows are illiquid names, not the most-shorted.
- A squeeze score is a screen for conditions, not a prediction.
- Borrow cost and utilization are not in Equibles; don't state them.

## Output

Lead with the current position (shares short, percent of shares, days to cover, settlement date) and its trend over the last six to twelve settlements, then daily short volume or fails only if they add something, and the squeeze score if asked.

**Card:** none; if the user asks to see the price alongside, `ShowPriceChart`.
