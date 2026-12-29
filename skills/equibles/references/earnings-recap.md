# Earnings recap

Read [the Equibles MCP contract](mcp-contract.md). The useful recap separates what changed from what was expected: results against the consensus as it stood before the release, new guidance against old, and management's and analysts' own words. The hard part is timing: in the first days after a report the quarter is in the release and on the call, not yet in the filed statements. Expect about ten calls.

## Steps

1. **The call and the story,** in parallel:
   - `GetEarningsCallEvent` (omit the period for the latest): call date and which materials exist yet.
   - `GetEarningsBrief` with `limit: 2`: summary, bullish and bearish points, verbatim quotes with speakers, the shift against the prior brief, and the guidance issued with its change from the previous update.
2. **Reported numbers from the best source available.**
   - `GetFinancialStatement` with `statement: income` and the quarter's `period`. A quarter marked preliminary comes from the release; use it and label it.
   - If the quarter isn't there, read the release: `ListFilings` with `documentType: EightK` and `itemNumber: 2.02`, then `SearchDocument` in it for the income statement and the GAAP to non-GAAP reconciliation, and `ReadDocumentLines` around the hits. `GetCompanyKpis` and `GetNonGaapBridge` also carry release figures.
   - EPS is required. If the statement or KPIs lack it, `SearchDocument` in the release for "diluted" and "non-GAAP" and read the lines. Collect both GAAP and adjusted EPS when the company reports both.
3. **The pre-release bar.** `GetAnalystEstimates` with `asOf` set to the start of the release day in UTC (for example `2026-11-18T00:00:00Z`) returns the snapshot captured before the report. Compare like with like: non-GAAP consensus against adjusted EPS, GAAP against GAAP. If the EPS line shows no basis, say so and give the difference against both of the company's figures without calling a beat or a miss. Report each difference in dollars and percent, with the snapshot's capture date.
4. **Guidance change.** The brief's guidance table first; for anything it lacks, `GetGuidance` sets the newest release's ranges against the one before: raised, lowered, maintained, initiated or withdrawn. State no change for figures under "Date unconfirmed": list them apart.
5. **Tone and pushback.** `GetEarningsCallToneAndThemes` with `limit: 2`; `GetEarningsCallQuestions` for every analyst question with firm. Group questions by topic and note which drew the most follow-ups or the shortest answers. Read a full exchange by its turn range with `GetEarningsCallTranscript`.
6. **The reaction.** `GetStockPrices` around the release: the last close before it to the first close after it (an after-close release reacts the next session). Name both dates. For how this compares with past prints, see [earnings reaction](earnings-reaction.md).

## Output

```
## <Company> (<TICKER>) <FQ FYxx> recap
Reported <date>. <one-line verdict from the facts below>

| Metric | Reported | Consensus before release (<capture date>) | Difference |
|---|---|---|---|
| Revenue | ... | ... | ... |
| EPS (<basis>) | ... | ... | ... |

**Guidance:** <metric> raised, lowered or maintained, from <old> to <new>.
**Tone:** net tone and hedging vs the prior call; themes new or dropped.
**In their words:** 2 to 3 short quotes, each with speaker name and role.
**What analysts pressed on:** 3 to 4 topics, each with the firms asking.
**Stock reaction:** ±X% from the <date> close to the <date> close.
Sources: release, transcript, Equibles links and dates.
```

- Never compare adjusted with GAAP. One basis missing on one side: say so and skip that verdict.
- Attribute quotes to the speaker and role the tool names; never guess or correct a name.
- If a piece isn't available yet (transcript pending, brief not approved, quarter not yet filed), say what is missing.

**Card:** none by default. If the user wants to hear or read the call, `ShowEarningsCall` for that quarter.
