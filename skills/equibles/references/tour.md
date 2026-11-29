# Tour

Read [the Equibles MCP contract](mcp-contract.md). Show what Equibles does in about six calls, on companies the user cares about, leaving most of a Free plan's 100 daily requests for their own questions.

## Default flow

1. Ask for one or two tickers the user follows if they haven't named any; otherwise use two contrasting well-known companies (for example one US mega-cap and one European listing).
2. In parallel:
   - `ScreenStocks` with both `tickers` and `columns: marketcap, revenuegrowth, operatingmargin, roic, pe, evebitda, change1y, shortinterest, insiderbuy, convictionshare`: fundamentals, valuation and positioning in one call.
   - `GetEarningsBrief` for one of them: the latest call's summary and verbatim quotes.
   - `GetUpcomingInvestorEvents` with `eventType: EarningsCall` for the next report.
   - `SearchDocuments` for one specific question in that company's latest annual report (for example its largest stated risk), then one `ReadDocumentLines` to quote it with lines.
3. Close with three follow-up questions the user could ask next, each naming the workflow it would run (an earnings preview, who owns the stock, a screen in plain words).

## Output

Short sections, each with one finding and its source link, so the user sees the range: numbers, words from calls and filings, and positioning. No more calls unless the user asks.

**Card (when asked, or unasked only after a bracketed Show line):** if the client can draw cards, end with one: the screen's comparison via `ShowScreenerResults` (the screener answer names it).
