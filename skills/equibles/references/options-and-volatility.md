# Options and volatility

Read [the Equibles MCP contract](mcp-contract.md). Option data needs a paid Equibles plan; on a plan note, say so and stop this workflow. US listings, plus TSX, TSXV and NSE where a tool says so.

## Fetch by question

- **One stock's options, implied volatility or expected move:** `ShowOptionChain` with the `ticker` and `expiration` (the nearest by default), narrowed with `minStrike`, `maxStrike` and `type`: strikes, greeks, IV, open interest, last price and volume. Where the client draws cards, its key figures add at-the-money IV, the expected move, IV rank, IV30 against realized volatility and put/call; read the tools below only for what its answer leaves out.
- **An earnings move:** read the report date (`GetUpcomingInvestorEvents`) and `GetOptionExpirations` in parallel, then call `ShowOptionChain` once with the first listed expiration after the report. Never guess an expiration.
- **Which expirations:** `GetOptionExpirations` (contract count each; `expired: true` for past ones).
- **Positioning for one expiration:** `GetOptionChainSummary`: open interest and volume by side, put/call ratios, max pain, at-the-money implied volatility, the straddle as an expected move, 25-delta skew, the strikes with the most gamma, and the most active contracts.
- **Across expirations:** `GetOptionTermStructure` (`maxExpirations` up to 12): at-the-money IV, expected move, put/call and max pain for each. The first expiration after an earnings date gives the earnings move.
- **Is volatility high:** `GetOptionVolatilityHistory`: IV30, IV rank and percentile over the trailing year, near and far at-the-money IV, and 30-day realized volatility. Compare implied with realized.
- **One contract:** `GetOptionContract` by OCC symbol (greeks, quote where entitled); `GetOptionContractHistory` for its bars; `GetOptionTrades` for its tape.
- **A past session:** `GetOptionChainSession` for how a chain traded on a date.
- **A strategy:** `AnalyzeOptionStrategy` with one to four legs (OCC symbol, side, quantity): net debit or credit, payoff, breakevens and position greeks.
- **Market sentiment:** `GetPutCallRatios` (`type` Total, Equity, Index, Vix, Etp) and `GetVixHistory`.

## Read

- The expected move is the at-the-money straddle's price as a share of the stock price: a market price, not a forecast. Give its date and time.
- Max pain and gamma strikes describe positioning; don't present them as targets.
- Open interest is as of the prior session; volume is the prior traded session's. Say which.
- A strategy priced at bid and ask may not be executable at that price; carry the tool's note when a leg fell back to its last trade.
- Never recommend a trade. Explain what a structure does and costs.

## Output

Lead with the answer (the expected move, whether IV is rich or cheap against its history, what a strategy pays off), then the supporting table and its timestamps.

**Card (first call):** `ShowOptionChain` with the ticker and the expiration the question is about. For several expirations, the one the question is about; none for a strategy, one contract or market sentiment (a question about the VIX itself starts with `ShowPriceChart`, symbol `VIX`).
