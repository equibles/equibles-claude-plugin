---
name: earnings-recap
description: Recaps a company's just-reported quarter using Equibles data. Covers results against the consensus that stood before the release, the guidance change, management tone versus the prior call, key quotes attributed to named speakers, what analysts pressed on in Q&A, and the stock's reaction. Use this whenever someone asks how a company's earnings went, "did X beat", "summarize the call", "what did management say about Y", "why did the stock move after earnings", or wants a post-earnings note, even if they only name the company and quarter.
---

# Earnings recap

The useful recap is the one that separates what changed from what was expected. That means comparing results with the consensus as it stood before the release (not after analysts revised), comparing new guidance with the old, and letting management's and analysts' own words carry the story. Equibles has each of those pieces; this skill puts them in order.

## Steps

1. **Find the call.** Call `GetEarningsCallEvent` for the quarter (omit `fiscalYear` and `fiscalQuarter` for the latest). It gives the call date and whether the transcript, audio, slides and release are available yet. If the transcript is still pending, say so and recap from the release and guidance.
2. **Results against the pre-release bar.** Call `GetFinancialStatement` with `statement: income` and the quarter's `period` for reported revenue, operating income and EPS. Call `GetAnalystEstimates` with `asOf` set to the start of the release day in UTC (for example `2026-11-18T00:00:00Z`), so the comparison uses the consensus snapshot captured before the report. Quote the snapshot's capture date. Report each beat or miss in both dollars and percent.
3. **Guidance change.** Call `GetGuidance` and compare the newest release with the one before it for the same periods: raised, lowered, maintained, initiated or withdrawn, with the old and new ranges.
4. **The story.** Call `GetEarningsBrief` for the quarter (summary, bullish and bearish points, verbatim pull-quotes, and the shift against the prior brief) and `GetEarningsCallToneAndThemes` (tone and hedging scores, themes, and how they moved against the prior call).
5. **The pushback.** Call `GetEarningsCallQuestions`. Group the questions by topic, and note which topics got evasive or short answers. To quote an exchange in full, read its turn range with `GetEarningsCallTranscript`.
6. **The reaction.** Call `GetStockPrices` for the few sessions around the release and report the move from the last close before the release to the first close after it. If the call came after the close, the reaction is the next session.

## Output

```
## <Company> (<TICKER>) <FQ FYxx> recap
Reported <date>. <one-line verdict built from the facts below>

| Metric | Reported | Consensus before release | Difference |
|---|---|---|---|
| Revenue | ... | ... | ... |
| EPS (GAAP or adjusted) | ... | ... | ... |

**Guidance:** <metric> raised, lowered or maintained, from <old range> to <new range>.
**Tone:** <net tone and hedging vs prior call, top themes>.
**In their words:** 2 to 3 short quotes, each with speaker name and role.
**What analysts pressed on:** 3 to 4 topics, each with the firm asking.
**Stock reaction:** ±X% from <date> close to <date> close.
Sources: release, transcript, tools and dates.
```

## Accuracy rules

- Match bases: compare adjusted EPS with adjusted consensus and GAAP with GAAP.
- Attribute every quote to the speaker the transcript names. If the speaker shows as unresolved, say "an analyst" or "an executive" rather than guessing a name.
- Keep quotes verbatim and short. Summaries are not quotes.
- If a piece isn't available yet (transcript pending, brief not yet approved, the quarter's filing not yet in the financial facts), say what is missing rather than filling the gap.
