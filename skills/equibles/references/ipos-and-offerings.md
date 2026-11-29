# IPOs and offerings

Read [the Equibles MCP contract](mcp-contract.md). Cover the new-issue pipeline and how listed companies raise equity.

## Fetch by question

- **The IPO pipeline:** `GetIpoFeed` with `status` (`Filed`, `Priced`, `Listed`, `Withdrawn`) and `filerType` (`Operating` or `Spac`): S-1 and F-1 registrations, newest activity first, each with its transaction type (primary, resale, direct listing).
- **One IPO in detail:** `GetIpoDetails` with the filer's CIK from the feed: lifecycle, offering classification, proposed ticker and exchange, price range and shares offered with the prospectus quotes, and its Equibles page. For the business and risks, search the prospectus with `SearchDocuments` (`documentTypes: [SOne]`) and read the passages ([filing research](filing-research.md)).
- **After listing:** price since the first trade with `GetStockPrices`; lock-up expiries from the prospectus text.
- **At-the-market programs:** `GetAtmPrograms`: agreement date, capacity, cumulative sales, remaining availability with as-of dates, expiry and status.
- **Private placements:** `GetFormDOfferings`: Regulation D offerings with amount, sold and remaining, first-sale date.
- **Shelf registrations and follow-ons:** `ListFilings` with `documentType: SThree` (or its form names) and dates.
- **Insiders selling:** `GetForm144ProposedSales` for announced sales of restricted or control shares.

## Read

- A price range in a filed prospectus is not the final price; pricing happens at the end. Say which document a figure comes from.
- An ATM's remaining capacity is as of its stated date; sales since then are unknown until the next report.
- Dilution: shares a raise could add as a share of shares outstanding (`GetStockProfile`), labeled potential until sold.

## Output

Lead with the answer (the pipeline this week, an IPO's terms, or how much stock a company can still sell), then the table with dates and sources.

**Card:** none.
