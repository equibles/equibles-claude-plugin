# News and events

Read [the Equibles MCP contract](mcp-contract.md). Lead with what changed and why it matters, from the company's own releases and filings.

## Fetch by question

- **Latest company announcements:** `GetInvestorRelationsNews` with `since` for the window (strict `yyyy-MM-dd`) and `maxResults`. For a US company whose IR site has no feed it returns the releases furnished with its 8-Ks, marked as such.
- **Material events in filings:** `ListFilings` with `ticker`, `documentType: EightK`, dates and `itemNumber` when the event type is known (`1.01` agreements, `2.01` acquisitions, `2.02` results, `5.02` officer changes, `5.07` votes, `8.01` other). Read the item with `SearchDocument` and `ReadDocumentLines`.
- **Executive and board changes:** `GetExecutiveChanges` with `action` (`Appointed`, `Resigned`, `Terminated`, `Retired`) and dates.
- **What's scheduled:** `GetUpcomingInvestorEvents` (earnings calls, conferences, presentations, shareholder meetings, soonest first, with the next earnings date known or projected). `ListInvestorEvents` for past events and their materials.
- **Who reports earnings in a week or date window:** `ShowEarningsCalendar` with `startDate` and `endDate` (up to 31 days), or `tickers` for named companies; `GetEarningsCalendar` beside another subject. Keep confirmed, expected and planned dates apart.
- **Market-wide filings feed:** `ListFilings` with no ticker and a `documentType` or `itemNumber` (for example every 8-K item 5.02 this week).
- **Sector calendars:** `GetFdaAdvisoryCommitteeMeetings` for FDA advisory-committee dates (not linked to tickers; match the sponsor yourself and say so). Macro releases are in [macro and markets](macro-and-markets.md).

## Rank and read

- Deduplicate a release and the 8-K that furnishes it; cite the release and name the filing.
- Order by materiality: results and guidance, M&A and financing, leadership changes, legal and regulatory, product and partnership news, routine items.
- A projected earnings date is an estimate from past timing. Say "projected" until the company confirms it.
- An empty window is not proof nothing happened. State the window and sources searched.
- Don't turn a headline into a figure: a dividend announcement is not dividend history, and an analyst headline is not consensus.

## Output

Lead with the two or three items that matter, each with its date, a one-line impact and its link. Then the rest compactly, and the window and sources searched.

**Card:** `ShowEarningsCalendar` is the first call for who reports in a window; none otherwise. For a filing the user asks to open, `ShowFiling` (see [filing research](filing-research.md)).
