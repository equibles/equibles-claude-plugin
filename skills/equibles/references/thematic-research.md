# Thematic research

Read [the Equibles MCP contract](mcp-contract.md). A theme is a claim about many companies at once ("tariffs are squeezing retailers", "AI capex is lifting power equipment"). Turn it into named companies with evidence, separate those for whom it is material from those who merely mention it, and show whether it is building or fading. Search finds what companies say, so the result is a map of disclosed exposure; say so.

Budget: discovery takes 3 to 5 searches, and each company kept costs 2 to 3 more calls. Aim for 5 to 10 names unless asked for a wide sweep.

## Steps

1. **Search terms.** Two to four queries in the language companies use, with synonyms and the specific nouns (a regulation's name, a drug class, a component). Decide the direction: beneficiaries, casualties or both.
2. **Discover across the market.** `SearchDocuments` with no `ticker`:
   - `documentTypes: [EarningsCallTranscript]` with `startDate` about two quarters back for what is said now; `[TenK]` for structural exposure in business descriptions and risk factors.
   - `maxResultsPerCompany: 1` or `2` spreads results; `maxResults` 20 to 40; `maxExcerptChars` around 600.
   - `match: phrase` for a specific term; ranked search for a concept.
   - Repeat with `excludeTickers` (up to 25) set to companies found, to reach further names.
3. **Triage.** Material (management quantifies it, guides on it, or analysts ask about it), directional (benefit or harm), or a passing mention. Drop passing mentions. For each company kept, `ReadDocumentLines` around the hit for the exact lines and speaker.
4. **Trend.** `GetTranscriptPhraseTrend` with the ticker and key phrase: mentions per call over the last 8, prepared remarks against Q&A. Rising in Q&A means investors are pushing; rising in prepared remarks means management wants to talk about it.
5. **Size the exposure where disclosed:** `GetRevenueBreakdown` (a segment or region tied to the theme), `GetCompanyKpis`, `GetCustomerConcentration`, `GetGuidance` (a stated dollar impact). No number given: "unquantified".
6. **Second-order names**, when they matter: `GetSupplyChain` on two or three core companies (Pro plan).
7. **Profile the shortlist in one call:** `ScreenStocks` with `tickers` and `columns: revenuegrowth, operatingmargin, evrevenue, pe, change3m, change1y`.

## Output

```
## <Theme>: who is exposed, as of <date>
<two sentences: the theme and what the evidence says overall>
| Company | Exposure | How material | Evidence | Mention trend |
| <name (TICKER)> | benefits / hurt / mixed | <quantified or "unquantified"> | "<short quote>" (<doc, date, lines, link>) | <rising / steady / fading over N calls> |
**Most exposed:** 2 to 3 names and why.
**Already in the price?** recent performance and valuation of the shortlist.
**What this search can't see:** private companies, companies that don't discuss it, undisclosed exposure.
Searched: document types, dates, queries.
```

- Every company in the table needs a verbatim quote with document, date and lines; none from general knowledge.
- Not appearing in search is not evidence of no exposure.
- Don't sum exposures stated on different bases.

**Card:** none; a theme map is text.
