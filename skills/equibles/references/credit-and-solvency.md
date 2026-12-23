# Credit and solvency

Read [the Equibles MCP contract](mcp-contract.md) and, for banks and insurers, [industry lens](industry-lens.md): net debt to EBITDA means nothing for them.

Equibles carries what most data sources don't: each note, loan and facility with its maturity, rate and covenants, from the company's own filings. Use it.

## Fetch

1. `GetDebtProfile`: reported debt balances, total debt history and every identified instrument with its id. Page with `maxResults` and `offset` for large issuers. Quote a **Last reported borrowing** with its own date. Keep it separate from current balances and exclude it from their total. A missing borrowing amount does not establish repayment.
2. `GetDebtInstrument` with the `instrumentId` for the largest or nearest-maturing instruments: balances over time, verified covenant bullets with exact quotes, and the governing documents.
3. Leverage and coverage inputs: `ScreenStocks` with `tickers: [TICKER]` and `columns: netdebtebitda, debtequity, interestcoverage, currentratio, quickratio, totaldebt, cash, fcf, ebitda`; `GetFinancialFact` with `fiscalPeriod: FY` for `interest-expense`, `operating-income`, `depreciation-and-amortization`, `operating-cash-flow` and `capital-expenditures` for the trend.
4. `GetGoingConcernStatus` for small, loss-making or stressed issuers: whether the latest examined filing states substantial doubt about continuing as a going concern, with the verbatim disclosure and when doubt appeared or cleared.
5. Funding signals: `GetAtmPrograms`, `GetFormDOfferings` and recent `ListFilings` with `documentType: SThree` show reliance on new money.

## Fallback for maturities

If the profile says instruments are incomplete or maturities show as dashes, read the annual report's scheduled-maturities table: `ListFilings` with `documentType: TenK` for the latest, `SearchDocument` in it for "scheduled maturities of debt" (or "principal payments", "maturities of long-term debt"), then `ReadDocumentLines` around the hit. Cite the lines.

## Analyze

- Maturity ladder: what comes due in each of the next three to five years, the rate, and fixed or floating. Set the next 24 months against cash plus free cash flow plus undrawn revolver capacity.
- Leverage (net debt to EBITDA, debt to equity), coverage (EBIT and EBITDA over interest), liquidity (current, quick, cash). Direction matters more than level: paying debt down or EBITDA recovering?
- Covenants: name each financial covenant with its threshold and the company's current reading where computable; say "headroom not computable" when an input is missing.
- Negative free cash flow: runway in months from cash and recent burn, labeled an estimate.
- No agency ratings in Equibles; don't state one.

## Output

A verdict line ("comfortably covered", "refinancing wall in 2027", "going-concern doubt stated in the latest 10-Q"), then the ladder table, the multi-year leverage and coverage table, covenants, and sources with line citations for anything read from filings.

**Card:** none.
