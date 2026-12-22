# Fundamentals deep dive

Read [the Equibles MCP contract](mcp-contract.md), plus the company's section of [industry lens](industry-lens.md) if it has one.

The question behind a deep dive is "is this a good business at a sensible price, and what could break it?" Answer in that order: how it makes money, whether it grows profitably, whether profit turns into cash, whether the balance sheet can take a hit, and what the market already pays. Scope the work to the question: "how healthy is the balance sheet" needs steps 4 and 5, not all six. A full run is about fifteen calls; run each step's calls in parallel.

## Steps

1. **The business.** `GetStockProfile` and `GetRevenueBreakdown` (segment, geography and product revenue, segment operating income where reported).
2. **The multi-year record, one call per line.** `GetFinancialFact` with `fiscalPeriod: FY` for `revenue`, `gross-profit`, `operating-income`, `net-income`, `eps-diluted`, `operating-cash-flow`, `capital-expenditures`, `share-based-compensation` and `weighted-average-shares-diluted`. Work out growth, margins, free cash flow, stock pay as a share of revenue, and the share-count trend (rising means owners are diluted).
   Shortcut for a first look: `ScreenStocks` with `tickers: [TICKER]` and `columns: revenuecagr5, epscagr5, grossmargin, operatingmargin, fcfmargin, roic, netdebtebitda, interestcoverage, sbcrevenue, shareschange, buybackyield, dividendyield` in one call.
3. **Cash conversion and returns.** `GetOwnerEarnings` (owner earnings, maintenance against growth capex, ROIC by year). Operating cash flow persistently below net income is the most common red flag.
4. **Balance sheet and debt.** `GetFinancialStatement` with `statement: balance` for the latest period; `GetDebtProfile` for every note, loan and facility to build the maturity ladder (see [credit and solvency](credit-and-solvency.md) for the fallback and covenants); `GetGoingConcernStatus` for small or loss-making issuers.
5. **Capital allocation and adjustments.** `GetBuybackPrograms`, `GetDividendHistory`, `GetAtmPrograms` when the company funds itself by selling stock, `GetNonGaapBridge` for what adjusted figures leave out, `GetCompanyKpis` for the operating metrics, `GetCustomerConcentration` for any customer above 10% of revenue.
6. **Price paid.** `GetValuationMultiples` (today against peers) and `GetValuationMultiplesHistory` (today against its own past).

## Output

```
## <Company> (<TICKER>) fundamentals, as of <latest filing>
**Business:** what it sells, to whom, and the mix.
**Growth:** revenue and EPS by fiscal year (table), speeding up or slowing.
**Profitability:** margin trend, and the gap between GAAP and adjusted.
**Cash:** operating cash flow vs net income, capex, free cash flow, owner earnings, ROIC.
**Dilution and returns:** share count, stock pay, buybacks, dividends.
**Balance sheet:** cash, debt, the maturity ladder with rates, covenants if tight.
**Risks:** concentration, going concern, refinancing, red flags found above.
**Valuation:** today vs its own range vs peers.
**Bottom line:** 2 to 3 sentences on quality and what the price assumes.
Sources: Equibles links and fiscal periods.
```

- Label each figure with its fiscal period and GAAP or adjusted basis.
- Mention a restatement when it changes the story, and the warning that a series ends early (a tagging change).
- A debt instrument with no stated maturity or rate reads "not stated" in the ladder, never silently dropped.
- "Not reported" when the company doesn't disclose an item.

**Card:** none by default; the figures feed the analysis. If the user asks to see the valuation history, `ShowValuationHistory` in place of its data tool in step 6.
