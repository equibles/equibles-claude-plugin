# Earnings reaction

Read [the Equibles MCP contract](mcp-contract.md). The price move is the market's observable verdict on each print. Measure it, and, unlike a price-only study, set it against the consensus that stood before each release.

## Fetch

1. **The report dates.** `ListInvestorEvents` with `eventType: EarningsCall` and `limit` 8 to 12: each call's UTC start and fiscal period. A call before the open reacts that session; after the close, the next.
2. **Prices.** One `GetStockPrices` call covering the whole span (daily bars, `maxResults` up to 500; split into two calls for more than about two years).
3. **What was reported.** `GetFinancialFact` for `revenue` and `eps-diluted` with the quarterly periods (one call each).
4. **The surprise, when asked or for the last four prints:** `GetAnalystEstimates` with `asOf` at the start of each release day (UTC). One call per print, so cap it at four unless the user asks for more and accepts the cost.
5. **Context, only on request:** `GetEarningsBrief` for why a print moved the stock; `GetOptionTermStructure` for the implied move of the next report, to compare with the history.

## Calculate

- Headline each print with the close before the reaction session to the close of the reaction session. Name both dates and say the window can include news unrelated to earnings.
- For "how does it usually trade": the average and median absolute move, how often it rose, the largest moves, and drift from the reaction close to 5 and 21 sessions later (mark windows not yet complete).
- Set revenue and EPS against the prior quarter and the year-ago quarter, and against pre-release consensus where fetched (matching EPS basis).
- Keep returns raw; a benchmark (`SPY` or a sector ETF over the same sessions) is context, not an adjustment, unless the user asks for excess returns.
- Compare the next print's implied move with the historical average move, if fetched; that is positioning, not a forecast.

## Output

Default: the latest print plus a four-quarter table (date, revenue and EPS against consensus, reaction) and a two-sentence read. Expand to 8 to 12 quarters with drift statistics only when the user asks how the stock usually trades.

**Card (when asked, or unasked only after a bracketed Show line):** none by default; `ShowPriceChart` around one print if the user asks to see it.
