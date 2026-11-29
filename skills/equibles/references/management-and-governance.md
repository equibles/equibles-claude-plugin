# Management and governance

Read [the Equibles MCP contract](mcp-contract.md). Show who runs the company, what they are paid for, how stable the team is, how much they own and how shareholders vote.

## Fetch by question

- **Pay:** `GetExecutiveCompensation` (`maxYears` for depth): each named executive's salary, bonus, stock and option awards, non-equity incentive, other and total per fiscal year, from the proxy's summary compensation table. For what the pay is tied to, `ListFilings` with `documentType: Def14A`, then `SearchDocument` for "performance metrics" or "annual incentive" and `ReadDocumentLines`.
- **Turnover:** `GetExecutiveChanges` with `startDate` a few years back: appointments, resignations, terminations and retirements with the verbatim disclosure. Several CFO or chief accounting officer departures in a short window deserve a sentence.
- **What insiders own:** `GetInsiderOwnership` for each insider's latest holding, direct and indirect. For their trading, see [ownership](ownership.md).
- **Votes:** `GetShareholderVoteResults` (`meetings` up to 10): for, against, abstain and broker non-votes per matter and nominee. Say-on-pay support below about 70% or a director with heavy withholds is a signal.
- **Activists:** `GetBeneficialOwnership` for 13D filers and their stated purpose (see [ownership](ownership.md)).
- **Tone at the top:** `GetEarningsCallToneAndThemes` and the hedging score across calls, when the user asks how management communicates.

## Analyze

- Pay mix: how much is at risk (stock, options, incentives) against fixed, and how it moved with results and the stock.
- Alignment: insider ownership as a share of shares outstanding, against annual pay.
- Compare pay with peers only when the user names them; fetch the same tool for each.
- State facts; avoid labeling a person. "The CFO resigned 2026-03-14, the second CFO departure in 18 months" is the finding.

## Output

Lead with the answer to the question asked, then the table that supports it (pay by year and executive, changes by date, or votes by matter), with source filings and dates.

**Card:** none.
