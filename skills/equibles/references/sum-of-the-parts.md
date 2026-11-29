# Sum of the parts

Read [the Equibles MCP contract](mcp-contract.md). A sum of the parts rests on assumptions; use Equibles for the segment record and the capital structure, and label every multiple as an assumption.

## Fetch

1. `GetRevenueBreakdown` (`maxYears` 5 to 8): segment revenue and, where the company tags it, segment operating income. No segment disclosure, no sum of the parts: route to [valuation](valuation.md).
2. `GetValuationMultiples` for the group's market cap, EV and its inputs.
3. `GetFinancialStatement` (`balance`) for cash, debt, minority interests, preferred and investments, and `GetDebtProfile` if debt detail matters.
4. Comparables per segment: for each segment, a few listed pure plays (from the user, from `ScreenStocks` with the segment's `industry`, or from `GetSupplyChain` with `side: competitors`). One `ScreenStocks` call with all comparables as `tickers` and `columns: evrevenue, evebit, evebitda, operatingmargin, revenuegrowth` gives their multiples.
5. `GetCompanyKpis` when a segment is better valued on a unit metric (subscribers, capacity, backlog).

## Value

- Per segment: the base (revenue or segment operating income, latest fiscal year), the chosen multiple with its comparables' median and range, and the resulting value. EV/EBIT where segment profit is disclosed; EV/Revenue where only revenue is.
- Reconcile: segments plus unallocated corporate costs (capitalized at a stated multiple) should approach the group's reported totals. Show the gap.
- Bridge from enterprise value to equity: less net debt, minorities and preferred; plus investments carried apart. Divide by diluted shares.
- Sensitivity on the segment that swings the answer.
- Compare with the market cap: the implied conglomerate discount or premium.
- Never invent segment EBITDA, capex or D&A the company doesn't report.

## Output

A segment table (base, multiple, value), the equity bridge, per-share value range, the sensitivity table, and the market-implied discount or premium, with each comparable set named. Assumptions labeled as assumptions.

**Card:** none.
