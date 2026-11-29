# Capital allocation

Read [the Equibles MCP contract](mcp-contract.md). Show where the cash came from and where it went over five to ten years, then judge whether it worked.

## Fetch

1. Sources and uses, one call per line with `GetFinancialFact` and `fiscalPeriod: FY`: `operating-cash-flow`, `capital-expenditures`, `acquisitions`, `share-repurchases`, `dividends-paid`, `debt-issued`, `debt-repaid`, `stock-issued`, `cash`.
2. `GetBuybackPrograms`: authorizations, remaining capacity, expiry, and per year the cash spent, shares retired and average price paid.
3. `GetDividendHistory` for per-share payments and growth; `GetOwnerEarnings` for maintenance against growth capex and ROIC by year.
4. Always `GetFinancialFact` for `weighted-average-shares-diluted` (the net change in shares is a required output) and `share-based-compensation` for the dilution offset; `GetAtmPrograms` when the company sells stock through at-the-market programs.
5. Optional, on request: `ListFilings` with `itemNumber: 2.01` for completed acquisitions in heavy M&A years; `GetValuationMultiplesHistory` to see whether buybacks happened at cheap or rich multiples; `GetInsiderTransactions` for whether insiders bought alongside.

See [industry lens](industry-lens.md) for banks, insurers and REITs, where free cash flow is the wrong frame.

## Analyze

- Annual table: operating cash flow, capex, free cash flow, acquisitions, buybacks, dividends, net debt change, stock issued. A line the company doesn't report separately reads "not separately disclosed".
- Buyback execution: the average price paid against the year's average close (`GetStockPrices` monthly) and against the valuation then. Gross buybacks against the net change in shares shows how much only offset stock pay.
- Dividend coverage by free cash flow, payout ratio and growth.
- Capex intensity and the ROIC trend: rising capital with falling ROIC is value destroyed.
- Acquisitions: goodwill growth and any impairment (`goodwill`), and what the acquired revenue did afterwards when segments show it.

## Output

The annual table, the net change in diluted shares over the period, a short scorecard per lever (reinvestment, M&A, buybacks, dividends, balance sheet), and a synthesis of management's priorities and whether they created value, with sources.

**Card:** none.
