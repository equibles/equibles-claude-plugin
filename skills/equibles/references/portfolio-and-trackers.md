# Portfolio and trackers

Read [the Equibles MCP contract](mcp-contract.md), especially its account-actions rules. These tools read and change the user's own Equibles account.

## Read

- `GetMyPortfolio` with no argument lists portfolios (one portfolio returns in full); give its `portfolio` name for stock and option lots, cost basis, realized and unrealized profit, and watched instruments. It includes portfolios colleagues shared with the user's organization.
- Analysis on holdings: take the tickers from the portfolio and run the matching workflow on them, for example one `ScreenStocks` call with `tickers` for valuation and momentum across the book, or [watchlist monitor](watchlist-monitor.md) for what changed.
- Trackers (recurring, verified website data collections the user set up): `ListWebDataFeeds` lists them with schedule and last run; `GetWebDataFeed` with the tracker name returns its latest verified result, or the one at or before `capturedAtOrBefore`. Both are read-only and never contact the source site. To create or edit a tracker, point the user to the Equibles Portal (Dashboard, Trackers).

## Write, only when asked

| The user says | Tool | Needs |
| --- | --- | --- |
| Make a new portfolio | `CreateMyPortfolio` | a name; ask before creating |
| I bought or sold | `AddPortfolioLot` | portfolio, instrument (`ticker`, `optionContract` or `crypto`), signed quantity, price, trade date |
| Fix a typo in a lot | `UpdatePortfolioLot` | portfolio, `lotId`, the corrected fields |
| I sold or closed part of it | `ClosePortfolioLot` | portfolio, `lotId`, close price and date, optional quantity |
| That lot was a mistake | `RemovePortfolioLot` | confirm first; it destroys the lot's history |
| Delete the portfolio | `DeleteMyPortfolio` | confirm first, naming it and its lot count |
| Watch or unwatch a stock or option | `WatchInstrument`, `UnwatchInstrument` | portfolio and instrument; confirm before removing |

- Never infer an instrument, quantity, price or date, and never take a price from a market quote. Ask.
- A sale is `ClosePortfolioLot`, never `RemovePortfolioLot`: removing a sold lot destroys its realized profit.
- Lot ids come from `GetMyPortfolio`; read before writing.
- Report what the tool confirmed (portfolio, lot, values), not what you planned.

## Output

For reads, the requested table (positions with weight, cost, value and profit, with the pricing date). For writes, one line naming exactly what changed, from the tool's confirmation.

**Card:** none.
