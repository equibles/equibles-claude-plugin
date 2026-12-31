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
- Some tools cover US listings only (13F ownership, daily short volume, most options) and answer a non-US symbol saying so. Insider, short-interest, major-holder and fund tools read a `MIC:TICKER` under its own country's rules; [international companies](international-companies.md) lists them.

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
- Company guidance can carry a date label. Keep the label next to the figure:
  - "results released on <day>": quote the date with those words, never as the day of the call. The figures count as current guidance like any dated ones.
  - "Date unconfirmed": give the figures, periods and source, and say they have no date. Never call them the current or latest guidance, even when nothing else is on file, and never compare them with dated guidance.
  - "(possibly superseded)": a call without a date gave another figure for the same metric, period, basis and unit. Show both under their labels (`GetGuidance` lists the other one), call neither the current guidance, and judge no result by either.
- Keep GAAP and adjusted (non-GAAP) figures apart and label each. Consensus EPS states its basis in parentheses when the source states one.
- A dash or a withheld multiple means an input could not be proven. Report it as unavailable; never compute your own replacement.
- Units and currency: US listings in USD; other listings in their trading or reporting currency, as each tool states. Normalize before comparing across currencies and say how.
- A tool answer that is empty, partial or gated is not evidence of absence. Say what was searched and where coverage ends.

## Cite every figure

- Most answers end with a line `Data: Equibles - <url>`. Carry that link into your answer as the source for the figures it backs.
- Document answers (filings, transcripts) carry a document id, a date, line numbers and a link. Quote verbatim, cite document, date and lines, and use the link the tool gave.
- Never build source links yourself, and never link to another site for a document Equibles returned. If Equibles holds no copy, say so.
- Separate four things in every answer: reported facts, your calculations from them, assumptions, and your judgment.

## The server's card rules

Start with a Show tool when the question is mainly about one stock, fund, economic series, screen or filing. It returns the matching data tool's rows and draws an interactive card in the chat for the user in one call, so calling the Get tool first wastes a call. Which one fits: ShowStockSnapshot a stock's overview, quote and valuation (key figures); ShowPriceChart how a price has done over a period, and indicators; ShowFinancialStatement a statement; ShowFinancialMetric one metric over time or across companies; ShowTopHolders who holds it or its biggest shareholders; ShowInstitutionalBuyersSellers who bought or sold it; ShowInsiderTransactions its insiders' trades; ShowAnalystEstimates what analysts expect; ShowInstitutionPortfolio what a 13F institutional manager owns; ShowEtf an ETF's profile, holdings and allocation (use ShowEtf rather than ShowStockSnapshot for ETFs); ShowScreenerResults a screen's matches; ShowOptionChain options, implied volatility or expected move; ShowEconomicChart an economic series; ShowValuationHistory a valuation against its own past; ShowEarningsCalendar who reports earnings in a week or date window; ShowEarningsCall, ShowFiling and ShowSlideDeck open a call, filing or deck for the user and return its details, not its text. A long series comes back as its newest rows with key figures, and says so. Use the Get tools for further subjects, for many tickers, or for figures that only feed a calculation. Show one card per answer, for its main subject, even when the answer covers other things too; comment on the card, don't redraw it.

## Applying the card rules

- **The workflow's Card line** names the Show tool for its question, or says none. An argument the Show tool doesn't take, and later pages, need the data tool.
- **Rows:** a series over 60 rows comes back as its newest 60; `maxResults`, where offered, returns that many instead. The text of a call, filing or deck comes from the document tools.
- **Once a card is drawn,** every other step uses its data tool, whatever a bracketed line at the end of an answer offers, because a second Show call draws a second card. With no card drawn yet, follow a bracketed line that names the Show tool for the answer's main subject. Never repeat the card's rows as a table, even where a workflow's output shows one.
- Say the user sees a card only when the Show answer states it without an "if". Otherwise the rows came as text: answer with them in text and tables, and if the user asked for a chart, say it couldn't be drawn here.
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
