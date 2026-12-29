# Guidance track record

Read [the Equibles MCP contract](mcp-contract.md). How often management hits its own guidance is the best available measure of whether to believe the current outlook. Equibles extracts guidance from written earnings releases and call transcripts and scores closed periods against what was reported.

## Fetch

1. `GetGuidance` with `maxReleases` 8 (about two years) to 16 or more for a longer record; `fiscalYear` narrows to one year's guidance as it evolved. Each row has the range, unit, GAAP basis, fiscal period and source. Comparable rows carry the reported actual and a verdict.
2. `GetEarningsBrief` for the latest call's guidance table and how it changed from the previous update.
3. When the user asks how the market saw it: `GetAnalystEstimates` for consensus against the current guidance (same basis), and its snapshot history for whether analysts moved toward the range.

## Analyze

- For past guidance, show the range, reported actual, verdict (above, within, below), and any revisions before period end. If the verdict is missing, show the range as guided and leave it unscored.
- Use the Kind, unit and Quote to identify company-wide revenue amounts and company-wide diluted EPS. Count only those verdicts in the company track record, once per fiscal period, metric and basis. Keep revenue and diluted EPS, GAAP and adjusted, and quarters and full years separate.
- For your own tally, verify both the earliest comparable guide and the last guide before period end in the same currency. Check coverage notes and fetch the full fiscal year if results were truncated. If withheld, undated or missing releases could change either guide, exclude the period from both the hits and the denominator.
- Say which guide the tally uses. If quoting the tool's combined tally, label it as comparisons across revenue and diluted EPS. For a metric-specific tally, say "beat the top of its company revenue range in 7 of 8 comparable quarters."
- Report any verdicts for revenue growth, capital expenditure, or guidance for one segment, product or region separately, using the scope and fiscal period on each row. Exclude these rows from both the hits and the periods in the company track record.
- Patterns worth naming: a company that guides conservatively and always beats (the market expects the beat), one that cuts mid-year repeatedly, a widening range, guidance withdrawn or no longer given.
- The current outlook: today's range against consensus. Consensus above the top means the street expects a beat and raise; below the midpoint means low expectations. A range under "Date unconfirmed" or marked "(possibly superseded)" is not the current outlook: show it under its label, without this comparison.
- If the coverage notes say the company states no guidance, say so plainly; many companies don't guide.

## Output

Lead with the verdict in one line, then a table by period (metric, basis, guided range, actual, verdict, revisions), the current outlook against consensus, and the source of each range.

**Card:** none.
