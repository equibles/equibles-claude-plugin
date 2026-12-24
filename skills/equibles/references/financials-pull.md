# Financials pull

Read [the Equibles MCP contract](mcp-contract.md). Honor the requested statement, lines, periods and currency; don't fetch ratios or all three statements by default.

## Fetch

- **One whole statement for one period:** `ShowFinancialStatement` with `statement` (`income`, `balance` or `cashflow`), `year` and `period` (`FY`, `Q1` to `Q4`, or `H1` and `H2` where the company reported half-years). Omit both for the latest period with data. `GetFinancialStatement` takes the same arguments for a second statement or period.
- **One line over time:** `ShowFinancialMetric` with one ticker in `tickers`, the `concept` alias and `fiscalPeriod: FY` for annual history, or a quarter or half-year for that period's series. One call returns the series (newest 40 periods unless `maxResults` says otherwise). Common aliases: `revenue`, `gross-profit`, `operating-income`, `net-income`, `eps-diluted`, `operating-cash-flow`, `capital-expenditures`, `share-based-compensation`, `weighted-average-shares-diluted`, `cash`, `long-term-debt`, `stockholders-equity`. An unknown alias is answered with every supported one.
- **One line across companies:** `ShowFinancialMetric` (`CompareFinancialFact` beside another card) with up to 25 `tickers`, the `concept` and `fiscalYear` (required here). Use `basis: calendar` when the user means a calendar year and fiscal year ends differ.
- **Several lines over several years:** call `GetFinancialFact` once per line in parallel, after the Show tool for the main one. Never pull one statement per year to build a series.
- **What was known at the time:** `asOriginallyReported: true` returns the first filed value instead of the latest restatement.
- **Segment or product lines:** these are not in the statements; use [segments and KPIs](segments-and-kpis.md).

## Read

- Discrete fourth quarters are often not filed. `fiscalPeriod: Q4` returns a derived quarter (the year less its first three quarters) marked derived; say so when you use it.
- Some companies' filings state half-years and no quarters (HSBC, Sanofi, AIA). Their latest statement can be `H1` or `H2`: name it so, never call it a quarter, and compare it with the same half a year earlier. A second half marked derived is the year less its first half.
- A quarter marked preliminary comes from a newer earnings release not yet in the filed statements. Label it.
- Watch for the warning that a series ends early: it usually means the company changed how it tags that line. Look for the replacement alias before saying the line stopped.
- Balance lines are as-of dates; flow lines are periods. Don't sum balances.
- Non-US listings report in their own currency and may follow IFRS line names; state the currency and standard.

## Output

State the company, statement or line, period type, fiscal-year convention, currency and unit. Sort periods oldest to newest in tables, flag restated, derived and preliminary values, and keep missing values blank rather than zero. For an export, return exactly the requested columns and every requested row.

**Card (first call):** `ShowFinancialStatement` for one statement, `ShowFinancialMetric` for one line over time or across companies. For several lines or statements, the one the question is mainly about.
