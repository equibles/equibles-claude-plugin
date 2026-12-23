# Guidance track record

Read [the Equibles MCP contract](mcp-contract.md). How often management hits its own guidance is the best available measure of whether to believe the current outlook. Equibles extracts guidance from written earnings releases and call transcripts and scores closed periods against what was reported.

## Fetch

1. `GetGuidance` with `maxReleases` 8 (about two years) to 16 or more for a longer record; `fiscalYear` narrows to one year's guidance as it evolved. Each row has the range, unit, GAAP basis, fiscal period and source; closed periods carry the reported actual and a verdict. A closed period without them has none on purpose, for example because the guide covers another period than the result or a stock split separates them.
2. `GetEarningsBrief` for the latest call's guidance table and how it changed from the previous update.
3. When the user asks how the market saw it: `GetAnalystEstimates` for consensus against the current guidance (same basis), and its snapshot history for whether analysts moved toward the range.

## Analyze

- For each closed period: guided range, actual, verdict (above the top, within, below the bottom), and whether the range was later raised or cut before the period ended. List a closed period without a verdict as guided and never score it by hand.
- Count it, over the periods with a verdict only: "beat the top of its revenue range in 7 of the last 8 quarters." Separate revenue from EPS and GAAP from adjusted.
- Patterns worth naming: a company that guides conservatively and always beats (the market expects the beat), one that cuts mid-year repeatedly, a widening range, guidance withdrawn or no longer given.
- The current outlook: today's range against consensus. Consensus above the top means the street expects a beat and raise; below the midpoint means low expectations.
- If the coverage notes say the company states no guidance, say so plainly; many companies don't guide.

## Output

Lead with the verdict in one line, then a table by period (metric, basis, guided range, actual, verdict, revisions), the current outlook against consensus, and the source of each range.

**Card:** none.
