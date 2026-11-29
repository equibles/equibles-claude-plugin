# Quality scores

Read [the Equibles MCP contract](mcp-contract.md). Compute only the scores asked for, show every input, and say where a model doesn't fit the company.

## Fetch minimally

1. `GetStockProfile` for the industry: Altman and Beneish were built for industrial companies; banks and insurers are out of scope for both (say so and offer [credit and solvency](credit-and-solvency.md) instead).
2. Map each requested score to its inputs and fetch them in one parallel pass, `GetFinancialFact` with `fiscalPeriod: FY` and at least two years (Beneish and Piotroski compare years):
   - Piotroski F-Score: `net-income`, `total-assets`, `operating-cash-flow`, `long-term-debt`, `current-assets`, `current-liabilities`, `weighted-average-shares-diluted`, `gross-profit`, `revenue`.
   - Altman Z: `current-assets`, `current-liabilities`, `total-assets`, `retained-earnings`, `operating-income`, `total-liabilities`, `revenue`, plus market cap from `GetValuationMultiples`.
   - Beneish M: `accounts-receivable`, `revenue`, `gross-profit`, `current-assets`, `property-plant-and-equipment`, `total-assets`, `depreciation-and-amortization`, `selling-general-and-administrative`, `net-income`, `operating-cash-flow`, `current-liabilities`, `long-term-debt`.
   - Sloan accruals: `net-income`, `operating-cash-flow`, `investing-cash-flow`, `total-assets`.
   - Graham number: `eps-diluted` and book value per share (`stockholders-equity` over `shares-outstanding`).
   - Earnings yield and return on capital (Magic Formula ingredients): `ScreenStocks` with `columns: earningsyield, roic, evebit`.
3. `GetGoingConcernStatus` alongside a distress score: a stated going-concern doubt overrides any comfortable Z-score.

## Model rules

- Show the formula, the fiscal years, each input with its value, any substitution (for example operating income for EBIT), and missing terms. Never treat a missing input as zero; mark the score incomplete.
- Use the right variant (Altman's original for public manufacturers, Z'' for non-manufacturers) and say which.
- Flag restated years and derived quarters that feed an input.
- Present each score with its zone in plain words ("Z of 1.6: in the distress zone"), as a screening signal, never as a finding of fraud or insolvency.

## Output

A score table (score, value, zone, years, completeness), then the two or three inputs that drive the result, and sources for each input.

**Card:** none.
