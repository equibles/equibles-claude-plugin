# Equibles MCP contract

Read this before the first Equibles call of a conversation. Every workflow assumes it.

## Scope

- Use only the Equibles tools connected in this session. Their names start with `Get`, `List`, `Search`, `Show`, `Read`, `Compare`, `Screen` or `Analyze`, sometimes behind a client prefix such as `mcp__...equibles__`.
- If no Equibles tool is connected, say the Equibles connector is not available and stop. Never answer with remembered figures.
- A tool that is not listed in this session does not exist for this user. Never guess a tool name or a parameter; the tool's own schema is authoritative.
- Never fill a gap with a remembered value, a web figure or an estimate of your own. Write "not available from Equibles" and say why (no coverage, not on the plan, not yet filed).

## Identify the security once

- A US listing is a bare ticker (`AAPL`, `BRK-B`). Any other listing is `MIC:TICKER` (`XPAR:AIR`, `XTSE:RY`, `BVMF:WEGE3`, `XTKS:9983`).
- For a company name, an ISIN, a non-US company or an ambiguous symbol, call `SearchListings` once and take the symbol it returns. Never build a `MIC:` code yourself; `ListExchanges` lists the codes.
- Reuse a symbol already established in the conversation. A retired ticker answers for the company that retired it, marked delisted.
- Some tools cover US listings only (13F ownership, Form 4 insiders, FINRA short data, most options). They answer a non-US symbol saying so; [international companies](international-companies.md) lists the local equivalents.

## Spend calls like they cost money

They do: the Free plan allows 100 Equibles requests a day, and every tool call counts.

- Run independent calls in parallel. Resolve dependencies first (identity, then the data).
- Prefer the batch form of a tool:
  - `ScreenStocks` with `tickers` (up to 200) and `columns` (up to 12 metric keys) returns one row per company: a whole comp table or flag check in one call.
  - `GetLatestClosingPrices` and `GetLiveQuote` take up to 25 tickers; `CompareFinancialFact` takes up to 25.
  - `GetFinancialFact` with `fiscalPeriod: FY` returns a whole annual series. Never pull one statement per year to build a series.
  - `GetOptionTermStructure` replaces expirations plus one chain summary per expiration.
- Fetch only the lenses the user asked for. Do not add prices, news, ownership or options to a narrow question.
- Never repeat a call because another section needs the same data. Reuse what you fetched.
- A workflow above about 15 calls says so in one line at the start and offers a lighter path.
- When an answer carries a note that the daily limit is close, tell the user. When a tool says the limit was reached, call `ShowUsageLimit` once and stop calling data tools.

## Plans

Some datasets need a paid Equibles plan (for example supply-chain relationships, option data, live quotes, longer formulas in the screener). A tool on a plan the user lacks answers with a plan note. Say the item is unavailable on their plan, continue with what the plan covers, and never work around the gate with a different tool.

## Read answers correctly

- Every dataset carries its own date: closes, multiples, consensus snapshots, short interest, 13F quarters. State the date of each figure you use.
- Fiscal periods follow the company's own calendar (`FY2026` may end in January 2026). Say so when it differs from the calendar year. Compare peers on the period-end dates the tools print, or with `basis: calendar` where offered.
- Financial series show the latest restated value. `asOriginallyReported: true` gives the first filed value when the question is what was known at the time.
- A figure marked preliminary comes from an earnings release not yet in the filed statements. Label it preliminary.
- Keep GAAP and adjusted (non-GAAP) figures apart and label each. Consensus EPS states its basis in parentheses when the source states one.
- A dash or a withheld multiple means an input could not be proven. Report it as unavailable; never compute your own replacement.
- Units and currency: US listings in USD; other listings in their trading or reporting currency, as each tool states. Normalize before comparing across currencies and say how.
- A tool answer that is empty, partial or gated is not evidence of absence. Say what was searched and where coverage ends.

## Cite every figure

- Most answers end with a line `Data: Equibles - <url>`. Carry that link into your answer as the source for the figures it backs.
- Document answers (filings, transcripts) carry a document id, a date, line numbers and a link. Quote verbatim, cite document, date and lines, and use the link the tool gave.
- Never build source links yourself, and never link to another site for a document Equibles returned. If Equibles holds no copy, say so.
- Separate four things in every answer: reported facts, your calculations from them, assumptions, and your judgment.

## Draw a card only when it is the answer

Some data answers end with a bracketed line naming a `Show...` tool. It appears only in clients that can draw interactive cards.

- **Asked:** when the user asks to see, show, chart, plot, draw or open something, or to read or hear a call, call the matching Show tool even without a bracketed line. The server answers in text where the client can't draw. A question about the data (how a stock did, what options imply) is not a request for a card.
- **Unasked:** draw a card the user didn't ask for only when a data answer ended with a bracketed line naming that Show tool, and one chart or table is itself the answer (how a stock has done, who holds it, what a fund owns, a screen's matches, an option chain, a valuation against its own history, a call to read or hear). Use the arguments the line gives.
- No bracketed line and no request: no card, even where a workflow names one. Answer in text and tables, and don't mention cards or what the client can't draw.
- Say the user sees a card only when the Show answer states it without an "if"; otherwise give the figures in text and say the chart couldn't be drawn here.
- At most one card per answer. Never call a Show tool to collect data for your own analysis, and never instead of the text answer: write the answer, then draw the card.
- `ShowUsageLimit` is also a plain answer about the daily allowance; the budget rule above decides when to call it.

## Errors and feedback

- An unknown parameter value (a metric key, a concept alias, a document type) is answered with every accepted value. Correct the call once from that list.
- A failed or implausible call: answer the user first with what you have, then call `ReportProblem` with the tool, the arguments and what went wrong. A missing capability: `SuggestToolImprovement`. Neither fixes the current answer.
- Retry a timeout once. Never hammer a tool or silently drop a company from a list.

## Account actions

- Portfolio, watchlist and lot tools change the user's own Equibles account. Call a write only when the user asks for that exact change, with the instrument, quantity, price and date they gave. Never infer one from a quote.
- Confirm before any delete, naming what will be removed. Report the confirmed result, never a planned one.
- Keep account actions out of research workflows unless the user asks.

## Never

- No buy, sell or hold call, no price target of your own, no "basket" presented as a recommendation. Describe what the evidence shows and what the price assumes.
- No claim about a company that came from memory rather than a tool result. Background you did not verify is labeled as such or left out.
