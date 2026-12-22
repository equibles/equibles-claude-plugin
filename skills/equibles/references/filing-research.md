# Filing research

Read [the Equibles MCP contract](mcp-contract.md). People ask filing questions because they want the company's own words. Find the passage, read around it, and quote it with a citation the reader can click and check. Equibles stores filings and transcripts as numbered lines.

## Pick the document type first

It decides whether the answer is findable:
- Structural risks, business description, competition: the annual report (`TenK`; `TwentyF` or `FortyF` for foreign filers).
- What changed this quarter, management's discussion: `TenQ` (`SixK` for foreign filers' interim reports).
- Events (deals, executive changes, financing, results): `EightK`, narrowed by `itemNumber` (`2.02` results, `5.02` officers, `1.01` material agreements).
- Pay, governance, shareholder proposals: `Def14A`.
- Offerings: `SOne`, `SThree`. What management said out loud: `EarningsCallTranscript`.
An unknown value is answered with every accepted type.

## Fetch

1. **Search.** `SearchDocuments` with `ticker`, `documentTypes` and concise terms in the language filings use ("Greater China net sales", not "how is China doing").
   - Keep `maxExcerptChars` at its default or no lower than about 600; short excerpts cut the sentence that matters.
   - `match: phrase` for a defined term, a product name or a remembered quote; the default ranked search for a concept, and a synonym if results are thin.
   - `startDate` and `endDate` to bound years.
2. **A named document** ("the latest 10-K", "the Q2 release"): `ListFilings` with `ticker`, `documentType` (and `itemNumber` for an 8-K) gives its id; then `SearchDocument` inside it. `searchMode: exact` returns precise line numbers for a literal string.
3. **Read before quoting.** For every passage you intend to quote, call `ReadDocumentLines` on roughly 20 lines either side of the hit. Search excerpts cut qualifiers ("except", "not", "in the event that") and hide the section. The read gives the exact lines, the section heading (a risk factor is a possibility, MD&A describes what happened, a note is an accounting fact) and, on a call, the speaker. It returns up to 2,000 lines and names the next start line when it truncates.
4. **Change over time**, when asked:
   - On calls, `GetTranscriptPhraseTrend` counts a phrase across the last 8 to 12 calls in one call, split between prepared remarks and Q&A.
   - In filings, search the same terms in successive annual reports (bounded by dates) and report the first appearance, the latest, and how the wording moved. To compare this year's risk factors with last year's, read both passages.
5. **Outside the US:** `ListFilings` with the `MIC:TICKER` also lists the filing register covered for that listing (SEDAR+ for Canada, CVM for Brazil), narrowed by `query` title words. Register rows carry a page link but no searchable text; `SearchDocuments` takes the `MIC:TICKER` for the reports Equibles holds.

## Output

Check that each quote came from a `ReadDocumentLines` result before writing. Lead with the direct answer in one or two sentences, then the evidence:

```
> "<verbatim quote>"
<Company>, <form> filed <date>, lines <start>-<end>, <section or speaker and role>
<link from the tool answer>
```
End with one line on what was searched: document types, dates and terms.

- Quote verbatim, mark omissions with an ellipsis, never stitch separate passages into one quote.
- Cite the lines you actually read, not the approximate ones from search.
- Absence is a finding only within what you searched: "not found in <documents> searched for <terms>".
- Keep the company's statements apart from your reading, and mark the reading as yours.

**Card:** only when the user asks to open, see or read the filing: `ShowFiling` with the `documentId`, plus `fromLine`, `toLine` and `citedText` for the passage you quoted, or `section` for one part. It opens the filing and returns no text of it, so what a filing says still comes from the tools above.
