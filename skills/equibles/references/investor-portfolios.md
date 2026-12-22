# Investor portfolios

Read [the Equibles MCP contract](mcp-contract.md). Answer what an investor holds and did from its 13F filings, and say what 13F can't show.

## Find the filer

- `SearchInstitutions` by name or CIK (brand aliases such as Vanguard resolve), or `GetSuperInvestors` for the curated list of well-known managers. Use the name or CIK returned; an ambiguous name returns candidates, never a silent pick.
- For a private-fund or advisory firm, `SearchInvestmentAdvisers` and `GetInvestmentAdviser` (by CRD) give its Form ADV profile: regulatory assets, clients, office.
- `GetLatest13FFilings` shows whether this quarter's filing is in yet.

## Fetch by question

- **The book:** `GetInstitutionSummary` (13F value, position count, concentration, turnover, profile) and `ShowInstitutionPortfolio` with the `institutionName` (positions by size, `maxResults` up to 500; `GetInstitutionPortfolio` for later pages, a second investor or beside another subject).
- **The tilt:** `GetInstitutionSectorAllocation` (`groupBy: sector` or industry); `GetInstitutionStyleHistory` for style, turnover and horizon bands over time.
- **The latest moves:** `GetInstitutionQuarterlyActivity` (initiated, increased, reduced, exited; `bucket` for one).
- **Activist stakes:** `GetInstitutionBeneficialOwnership` for the 13D and 13G stakes it has disclosed, with a 13D's stated purpose.
- **Across investors:** `CompareInstitutionPortfolios` for overlap between two; `GetInstitutionConsensusHoldings` for the stocks 2 to 25 named funds hold in common (`minInstitutions` 2 or more).
- **Would copying them have worked:** `GetInstitutionCloneBacktest` replays the reported portfolio on the filing lag against a benchmark (`windowYears` or dates).
- **The whole market's quarter:** `GetMarketWide13FActivity` with `bucket` (`top-buys`, `top-sells`, `new-positions`, `sold-out-positions`); `GetHolderTypeFlows` for net flows by kind of filer; `GetMostHeldStocks` by breadth, conviction or crowding.

## Read

- 13F is a quarter-end snapshot filed up to 45 days later; the fund may have traded since. Say the quarter and filing date.
- Long US-listed positions only: shorts, most non-US stocks, bonds and cash are invisible. 13F value is not the firm's total assets.
- Judge moves by share changes, not value changes.
- A clone backtest is hypothetical: it trades on the filing date, ignores costs and taxes, and past results say little about the future.
- Never present an investor's position as a reason to own a stock.

## Output

The book in brief (value, positions, top 10 weight, tilt), the quarter's five largest moves each way with share changes, then the comparison or backtest if asked, and the limits.

**Card (first call):** `ShowInstitutionPortfolio` for "what does X own". None for the quarter's moves, an overlap or a backtest.
