---
name: filing-research
description: Answers questions about what ONE company said or disclosed, from its SEC filings and earnings-call transcripts on Equibles, with verbatim quotes and a checkable citation (document, date, line numbers, link) for each claim. Use this whenever someone asks what a company said or disclosed about a topic ("what does the 10-K say about China", "did management mention tariffs", "find the risk factor about", "when did they first talk about AI", "what changed in the risk factors"), or wants quotes or citations from a filing or call, even if they don't name a filing type. To find which companies across the market are exposed to or talking about a topic, use thematic-research.
---

# Filing research

People ask filing questions because they want the company's own words, not a summary of a summary. The job is to find the passage, read enough around it to be sure of its meaning, and quote it with a citation the reader can click and check. Equibles stores filings and transcripts as numbered lines, and search results come with a link that points at the cited lines.

## Steps

1. **Pick the right document type before searching.** It decides whether the answer is findable:
   - Structural risks, business description, competition: the latest annual report (`TenK`, or `TwentyF` for foreign filers).
   - What changed this quarter, management's discussion: `TenQ`.
   - Events (deals, executive changes, financing): `EightK`.
   - Pay, governance, shareholder proposals: `Def14A`.
   - What management said out loud, and what analysts asked: `EarningsCallTranscript`.
2. **Search.** `SearchDocuments` with the `ticker`, the `documentTypes`, and concise terms in the language filings use ("Greater China net sales", not "how is China doing").
   - Leave `maxExcerptChars` at its default or set it no lower than about 600. Short excerpts get cut before the sentence that matters.
   - Use `match: phrase` when exact wording matters: a defined term, a product name, a quote the user remembers. Otherwise keep the default and try a synonym if results are thin.
   - For a named document ("the latest 10-K", "the Q2 call"), `ListFilings` with the ticker and `documentType` gives its ID; then `SearchDocument` inside it. `searchMode: exact` returns precise line numbers for a literal string, which tells you where to read in step 3; it does not replace that read.
3. **Read the context with `ReadDocumentLines` before you quote anything.** A search excerpt, from either search tool and in any search mode, is a fragment: it cuts off qualifiers like "except", "not" or "in the event that", and it does not show which section the sentence sits in. For every passage you intend to quote, call `ReadDocumentLines` on roughly 20 lines either side of the hit. An answer built only on search excerpts is unfinished, however good the excerpts look. This gives you the exact line numbers for the citation, the section heading (a risk factor is a possibility, MD&A is a description of what happened, a note is an accounting fact), and for a call the name of the person speaking.
4. **Change over time**, when asked ("when did they start saying", "what's new"):
   - On earnings calls, `GetTranscriptPhraseTrend` counts a word or phrase across the last 8 to 12 calls in one call, with mentions per call and sample quotes.
   - In filings, run the same search over successive years with `startDate` and `endDate`, then report the first appearance, the latest, and how the wording moved.
   - To compare this year's risk factors with last year's, search both annual reports for the same topic and read both passages; report what was added, removed or reworded.

## Output

Before writing, check that each quote below came from a `ReadDocumentLines` result; if one did not, go back and read it. Lead with the direct answer in one or two sentences. Then the evidence, each item in this form:

```
> "<verbatim quote>"
<Company>, <form type> filed <date>, lines <start>-<end>, <section or speaker and role>
<link from the search result>
```

End with one line on what was searched: document types, date range and terms.

## Accuracy rules

- Quote verbatim. Mark omitted text with an ellipsis and never stitch separate passages into one quote.
- Cite the line range you actually read with `ReadDocumentLines`, not the approximate one from search.
- Absence is a finding only within what you searched: "not found in <documents> searched for <terms>", never "the company never mentioned it".
- Keep the company's statements separate from your reading of them, and mark the reading as yours.
- `ReadDocumentLines` returns up to 2,000 lines and gives the next start line when it truncates; read long sections in chunks.
