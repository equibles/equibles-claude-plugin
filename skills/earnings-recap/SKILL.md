---
name: earnings-recap
description: Recaps a company's just-reported quarter using Equibles data. Covers results against the consensus that stood before the release, the guidance change, management tone versus the prior call, key quotes attributed to named speakers, what analysts pressed on in Q&A, and the stock's reaction. Use this whenever someone asks how a company's earnings went, "did X beat", "summarize the call", "what did management say about Y", "why did the stock move after earnings", or wants a post-earnings note, even if they only name the company and quarter.
---

# Earnings recap

The useful recap separates what changed from what was expected. That means comparing results with the consensus as it stood before the release (not after analysts revised), comparing new guidance with the old, and letting management's and analysts' own words carry the story.

The hard part is timing. In the first days after a report, the quarter exists in the earnings release and on the call but not yet in the filed financial statements. This skill reads the right source for each stage. Expect about ten tool calls.

## Steps

1. **Find the call and the story.** In parallel:
   - `GetEarningsCallEvent` (omit the period for the latest): call date and which pieces exist yet (transcript, audio, slides, release).
   - `GetEarningsBrief` with `limit: 2`: the summary, bullish and bearish points, verbatim quotes with speakers, the shift against the prior quarter's brief, and a table of the guidance issued at the call with its change against management's previous update.
2. **Reported numbers, from the best source available.**
   - Try `GetFinancialStatement` with `statement: income` and the quarter's `period`. If the quarter is there, use it.
   - If it isn't (the 10-Q or 10-K is not filed yet), read the earnings release: `ListFilings` with the ticker, `documentType: EightK` and `itemNumber: 2.02` returns it; `SearchDocument` inside it for the income statement and the GAAP to non-GAAP reconciliation, then `ReadDocumentLines` around the hits. `GetCompanyKpis` and `GetNonGaapBridge` also carry figures taken from the release.
   - Collect both GAAP and adjusted EPS when the company reports both. You need the adjusted one for the next step.
3. **The pre-release bar.** `GetAnalystEstimates` with `asOf` set to the start of the release day in UTC (for example `2026-11-18T00:00:00Z`) returns the consensus snapshot captured before the report. Each EPS figure ends with its accounting basis in parentheses, `(GAAP)` or `(Non-GAAP)`, when the source states one. Compare like with like: non-GAAP consensus against the company's adjusted EPS, GAAP against GAAP. If the EPS line shows no basis, say the basis is not stated and give the difference against both of the company's figures without calling a beat or a miss. Report each difference in dollars and percent, and quote the snapshot's capture date.
4. **Guidance change.** Use the brief's guidance table. For anything it lacks, `GetGuidance` shows each release's ranges so the newest can be set against the one before: raised, lowered, maintained, initiated or withdrawn, with old and new ranges.
5. **Tone and pushback.** `GetEarningsCallToneAndThemes` with `limit: 2` gives tone and hedging scores and themes for this call and the prior one. `GetEarningsCallQuestions` lists every analyst question with the firm. Group the questions by topic and note which topics drew the most follow-ups or the shortest answers. To quote an exchange in full, read its turn range with `GetEarningsCallTranscript`.
6. **The reaction.** `GetStockPrices` for the sessions around the release: the move from the last close before the release to the first close after it. A release after the close means the reaction is the next session. Name both dates.

## Output

```
## <Company> (<TICKER>) <FQ FYxx> recap
Reported <date>. <one-line verdict built from the facts below>

| Metric | Reported | Consensus before release (<capture date>) | Difference |
|---|---|---|---|
| Revenue | ... | ... | ... |
| EPS (<GAAP or adjusted>) | ... | ... | ... |

**Guidance:** <metric> raised, lowered or maintained, from <old> to <new>.
**Tone:** net tone and hedging vs the prior call; themes that are new or dropped.
**In their words:** 2 to 3 short quotes, each with speaker name and role.
**What analysts pressed on:** 3 to 4 topics, each with the firms asking.
**Stock reaction:** ±X% from the <date> close to the <date> close.
Sources: release, transcript, tools and dates.
```

## Accuracy rules

- Never compare an adjusted figure with a GAAP one. If only one basis is available on one side, say so and skip the beat or miss verdict for that line.
- Attribute every quote to the speaker the tool names, with the role it gives. If a speaker is unresolved, write "an analyst" or "an executive"; don't guess a name, and don't correct a name from memory.
- Quotes are verbatim and short. Summaries are not quotes.
- If a piece isn't available yet (transcript pending, brief not yet approved, quarter not yet in the filed facts), say what is missing rather than filling the gap.
