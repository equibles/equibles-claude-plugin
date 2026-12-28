# Adjusted earnings quality

Read [the Equibles MCP contract](mcp-contract.md). Measure the gap between what the company reports under GAAP or IFRS and what it calls adjusted, and whether the adjustments recur.

## Fetch

In parallel:
- `GetNonGaapBridge` with `limit` 6 to 12 filings: each non-GAAP measure (adjusted EBITDA, adjusted EPS, adjusted operating income, FFO and AFFO) with its starting GAAP line, every add-back and the adjusted result, from earnings releases and periodic reports.
- `GetFinancialFact` with `fiscalPeriod: FY` for the GAAP lines being bridged (`net-income`, `eps-diluted`, `operating-income`) plus `share-based-compensation`, `amortization-of-intangibles`, `restructuring` and `operating-cash-flow`.
- `GetCompanyKpis` when the company states its own non-GAAP KPIs in releases.

Only when the user asks how management explains the adjustments: `SearchDocument` in the latest release or 10-K for the reconciliation note, then `ReadDocumentLines` (see [filing research](filing-research.md)).

## Analyze

- When `GetNonGaapBridge` or `GetCompanyKpis` marks a figure "Scale not confirmed", keep its amount and unit as shown and carry the warning next to it. Check the source filing before using it in any calculation. A figure without the note is not proven correct.
- Join adjusted and reported figures on the same fiscal period and basis. Show reported, adjusted, the absolute gap and the gap as a percent of reported.
- Name the largest recurring add-backs. "One-time" restructuring charged in most years is a cost of doing business; say so with the count.
- Stock-based compensation added back is a real cost to owners. Show it as a share of revenue and of adjusted profit, and the share-count trend that results.
- Acquired-intangible amortization is the most defensible add-back; still note it when acquisitions are a habit.
- Check cash: operating cash flow over net income across several years. Adjusted earnings well above cash generation is the red flag.
- Count the history depth: the bridges cover fewer years than the statements; say how many periods were compared.

## Output

A compact bridge table by year, the two or three largest recurring drivers with their counts, the cash-conversion check, and a plain verdict ("adjustments are small and one-off", "adjusted EPS runs 40% above GAAP every year, mostly stock pay"). Cite each figure's source link. This is history; it is not consensus and not a forecast.

**Card:** none.
