---
name: fundamentals-deep-dive
description: Deep fundamental analysis of one company using Equibles data. Covers multi-year revenue and earnings growth, margins, cash conversion, segment and geographic mix, company-stated KPIs, owner earnings and ROIC, debt and maturities, customer concentration, non-GAAP adjustments, and valuation history against peers. Use this whenever someone asks for a fundamental analysis, "is this a quality business", "walk me through X's financials", "how healthy is the balance sheet", "is the growth real", a long-term investment case, or a comparison of business quality across a few companies.
---

# Fundamentals deep dive

The question behind a deep dive is usually "is this a good business at a sensible price, and what could break it?" Answer it in that order: how the business makes money, whether it is growing profitably, whether profits turn into cash, whether the balance sheet can take a hit, and what the market already pays for all that. Equibles' facts come from the company's own filings, so cite the period and filing for each number.

## Steps

1. **The business.** Call `GetStockProfile` for the description, sector, industry and fiscal year end, and `GetRevenueBreakdown` for revenue by segment, geography and product, plus segment operating income where the company reports it.
2. **Growth and margins.** Call `GetFinancialStatement` with `statement: income` and `period: FY` for the last three to five fiscal years (one call per `year`). Work out revenue growth, gross, operating and net margin, and whether margins are widening or narrowing. Use `GetFinancialFact` (for example `revenue`, `net-income`, `eps-diluted`) for a longer series.
3. **Cash conversion and returns.** Call `GetFinancialStatement` with `statement: cashflow` for operating cash flow, capital spending and share-based pay, and `GetOwnerEarnings` for owner earnings, the maintenance versus growth capex estimate, and ROIC by year. Earnings that don't turn into cash are the most common red flag.
4. **Company KPIs and adjustments.** Call `GetCompanyKpis` for the operating metrics management reports, and `GetNonGaapBridge` to see what management adds back to reach adjusted figures. Recurring "one-time" charges and large share-based pay add-backs deserve a sentence.
5. **Balance sheet and risks.** Call `GetFinancialStatement` with `statement: balance`, then `GetDebtProfile` for debt instruments, rates and maturities, and `GetCustomerConcentration` for any customer above 10% of revenue. If the company is a smaller or loss-making issuer, call `GetGoingConcernStatus`.
6. **Price paid.** Call `GetValuationMultiplesHistory` for the company's multiples over time, and `GetValuationMultiples` for today's level against peers. For a direct peer comparison of one metric, use `CompareFinancialFact` with the user's peers, or with companies that `ScreenStocks` returns for the same industry.

## Output

```
## <Company> (<TICKER>) fundamentals, as of <latest filing>
**Business:** what it sells, to whom, and the revenue mix.
**Growth:** revenue and EPS growth by year (table), speeding up or slowing.
**Profitability:** margin trend, and the gap between GAAP and adjusted.
**Cash:** operating cash flow vs net income, capex, owner earnings, ROIC.
**Balance sheet:** net debt, maturities in the next 24 months, rates.
**Risks:** concentration, going-concern, dilution, and any red flags found above.
**Valuation:** today vs 5-year range vs peers.
**Bottom line:** 2 to 3 sentences on quality and what the price assumes. No buy or sell call.
Sources: filings and periods used.
```

## Accuracy rules

- Label each figure with its fiscal period and say whether it is GAAP or adjusted.
- Restated figures replace the originals by default; mention it when a restatement changes the story.
- Compare peers on the same fiscal period and the same basis, and note different fiscal year ends.
- Say "not reported" when a company doesn't disclose an item. Don't substitute an estimate.
