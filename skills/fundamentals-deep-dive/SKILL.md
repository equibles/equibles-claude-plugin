---
name: fundamentals-deep-dive
description: Deep fundamental analysis of ONE company's financials using Equibles data. Covers multi-year revenue and earnings growth, margins, cash conversion, dilution, segment and geographic mix, company-stated KPIs, owner earnings and ROIC, debt with maturities and rates, capital returns, customer concentration, non-GAAP adjustments, and valuation history. Use this whenever someone asks for a fundamental analysis, "is this a quality business", "walk me through X's financials", "how healthy is the balance sheet", "is the growth real", or "can they service the debt". For a side-by-side of several companies use peer-comparison; for a full thesis with narrative, ownership and risks use investment-memo.
---

# Fundamentals deep dive

The question behind a deep dive is usually "is this a good business at a sensible price, and what could break it?" Answer in that order: how the business makes money, whether it grows profitably, whether profits turn into cash, whether the balance sheet can take a hit, and what the market already pays for it. Equibles' facts come from the company's own filings, so cite the fiscal period for each number.

Scope the work to the question. "How healthy is the balance sheet" needs steps 4 and 5, not all six. A full run is about fifteen tool calls; run each step's calls in parallel.

## Steps

1. **The business.** `GetStockProfile` (description, industry, fiscal year end) and `GetRevenueBreakdown` (revenue by segment, geography and product, plus segment operating income where reported).
2. **The multi-year record, one call per line.** `GetFinancialFact` with `fiscalPeriod: FY` returns a whole annual series in a single call, which is far cheaper than pulling a statement per year. Pull `revenue`, `gross-profit`, `operating-income`, `net-income`, `eps-diluted`, `operating-cash-flow`, `capital-expenditures`, `share-based-compensation` and `weighted-average-shares-diluted`. From these work out growth, margins, free cash flow, and the share count trend (rising shares mean owners are being diluted; stock pay as a share of revenue shows how much).
3. **Cash conversion and returns.** `GetOwnerEarnings` gives owner earnings, the maintenance versus growth capex estimate and ROIC by year. Compare operating cash flow with net income over several years: earnings that persistently fail to turn into cash are the most common red flag.
4. **Balance sheet and debt.**
   - `GetFinancialStatement` with `statement: balance` for the latest period: cash, debt, working capital.
   - `GetDebtProfile` lists each note, loan and credit facility. Build a maturity ladder from it: what comes due in each of the next three to five years, at what interest rate, fixed or floating. Set the next 24 months of maturities against cash and free cash flow.
   - If the profile's coverage note says instruments are incomplete, or maturities show as dashes, don't stop there: every annual report carries a table of scheduled debt maturities by year. `ListFilings` with `documentType: TenK` for the latest one, `SearchDocument` in it for "scheduled maturities of debt" (try "principal payments" or "maturities of long-term debt" if that misses), then `ReadDocumentLines` around the hit. Cite the lines.
   - If leverage is high, `GetDebtInstrument` on the largest instruments shows covenants.
   - For smaller or loss-making issuers, `GetGoingConcernStatus`.
5. **Capital allocation and adjustments.** `GetBuybackPrograms` (authorized, spent, average price paid), `GetDividendHistory`, and `GetAtmPrograms` when the company funds itself by selling stock. `GetNonGaapBridge` shows what management adds back to reach adjusted figures; recurring "one-time" charges and large stock-pay add-backs deserve a sentence. `GetCompanyKpis` gives the operating metrics management reports, and `GetCustomerConcentration` any customer above 10% of revenue.
6. **Price paid.** `GetValuationMultiples` (today against the peer median and quartiles) and `GetValuationMultiplesHistory` (today against the company's own past).

## Output

```
## <Company> (<TICKER>) fundamentals, as of <latest filing>
**Business:** what it sells, to whom, and the revenue mix.
**Growth:** revenue and EPS by fiscal year (table), speeding up or slowing.
**Profitability:** margin trend, and the gap between GAAP and adjusted.
**Cash:** operating cash flow vs net income, capex, free cash flow, owner earnings, ROIC.
**Dilution and returns:** share count trend, stock pay, buybacks and dividends.
**Balance sheet:** cash, total debt, the maturity ladder with rates, covenants if tight.
**Risks:** concentration, going concern, refinancing, and any red flags found above.
**Valuation:** today vs its own range vs peers.
**Bottom line:** 2 to 3 sentences on quality and what the price assumes. No buy or sell call.
Sources: filings and periods used.
```

## Accuracy rules

- Label each figure with its fiscal period, and say whether it is GAAP or adjusted.
- Series show restated values by default. Mention it when a restatement changes the story, and watch for the tool's warning that a series ends early, which usually means the company changed how it tags the line.
- When a debt instrument shows no maturity or rate, say "not stated" for it rather than leaving it out of the ladder silently.
- Say "not reported" when a company doesn't disclose an item. Don't substitute an estimate.
