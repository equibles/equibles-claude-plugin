---
name: earnings-preview
description: Builds a pre-earnings preview for a company that is about to report, using Equibles data. Covers the report date, consensus against management's own guidance, the themes, tone and analyst questions from the last earnings call, the KPIs to watch, the recent trend, and the options-implied move. Use this whenever someone asks what to expect from an upcoming earnings report, "X reports next week, what should I watch", "earnings preview", "what's the bar for Q3", or wants to prepare for a call, even if they don't use the word preview.
---

# Earnings preview

A good preview answers three questions before the report: when is it, what is the bar, and what will move the stock. The bar is not only Wall Street's consensus; it is consensus measured against what management itself guided, plus whatever investors kept asking about on the last call. This skill gathers those pieces from Equibles so the preview is specific to the company, not generic.

## Steps

1. **Date and quarter.** Call `GetUpcomingInvestorEvents` with `eventType: EarningsCall`. Record the date, time and webcast if given. If nothing is scheduled, say so and use the expected quarter from the last report. If the user gave a name rather than a ticker, resolve it with `SearchListings`.
2. **The consensus bar.** Call `GetAnalystEstimates` and pick out the quarter being reported plus the current fiscal year: revenue, EPS, and any segment or operating metrics the consensus includes. Keep the source the tool states.
3. **Management's own bar.** Call `GetGuidance`. Find the most recent guidance for that quarter and fiscal year, with range, basis (GAAP or adjusted) and the release it came from. Put guidance next to consensus: consensus above the top of guidance means the street expects a beat-and-raise, and below the midpoint means low expectations.
4. **What investors care about.** For the last reported quarter, call `GetEarningsBrief` (summary, bullish and bearish points, pull-quotes), `GetEarningsCallToneAndThemes` (tone, hedging and the main themes), and `GetEarningsCallQuestions` (what analysts asked). The themes analysts kept returning to are the watch list for this report.
5. **KPIs and trend.** Call `GetCompanyKpis` for the company's own operating metrics with year-over-year change, and `GetFinancialFact` for `revenue` and `eps-diluted` with no `fiscalPeriod` filter (it returns quarterly and full-year rows; keep the quarterly ones) for the last 4 to 8 quarters. Note the direction and whether growth is speeding up or slowing.
6. **Market positioning.** Call `GetOptionExpirations`, then `GetOptionChainSummary` for the first expiration after the report date. Its at-the-money straddle gives the market-implied move. Add `GetShortInterest` if short interest is high or rising.

## Output

```
## <Company> (<TICKER>) <FQ> earnings preview
Reports <date, time> (<source>). <one line on why this quarter matters>

| Metric | Consensus | Guidance | Last year |
|---|---|---|---|
| Revenue | ... | ... | ... |
| EPS (state GAAP or adjusted) | ... | ... | ... |
| <key KPI> | ... | ... | ... |

**What to watch** (3 to 5, each tied to last call's themes or analyst questions)
**Implied move:** ±X% by the <expiration> straddle, as of <time>.
**Risks to the bar:** bear points from the last brief that still apply.
Sources: tools, documents and dates.
```

## Accuracy rules

- Always label EPS as GAAP or adjusted, and match the basis of consensus and guidance before comparing them. If they differ, say so rather than comparing across bases.
- Quarterly figures follow the company's fiscal calendar. Discrete Q4 figures often don't exist in filings; derive Q4 only if you show the subtraction (full year minus the first nine months).
- Quote the last call's wording from the brief's pull-quotes or the transcript; don't paraphrase it as a quote.
- No beat or miss predictions and no buy or sell calls. Frame expectations, not outcomes.
