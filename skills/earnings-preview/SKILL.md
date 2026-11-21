---
name: earnings-preview
description: Builds a pre-earnings preview for a company that is about to report, using Equibles data. Covers the report date, consensus set against management's own guidance, the company's record against its past guidance, the themes and analyst questions from recent calls, the KPIs to watch with their trend, and the options-implied move. Use this whenever someone asks what to expect from an upcoming earnings report, "X reports next week, what should I watch", "earnings preview", "what's the bar for Q3", or wants to prepare for a call, even if they don't use the word preview.
---

# Earnings preview

A good preview answers three questions before the report: when is it, what is the bar, and what will move the stock. The bar is not only Wall Street's consensus. It is consensus measured against what management itself guided, how reliably management has hit its own guidance, and whatever investors kept asking about on recent calls. This skill gathers those pieces so the preview is specific to the company, not generic.

Expect about ten tool calls. Run each step's calls in parallel.

## Steps

1. **Date and quarter.** `GetUpcomingInvestorEvents` with `eventType: EarningsCall` gives the date, time and webcast. If nothing is scheduled, say so and name the quarter expected next from the last report. Resolve a company name with `SearchListings` first.
2. **The consensus bar.** `GetAnalystEstimates`: revenue, EPS and any segment or operating metrics for the quarter being reported and the current fiscal year, with the mean, range and analyst count. Note the accounting basis shown in parentheses after each EPS figure, `(GAAP)` or `(Non-GAAP)` (most consensus EPS is non-GAAP; a figure without one has no stated basis), and the snapshot's capture date.
3. **Management's own bar and its track record.** `GetGuidance`:
   - Find the guidance for the quarter and fiscal year about to be reported: range, GAAP or adjusted basis, and the release it came from.
   - For past quarters the tool shows the reported actual and a verdict against the guidance. Count them: a company that beat the top of its range in six of eight quarters guides conservatively, and the market knows it.
   - If the coverage notes say the company states no guidance, say that plainly; many companies (most retailers on a quarterly basis, for example) don't guide.
   - Put guidance next to consensus on the same basis. Consensus above the top of the range means the street expects a beat and raise; consensus below the midpoint means low expectations.
4. **What investors care about.** For the last reported quarter: `GetEarningsBrief` (summary, bullish and bearish points, quotes, guidance issued), `GetEarningsCallQuestions` (what analysts asked, and who asked it), and `GetEarningsCallThemeHistory` (which themes are new, recurring or dropped across the last several calls, with tone). Topics analysts kept returning to, and themes whose tone is sliding, make the watch list.
5. **KPIs and trend.** `GetCompanyKpis` with no `metric` lists every company-stated KPI with its latest reading. Pick the two or three that drive the stock (comparable sales, subscribers, net revenue retention, backlog) and call `GetCompanyKpis` again with each `metric` label for its history, so the preview shows a trend and not a single point. For revenue and EPS, `GetFinancialFact` (`revenue`, `eps-diluted`) returns the last quarters in one call each.
6. **Market positioning.** `GetOptionTermStructure` shows the nearest expirations side by side with each one's at-the-money straddle as an implied move; use the first expiration after the report date. Option data needs a paid Equibles plan; if the tool answers with an upgrade note, say the implied move is unavailable and move on. Add `GetShortInterest` only if short interest is a live part of the story.

## Output

```
## <Company> (<TICKER>) <FQ> earnings preview
Reports <date, time> (<source>). <one line on why this quarter matters>

| Metric | Consensus | Guidance | Same quarter last year |
|---|---|---|---|
| Revenue | ... | ... | ... |
| EPS (GAAP or adjusted) | ... | ... | ... |
| <key KPI> | ... | ... | ... |

**Guidance track record:** beat, met or missed its own range in N of the last M quarters.
**What to watch** (3 to 5, each tied to a theme, analyst question or KPI trend from recent calls)
**Implied move:** ±X% by the <expiration> straddle, as of <time>.
**Risks to the bar:** bearish points from the last brief that still apply.
Sources: tools, documents and dates.
```

## Accuracy rules

- Label every EPS figure GAAP or adjusted, and match the basis of consensus and guidance before comparing them. If the bases differ, say so instead of comparing.
- Quarterly figures follow the company's fiscal calendar. Discrete Q4 figures often don't exist in filings; derive Q4 only if you show the subtraction (full year minus the first nine months).
- Quote wording from the brief's pull-quotes or the transcript. A paraphrase is not a quote.
- Frame expectations, not outcomes: no beat or miss prediction and no buy or sell call.
