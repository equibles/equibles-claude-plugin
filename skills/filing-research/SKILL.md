---
name: filing-research
description: Answers questions from SEC filings and earnings-call transcripts using Equibles document search, with verbatim quotes and the document, filing date and line numbers behind each claim. Use this whenever someone asks what a company said or disclosed about a topic ("what does the 10-K say about China", "did management mention tariffs", "find the risk factor about", "when did they first talk about AI"), wants quotes or citations from filings or calls, or wants to search across many companies for a phrase or disclosure, even if they don't name a filing type.
---

# Filing research

People ask filing questions because they want the company's own words, not a summary of a summary. So the job is to find the passage, read enough around it to be sure of its meaning, and quote it with a citation the reader can check. Equibles stores filings and transcripts as numbered lines, which makes precise citations possible.

## Steps

1. **Search.** Call `SearchDocuments` with the question's key terms.
   - Set `ticker` for one company; omit it to search every company.
   - Narrow with `documentTypes` (for example `TenK`, `TenQ`, `EightK`, `TwentyF`, `Def14A`, `EarningsCallTranscript`) and `startDate` and `endDate`.
   - Use `match: phrase` when the exact wording matters, such as a defined term, a product name or a quote the user remembers. Otherwise keep the default ranked search and try a synonym or two if results are thin.
2. **Locate a specific document** when the user names one ("the latest 10-K", "the Q2 call"): call `ListFilings` with the ticker and `documentType` to get its document ID, then `SearchDocument` inside it. Use `searchMode: exact` for a literal string.
3. **Read the context.** For each promising excerpt, call `ReadDocumentLines` on the surrounding lines (about 20 to 60 around the hit) before quoting. Excerpts can cut off qualifiers like "except", "not" or "in the event that". Read the section heading so you know whether the passage is a risk factor, MD&A or a note to the financial statements.
4. **Track change over time** when asked ("when did they start saying..."): search the same phrase across filing years with date ranges, and report the first and most recent appearance, plus any wording changes between them.

## Output

Lead with the direct answer in one or two sentences, then the evidence:

```
> "<verbatim quote>"
<Company>, <form type> filed <date>, lines <start>-<end>, <section>
```

For calls, cite the speaker and role instead of a section. End with a short note of what was searched: document types, date range and terms.

## Accuracy rules

- Quote verbatim. Use an ellipsis for omitted text and never stitch separate passages into one quote.
- Absence is a finding only within what you searched. Say "not found in <documents> searched for <terms>", not "the company never mentioned it".
- Keep the company's claims separate from your interpretation; mark interpretation as yours.
- If a document is long, read in chunks; `ReadDocumentLines` returns up to 2,000 lines and gives the next start line when it truncates.
