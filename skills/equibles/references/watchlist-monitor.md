# Watchlist monitor

Read [the Equibles MCP contract](mcp-contract.md). Scan the whole list cheaply, then deepen only the names that crossed a line. A 25-name list must not become hundreds of calls.

## Scope

- Take the list from the user, or from their Equibles portfolio (`GetMyPortfolio` lists holdings and watched instruments; see [portfolio and trackers](portfolio-and-trackers.md)). Resolve unknown names once.
- Agree the window ("since last Friday", "this month"). Without a stored baseline, this is a latest-state snapshot, not "new since last run"; say so.
- Up to 25 names in the light pass; ask before deepening more than six.

## Light pass (2 or 3 calls for the whole list)

1. `ScreenStocks` with `tickers: [list]` and `columns: change1w, change30d, changeytd, offhigh52, rsi, relativevolume, shortinterest, daystocover, insiderbuy, activeholderchange, ivrank, pe`: price moves, positioning and valuation in one row per name.
2. `GetLatestClosingPrices` (up to 25 per call) for the settled close and one-session change, if the screen's price date is older than wanted.

Event checks (filings, news, reports) cost a call per name, so they run only on flagged names below, or on the whole list when the user asks for that one lens.

## Flag, then deepen

Flag a name when it crosses an explicit line: a move beyond about two standard deviations of its usual (or a threshold the user gave), a new 52-week high or low, an earnings report inside the window, a cluster of insider buys, short interest jumping, an unusual volume spike. For flagged names only, at most six per round:
- `GetInvestorRelationsNews` with `since` for announcements; `ListFilings` with the ticker and dates for new filings (8-K items, 10-Q).
- `GetEarningsBrief` if it reported; `GetUpcomingInvestorEvents` for who reports next.
- `GetInsiderTransactions`, `GetShortInterest` or `GetTopInstitutionalBuyersSellers` for the flag that fired.

## Output

Lead with actionable changes ranked by severity, each with the trigger, before and after values or the event date, why it matters, and the source link. Then unchanged names in one compact table. State the window, lenses run, names that failed or were gated, and that the comparison has no stored baseline unless the user gave one.

If the user wants a page to reopen every morning and the client can build one, produce a self-contained dashboard from the same data, sorted by attention level.

**Card:** none by default. If the user asks to see the list, `ShowScreenerResults` with the light-pass arguments as its `filters`, in place of `ScreenStocks`. The card holds the whole list; the text says which names are flagged.
