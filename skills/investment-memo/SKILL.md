---
name: investment-memo
description: Produces a full, sourced research report on one company from Equibles data. Covers the business, the multi-year financial record, how management's story and guidance have changed over time, competitive position and value chain, balance sheet and capital allocation, risks in the company's own words, who owns it and what they are doing, expectations and valuation, then a bull case, a bear case and what would change the view. Use this whenever someone asks for "deep research on X", "a full report", "an investment memo or thesis", "the bull and bear case", "due diligence on X", "everything I should know before buying X", or asks an open question like "is X a good long-term investment".
---

# Investment memo

A memo is not a data dump with headings. It is an argument: here is what the business is, here is what the evidence says about its quality and direction, here is what the price assumes, and here are the few questions the outcome turns on. The research below exists to answer those questions, so decide what they are early and let them steer how deep each section goes.

This is a long run: 35 to 50 tool calls. Say so at the start in one line, and note that the Equibles free plan allows 100 requests a day. If the user wants something lighter, offer the stock snapshot or the fundamentals deep dive instead. Within each stage, run the calls in parallel.

## Stage 1: Orient, then set the questions (5 calls)

`GetStockProfile`, `GetRevenueBreakdown`, `GetEarningsBrief` with `limit: 4`, `GetValuationMultiples`, and `ScreenStocks` with `tickers: [TICKER]` and `columns: revenuegrowth, revenuecagr5, operatingmargin, fcfmargin, roic, netdebtebitda, sbcrevenue, shareschange, peavg5, change1y, offhigh52, shortinterest`.

From these, write down the three to five questions that decide the investment case for this company. They are specific: "can data-center growth continue once the largest customers build their own chips", not "is growth sustainable". The rest of the work answers them.

## Stage 2: The record (8 to 10 calls)

- `GetFinancialFact` with `fiscalPeriod: FY`, one call each for `revenue`, `gross-profit`, `operating-income`, `net-income`, `eps-diluted`, `operating-cash-flow`, `capital-expenditures`, `weighted-average-shares-diluted`.
- `GetOwnerEarnings` for owner earnings and ROIC by year.
- `GetCompanyKpis` for the operating metrics management reports; expand the two that matter with `metric`.

Look for the shape, not only the level: is growth speeding up or slowing, are margins expanding with scale, does profit turn into cash, is the share count shrinking or growing.

## Stage 3: The story and the people (5 to 6 calls)

- `GetEarningsCallThemeHistory`: which themes management has added, kept and dropped over two to three years, with tone. What a company stops talking about is often as telling as what it starts.
- `GetGuidance`: how often management hit, beat or missed its own guidance. This is the best available measure of whether to believe the current outlook.
- `GetEarningsCallQuestions` for the latest call: what the people paid to follow the company are worried about.
- `GetExecutiveChanges` (turnover in the CEO, CFO and board seats) and `GetExecutiveCompensation` (what leadership is paid for, which shows what they will optimise).

## Stage 4: Competitive position (3 to 5 calls)

- Peers in one call: `ScreenStocks` with the subject plus four to six competitors as `tickers` and columns for growth, margins, ROIC and valuation.
- `GetSupplyChain` for competitors, key customers and suppliers, and `GetCustomerConcentration` for disclosed dependence. `GetSupplyChain` needs an Equibles Pro plan; without it, take competitors from the industry screen.

## Stage 5: Balance sheet and capital allocation (4 to 5 calls)

`GetDebtProfile` (build the maturity ladder with rates; if its instruments are incomplete, read the scheduled-maturities table in the latest annual report with `SearchDocument` and `ReadDocumentLines`), `GetBuybackPrograms`, `GetDividendHistory`, and `GetAtmPrograms` if the company issues stock to fund itself. `GetNonGaapBridge` shows what is excluded from adjusted earnings and whether the exclusions recur.

## Stage 6: Risks in the company's words (3 to 4 calls)

`ListFilings` with `documentType: TenK` for the latest annual report, then `SearchDocument` in it for each key question's risk, and `ReadDocumentLines` around the hits. Quote the passages with line numbers. Add `GetGoingConcernStatus` for small or loss-making companies.

## Stage 7: Ownership and sentiment (4 calls)

`GetOwnershipSignals`, `GetTopInstitutionalBuyersSellers`, `GetInsiderTransactions` (open-market `Buy` and `Sell`), and `GetShortInterest`.

## Stage 8: Expectations and price (2 to 3 calls)

`GetAnalystEstimates` for what the market expects over the next two fiscal years, and `GetValuationMultiplesHistory` for where today's multiple sits in the company's own range. Then state plainly what the price assumes: the growth and margins needed to justify the current multiple, set against the record from Stage 2.

## Write the memo

```
# <Company> (<TICKER>): research memo, <date>

**In brief:** 3 bullets: what the business is, what the evidence says, what the price assumes.

## The questions that decide this
The 3 to 5 questions from Stage 1, each answered in a short paragraph with evidence.

## Business and record
Mix, multi-year table (revenue, margins, FCF, ROIC, share count), KPIs.

## Management and narrative
How the story changed, guidance track record, incentives, recent turnover.

## Competitive position
Peer table, value-chain dependencies, where it leads and trails.

## Balance sheet and capital allocation
Debt ladder, buybacks at what prices, dividends, dilution, adjustments.

## Risks
The material ones, quoted from filings with citations, plus those the numbers reveal.

## Ownership and sentiment
Who is adding and leaving, insiders, short interest, crowding.

## Expectations and valuation
Consensus, multiples vs peers and history, what the price implies.

## Bull case / Bear case
Each as 3 to 4 evidence-backed points. Give the bear case the same care as the bull.

## What would change the view
4 to 6 observable signals, each with the Equibles tool that tracks it and the level to watch.

## Gaps
What could not be established from the data.
```

## Before sending

Re-read the memo against the tool results. Check the ten numbers the argument rests on, the period label on each, and that every quote is verbatim with its source. Remove any claim about the company that came from memory and not from a tool result, or mark it clearly as background that was not verified.

## Accuracy rules

- Every figure carries its fiscal period and basis (GAAP or adjusted); every quote carries document, date and lines.
- Distinguish what the company reports, what analysts expect, and what you infer. Label inferences as yours.
- 13F data is a lagged snapshot of long US positions; holders' cost is an estimate. Say so where used.
- If a stage's data is missing or a tool is not on the user's plan, say so in Gaps and continue. Don't fill the section from memory.
- The memo informs a decision; it does not make one. No buy, sell or price target.
