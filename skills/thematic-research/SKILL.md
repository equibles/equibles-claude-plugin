---
name: thematic-research
description: Researches a theme across the whole market using Equibles filings and earnings-call search. Finds which companies are exposed to or talking about a topic, shows the evidence in their own words, measures how the discussion is trending, and sizes the exposure where companies disclose it. Use this whenever someone asks "which companies are exposed to X", "who benefits from or is hurt by X", "who is talking about tariffs / GLP-1 / AI capex / reshoring", "find companies that mentioned X on recent calls", "build me a list of X plays", or wants a read across many companies on a trend, regulation, technology, input cost or event.
---

# Thematic research

A theme is a claim about many companies at once: "tariffs are squeezing retailers", "AI capex is lifting power equipment makers". The work is to turn that claim into a list of named companies with evidence, separate the ones for whom it is material from the ones who merely mention it, and show whether the theme is building or fading. Search finds what companies say, so the result is a map of disclosed exposure. Be clear about that limit.

Budget the run: discovery takes 3 to 5 searches, and each company you keep costs 2 to 3 more calls. Aim for a shortlist of 5 to 10 unless the user asks for a wide sweep.

## Steps

1. **Turn the theme into search terms.** Write two to four queries in the language companies use, including synonyms and the specific nouns (a regulation's name, a drug class, a component). Decide the direction you are looking for: beneficiaries, casualties or both.
2. **Discover, across the market.** `SearchDocuments` with no `ticker`:
   - `documentTypes: [EarningsCallTranscript]` with `startDate` about two quarters back shows what is being said now. `[TenK]` shows structural exposure in the business description and risk factors.
   - `maxResultsPerCompany: 1` or `2` spreads results across companies; `maxResults` 20 to 40.
   - `maxExcerptChars` around 600. Shorter excerpts often cut off before the relevant sentence.
   - `match: phrase` for a specific term; the default ranked search for a concept.
   - Run it again with `excludeTickers` set to the companies already found (up to 25) to reach further names.
3. **Triage.** For each company, decide from the excerpt whether the theme is material (management quantifies it, guides on it, or analysts ask about it), directional (benefit or harm), or a passing mention. Drop passing mentions. For each company you keep, `ReadDocumentLines` around the hit to confirm the meaning and get exact lines and the speaker.
4. **Measure the trend.** `GetTranscriptPhraseTrend` with the ticker and the key phrase counts mentions per call across the last 8 calls, split between prepared remarks and Q&A. Rising mentions in Q&A mean investors are pushing on it; rising mentions in prepared remarks mean management wants to talk about it.
5. **Size the exposure where it is disclosed.** Use whichever fits: `GetRevenueBreakdown` (a segment or region tied to the theme), `GetCompanyKpis` (a metric management reports on it), `GetCustomerConcentration` (dependence on a customer at the centre of the theme), `GetGuidance` (a stated dollar impact). If a company gives no number, say exposure is unquantified rather than guessing.
6. **Extend along the value chain**, when second-order names matter. `GetSupplyChain` on the two or three core companies lists their suppliers and customers (Equibles Pro plan; skip it if the tool answers with a plan note).
7. **Profile the shortlist in one call.** `ScreenStocks` with `tickers: [shortlist]` and `columns` such as `revenuegrowth, operatingmargin, evrevenue, pe, change3m, change1y` shows size, growth, valuation and how much the market has already moved.

## Output

```
## <Theme>: who is exposed, as of <date>
<two sentences: what the theme is and what the evidence says overall>

| Company | Exposure | How material | Evidence | Mention trend |
|---|---|---|---|---|
| <name (TICKER)> | benefits / hurt / mixed | <quantified if disclosed, else "unquantified"> | "<short quote>" (<doc, date, lines, link>) | <rising / steady / fading over N calls> |

**Most exposed:** 2 to 3 names and why.
**Already in the price?** what the shortlist's recent performance and valuation show.
**What this search can't see:** private companies, companies that don't discuss it, exposure nobody has disclosed.
Searched: document types, dates, queries.
```

## Accuracy rules

- Every company in the table needs a verbatim quote with document, date and line numbers. No company goes on the list from general knowledge alone.
- Not appearing in search is not evidence of no exposure. Say what was searched.
- Keep a company's own framing ("we expect to offset") distinct from your assessment of it.
- Don't sum or average exposures stated on different bases (revenue share, cost share, dollar impact).
- No buy or sell call, and no "basket" presented as a recommendation.
