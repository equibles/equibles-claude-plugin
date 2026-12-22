# Industry report

Read [the Equibles MCP contract](mcp-contract.md) and the [industry lens](industry-lens.md) section for the industry. Keep the universe small enough to finish, rank cheaply, then deepen the few that matter.

## Define the universe

- From a seed company: `ScreenStocks` with `tickers: [SEED]` for its exact industry, then `ScreenStocks` with that `industry` sorted by market cap; add `GetSupplyChain` (`side: competitors`) for rivals the label misses (Pro plan).
- From an industry name: `ScreenStocks` with `industry` (an unknown name returns the accepted list) or `sector`, and `market` if the user wants beyond the US.
- Default to 8 to 12 companies balanced across leaders and challengers; ask before going past 15. State the definition and what it leaves out.

## Fetch in stages

1. **Rank in one or two calls.** `ScreenStocks` over the universe with `columns` for size, growth, margins, returns, leverage and valuation (for example `marketcap, revenue, revenuegrowth, revenuecagr5, grossmargin, operatingmargin, roic, netdebtebitda, evebitda, ps, change1y, offhigh52`).
2. **The economics over time.** `CompareFinancialFact` for `revenue` and `operating-income` across the set for three to five fiscal years (one call per year and concept, `basis: calendar` when year ends differ).
3. **Deepen the top 3 to 5 only:** `GetRevenueBreakdown` for business mix, `GetEarningsBrief` for each management's read of demand and pricing, `GetCompanyKpis` for the industry's unit metrics.
4. **What the industry is talking about:** one market-wide `SearchDocuments` with the industry's key terms and `documentTypes: [EarningsCallTranscript]`, `maxResultsPerCompany: 1` (see [thematic research](thematic-research.md)).
5. **Optional lenses on request:** ownership flows (`GetHolderTypeFlows` with `groupBy: sector`), shorts, index weights.

## Analyze

- Structure: concentration (the top three's revenue share of the selected set, labeled as the share of the selected public companies, never total market share), growth dispersion, margin and return dispersion, leverage.
- Who is winning: share of the set's revenue over time, margin direction, reinvestment.
- Valuation: who trades at a premium and whether growth and returns justify it.
- Currencies and fiscal calendars: normalize before comparing absolutes and say how.

## Output

A one-paragraph story of the industry, the landscape table, two or three dynamics that decide winners with evidence and quotes, leaders and laggards, and the universe definition with omissions.

**Card:** none by default. If the user asks to see the landscape table, `ShowScreenerResults` with the arguments of the ranking call as its `filters`, in place of that call, once the universe is settled, so the card holds the companies the answer ranks.
