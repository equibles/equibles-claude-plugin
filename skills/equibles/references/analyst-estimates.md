# Analyst estimates

Read [the Equibles MCP contract](mcp-contract.md). Report what analysts expect, what kind of consensus it is, and how it moved, with every snapshot dated.

## Fetch

1. `ShowAnalystEstimates` with only the `ticker`: every metric and period the source carries (revenue, EPS, segment and operating metrics), with mean, median, range and analyst count labels, accounting basis, and publication dates. The answer states whether the company published this consensus itself or it was compiled; carry that through.
2. A narrower question takes `metric`, `period` or `dimensions` by the exact labels an answer printed. For more than its 100 rows, page `GetAnalystEstimates` with `limit` and `offset`.
3. **How it moved:** the answer lists snapshot history in pages of 10 (`GetAnalystEstimates` with `snapshotOffset` for older pages). Read an older snapshot through `GetAnalystEstimates` with `snapshotId`, or the one in force at a moment with `asOf` (ISO-8601 UTC, for example the start of a release day).
4. Context, when asked: `GetGuidance` for management's range on the same metric and basis; `GetValuationMultiples` for the forward P/E the consensus implies.

## Read

- Each EPS figure ends with its basis in parentheses, `(GAAP)` or `(Non-GAAP)`, when the source states one. Most consensus EPS is adjusted; a figure with no basis has no stated basis. Never compare it with GAAP EPS as if equal.
- Periods follow the source's labels and the company's fiscal calendar; quote the label as printed.
- Revisions: compare the same metric and period across snapshots, with both capture dates. A changed analyst count can move the mean without anyone changing their view; say so when the count changed.
- Coverage varies by issuer. No snapshot is "no consensus available from Equibles", not "no analysts cover it".
- Consensus is not Equibles' forecast and not yours. Never derive a target price or rating from it.

## Output

A table of the requested metrics by period (mean, low to high, count, basis, snapshot date), then revisions over the requested window with dates, and the guidance comparison if fetched.

**Card (first call):** `ShowAnalystEstimates` with the ticker and the filters above. For several tickers side by side, `GetAnalystEstimates` with `view: summary` and no card.
