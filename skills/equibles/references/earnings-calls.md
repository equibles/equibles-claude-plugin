# Earnings calls

Read [the Equibles MCP contract](mcp-contract.md). Separate what management said from what you make of it. Equibles holds speaker-labeled transcripts, verified summaries, analyst questions and scored tone for earnings calls, plus transcripts of conferences and investor days.

## Pick the call

- `GetEarningsCallEvent` (omit the period for the latest, or give `fiscalYear` and `fiscalQuarter` on the company's calendar): the call date and the status of each material (transcript, audio, slides, release), with document ids and guidance rows from the release and the call.
- `ListInvestorEvents` with `eventType` (`EarningsCall`, `Conference`, `CapitalMarketsDay`, `AGM` and others) for every event and its event id. The latest event with a transcript is not always the newest event.

## Fetch by question

- **The gist of a call:** `GetEarningsBrief` (`limit` 1 to 8): a verified summary, bullish and bearish points, verbatim pull-quotes with speakers, the shift against the previous brief, and the guidance issued at the call.
- **What analysts asked:** `GetEarningsCallQuestions` (by `ticker` and period, or `eventId` for any event): each analyst turn with firm, full question, who answered and the turn range.
- **An exact exchange or quote:** `GetEarningsCallTranscript`, one tool for every event: the `ticker` and period for an earnings call, or the `eventId` for any event (conference, investor day, shareholder meeting); `limit` up to 200 turns and `offset` to page; read only the turn range you need.
- **Tone:** `GetEarningsCallToneAndThemes` (`limit` 2 for this call against the last): net tone, hedging and per-theme tone. `GetEarningsCallThemeHistory` (`calls` up to 12): which themes are new, recurring or dropped.
- **Did they mention X, and since when:** `GetTranscriptPhraseTrend` with the `phrase`: mentions per call, rate per 10,000 words, prepared remarks against Q&A, with short quotes.
- **A call happening now:** on plans that include live text, `GetEarningsCallTranscript` (by ticker or `eventId`) returns the lines so far; give `after` and `run` from the previous answer to get only new lines.
- **Slides:** `GetInvestorEventSlideMetadata` with the event id gives the deck's public PDF or slide images.

## Read

- Attribute every quote to the speaker and role the tool names. An unresolved speaker is "an analyst" or "an executive"; never guess or correct a name from memory.
- Quotes are short and verbatim. A summary is not a quote.
- Management's words are not guidance unless the tool's guidance rows say so, and analyst questions are not consensus.
- Topics analysts return to, and themes whose tone is sliding, are the watch list. Rising mentions in Q&A mean investors are pushing; rising mentions in prepared remarks mean management wants to talk about it.
- If a transcript is pending or a brief is not yet approved, say what is missing.

## Output

Lead with the answer (what management said about the topic, or the call in three bullets), then the evidence: quotes with speaker, role, call date and turn or line, the analysts and firms that pressed on it, and tone against the prior call when relevant.

**Card:** `ShowEarningsCall` when the user wants to read, hear or open the call, with the ticker and fiscal period or the `eventId`; `ShowSlideDeck` with the same arguments for the deck. Both return details, not text, so a summary or a quote still comes from the tools above and needs no card.
