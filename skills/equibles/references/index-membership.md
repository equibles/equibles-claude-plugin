# Index membership

Read [the Equibles MCP contract](mcp-contract.md). Answer what an index holds, what changed, and which companies the index's own rules point to next.

## Fetch by question

- **Constituents:** `GetIndexComposition` for the S&P 500, MidCap 400, SmallCap 600, Nasdaq-100, Russell 1000 and 2000, the Dow, and the S&P/TSX indexes; heaviest first, page with `offset`.
- **Is a stock in an index:** `ScreenStocks` with `tickers: [TICKER]` and `index` set to the index slug returns it only if it is a member; or scan the composition.
- **What changed:** `GetIndexChanges`: joins and exits, each dated to the window between two holdings reports of the tracking fund, not to the announcement.
- **Likely additions and exits:** `GetIndexForecast` applies the index's published entry rules and lists candidates with rule-by-rule evidence. For the S&P indexes these are screens, because a committee decides; the S&P 500 adds estimated 90-day join and exit probabilities. Russell and Nasdaq-100 follow mechanical rules more closely.
- **The money involved:** `GetIndexFundFlows` for the tracking fund's flows and what it bought and sold at the last rebalance.
- **Members by a criterion:** `ShowScreenerResults` when it is the question (`ScreenStocks` beside the constituents or a forecast) with `index` plus any bound or `formula` in its `filters`. Keep a long result and shortlist from its top.

## Read

- A forecast is an estimate from published rules and past behavior, not an announcement. Say the method and its limits each time.
- Dates of changes are inferred from holdings files; the official effective date may differ by days.
- An index ETF's holdings are the practical constituent list; weights move with prices.

## Output

Lead with the answer (members, the change and its window, or the ranked candidates with probability or rule status), then the table and the method note.

**Card:** none for members, changes or a forecast; `ShowScreenerResults` is the first call for members by a criterion.
