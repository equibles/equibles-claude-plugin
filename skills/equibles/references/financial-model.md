# Financial model

Read [the Equibles MCP contract](mcp-contract.md) and the company's section of [industry lens](industry-lens.md) when it is a bank, insurer, REIT, utility or other special business: their statements need a different row structure.

A model is history plus explicit assumptions. Equibles supplies the history and the consensus; every forward number is either consensus (labeled) or an assumption the user accepted.

## Fetch

1. `GetStockProfile` for the fiscal year end, industry and currency.
2. Core history in parallel, one call per line with `GetFinancialFact` and `fiscalPeriod: FY` (add a quarterly pass only if the user wants quarters):
   - Income: `revenue`, `cost-of-revenue`, `gross-profit`, `research-and-development`, `selling-general-and-administrative`, `operating-income`, `interest-expense`, `pretax-income`, `income-tax`, `net-income`, `eps-diluted`, `weighted-average-shares-diluted`.
   - Balance: `cash`, `short-term-investments`, `accounts-receivable`, `inventory`, `total-assets`, `accounts-payable`, `short-term-debt`, `long-term-debt`, `total-liabilities`, `stockholders-equity`.
   - Cash flow: `operating-cash-flow`, `capital-expenditures`, `depreciation-and-amortization`, `share-based-compensation`, `acquisitions`, `share-repurchases`, `dividends-paid`, `debt-issued`, `debt-repaid`.
   For a bank, insurer or REIT, swap in the lines its lens names (for example `net-interest-income`, `premiums-earned`, `rental-income`).
3. Drivers, only when the model needs them: `GetRevenueBreakdown` for segment revenue, `GetCompanyKpis` for unit drivers (stores, subscribers, deliveries), `GetGuidance` for management's ranges, `GetAnalystEstimates` for consensus by year.
4. One `GetFinancialStatement` for the latest balance sheet when the series leave a line ambiguous.

That is 25 to 40 calls. Say so first, and offer a smaller model (income statement and cash flow only, five years) if the user is on the Free plan.

## Build

- Keep the statement order and join rows on fiscal period. Mark restated, derived and preliminary values.
- Check the history: assets equal liabilities plus equity where all three are filed; operating plus investing plus financing cash flow plus FX roughly equals the change in cash; EPS times diluted shares roughly equals net income. Show any gap instead of forcing a plug.
- Forecast block: one column per future year, driven by explicit inputs (revenue growth, gross margin, operating expense ratio, tax rate, capex and D&A as a share of revenue, buybacks, share count). Seed each input from history or consensus and label which.
- Show consensus revenue and EPS beside the model's output for the same years, so the user sees where their assumptions sit.
- Deliver as a table in chat, or as a spreadsheet when the user asks for a file (if the client can create one), with inputs in one block and formulas referencing them.

## Output

Lead with what the model shows (the growth and margins the assumptions imply, and how they compare with history and consensus). Then the history table, the checks, the assumptions block and the forecast. Cite the Equibles link for each fetched line.

**Card:** none. A model is the user's own working; don't draw cards for its inputs.
