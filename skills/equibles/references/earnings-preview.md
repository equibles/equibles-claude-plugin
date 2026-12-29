# Earnings preview

Read [the Equibles MCP contract](mcp-contract.md). A good preview answers three questions before the report: when is it, what is the bar, and what will move the stock. The bar is consensus measured against management's own guidance, how reliably management hits that guidance, and what investors kept asking about. Expect about ten calls; run each step in parallel.

## Steps

1. **Date and quarter.** `GetUpcomingInvestorEvents` with `eventType: EarningsCall`: date, time, webcast, or a projected date marked as such. If nothing is scheduled, name the quarter expected next from the last report.
2. **The consensus bar.** `GetAnalystEstimates`: revenue, EPS and any segment or operating metrics for the quarter and the fiscal year, with mean, range, analyst count, the EPS basis in parentheses, the kind of consensus the answer names, and the snapshot date. For how the bar moved into the print, read the snapshot history (see [analyst estimates](analyst-estimates.md)).
3. **Management's bar and its record.** `GetGuidance`: the range for the quarter and year about to be reported, its basis and source release, and the verdict against past guidance. Use the [guidance track record](guidance-track-record.md) rules for the historical tally. A company that states no guidance says so in the coverage notes; say it plainly.
   Put guidance next to consensus on the same basis: consensus above the top of the range means the street expects a beat and raise; below the midpoint means low expectations. A range under "Date unconfirmed" or marked "(possibly superseded)" is not the bar: show it under its label, without this comparison.
4. **What investors care about.** For the last reported quarter: `GetEarningsBrief` (summary, bullish and bearish points, quotes, guidance issued), `GetEarningsCallQuestions` (what analysts asked, and who), `GetEarningsCallThemeHistory` (new, recurring and dropped themes with tone).
5. **KPIs and trend.** `GetCompanyKpis` with no `metric` lists every company-stated KPI; expand the two or three that drive the stock with `metric`. `GetFinancialFact` (`revenue`, `eps-diluted`, quarterly) for the last quarters. Report each key KPI as a trend over at least four quarters, not one reading.
6. **Market positioning.** `GetOptionTermStructure`: the at-the-money straddle of the first expiration after the report date is the market-implied move. Option data needs a paid plan; on a plan note, say the implied move is unavailable. Add `GetShortInterest` only if shorts are part of the story.

## Output

```
## <Company> (<TICKER>) <FQ> earnings preview
Reports <date, time> (<confirmed or projected>). <one line on why this quarter matters>

| Metric | Consensus (<date>) | Guidance | Same quarter last year |
|---|---|---|---|
| Revenue | ... | ... | ... |
| EPS (<basis>) | ... | ... | ... |
| <key KPI> | ... | ... | ... |

**Guidance track record:** by metric and basis, with the number of comparable periods.
**What to watch:** 3 to 5 items, each tied to a theme, analyst question or KPI trend.
**Implied move:** ±X% by the <expiration> straddle, as of <time>.
**Risks to the bar:** bearish points from the last brief that still apply.
Sources: Equibles links and dates.
```

- Label every EPS figure GAAP or adjusted and match bases before comparing; if they differ, say so instead of comparing.
- Quarterly figures follow the fiscal calendar; derive Q4 only by showing the subtraction.
- Quotes are verbatim from the brief or transcript.
- Frame expectations, not outcomes: no beat or miss prediction.

**Card:** none by default. If the user asks to see the options positioning, `ShowOptionChain` for the post-report expiration in place of the term structure.
