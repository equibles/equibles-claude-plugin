# Investment memo

Read [the Equibles MCP contract](mcp-contract.md) and the company's [industry lens](industry-lens.md) section. A memo is an argument, not a data dump: what the business is, what the evidence says about its quality and direction, what the price assumes, and the few questions the outcome turns on. Decide those questions early and let them steer how deep each section goes.

This is a long run: 35 to 50 calls. Say so in one line at the start, note the Free plan's 100 requests a day, and offer the [snapshot](company-snapshot.md) or the [fundamentals deep dive](fundamentals-deep-dive.md) if the user wants something lighter. Build one set of data and reuse it across sections; run each stage's calls in parallel.

## Stage 1: Orient, then set the questions (5 calls)

`GetStockProfile`, `GetRevenueBreakdown`, `GetEarningsBrief` with `limit: 4`, `GetValuationMultiples`, and `ScreenStocks` with `tickers: [TICKER]` and `columns: revenuegrowth, revenuecagr5, operatingmargin, fcfmargin, roic, netdebtebitda, sbcrevenue, shareschange, peavg5, change1y, offhigh52, shortinterest`.

Write down the three to five questions that decide the case. They are specific ("can data-center growth continue once the largest customers build their own chips"), not generic ("is growth sustainable").

## Stage 2: The record (8 to 10 calls)

`GetFinancialFact` with `fiscalPeriod: FY` for `revenue`, `gross-profit`, `operating-income`, `net-income`, `eps-diluted`, `operating-cash-flow`, `capital-expenditures`, `weighted-average-shares-diluted`; `GetOwnerEarnings`; `GetCompanyKpis` (expand the two KPIs that matter with `metric`). Look for the shape: growth speeding up or slowing, margins expanding with scale, profit turning into cash, the share count shrinking or growing.

## Stage 3: The story and the people (5 to 6 calls)

`GetEarningsCallThemeHistory` (what management added, kept and dropped), `GetGuidance` (the record against its own guidance; see [guidance track record](guidance-track-record.md)), `GetEarningsCallQuestions` for the latest call, `GetExecutiveChanges` and `GetExecutiveCompensation`.

## Stage 4: Competitive position (3 to 5 calls)

Peers in one `ScreenStocks` call with the subject plus four to six competitors as `tickers` (see [peer comparison](peer-comparison.md)); `GetSupplyChain` for competitors, customers and suppliers, and `GetCustomerConcentration`. `GetSupplyChain` needs a Pro plan; without it, take competitors from the industry screen.

## Stage 5: Balance sheet and capital allocation (4 to 5 calls)

`GetDebtProfile` (the maturity ladder; fallback in [credit and solvency](credit-and-solvency.md)), `GetBuybackPrograms`, `GetDividendHistory`, `GetAtmPrograms` if the company issues stock, `GetNonGaapBridge`.

## Stage 6: Risks in the company's words (3 to 4 calls)

`ListFilings` with `documentType: TenK` for the latest annual report, `SearchDocument` for each key question's risk, `ReadDocumentLines` around the hits. Quote with line numbers. Add `GetGoingConcernStatus` for small or loss-making companies.

## Stage 7: Ownership and sentiment (4 calls)

`GetOwnershipSignals`, `GetTopInstitutionalBuyersSellers`, `GetInsiderTransactions` (open-market `Buy` and `Sell`), `GetShortInterest`.

## Stage 8: Expectations and price (2 to 3 calls)

`GetAnalystEstimates` for the next two fiscal years and `GetValuationMultiplesHistory`. Then state plainly what the price assumes: the growth and margins needed to justify the multiple, against the record from Stage 2 (see [valuation](valuation.md) for a reverse DCF).

## Write the memo

```
# <Company> (<TICKER>): research memo, <date>
**In brief:** 3 bullets: what the business is, what the evidence says, what the price assumes.
## The questions that decide this   (each answered with evidence)
## Business and record              (mix, multi-year table, KPIs)
## Management and narrative         (story changes, guidance record, incentives, turnover)
## Competitive position             (peer table, value-chain dependencies)
## Balance sheet and capital allocation
## Risks                            (quoted from filings with citations, plus those the numbers show)
## Ownership and sentiment
## Expectations and valuation
## Bull case / Bear case            (3 to 4 evidence-backed points each; same care for both)
## What would change the view       (4 to 6 observable signals, the Equibles tool that tracks each, the level to watch)
## Gaps                             (what could not be established)
```

## Before sending

Re-read the memo against the tool results: the ten numbers the argument rests on, the period and basis on each, every quote verbatim with source. Remove any claim that came from memory, or label it unverified background.

- 13F data is a lagged snapshot of long US positions; holders' cost is an estimate.
- A stage whose data is missing or off-plan goes in Gaps; never fill it from memory.
- The memo informs a decision; it doesn't make one.

**Card:** none; a memo is text.
