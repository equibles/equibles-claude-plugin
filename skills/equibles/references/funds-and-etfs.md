# Funds and ETFs

Read [the Equibles MCP contract](mcp-contract.md). Answer what a fund holds, how it performed, and which funds hold a stock.

## Find the fund

- ETFs: `SearchEtfs` by ticker, name, sponsor or ISIN (`exchange` for one non-US exchange).
- Mutual funds and other registered funds: `SearchFunds` by name, ticker, SEC series id or registrant; the profile id or series id it returns feeds the tools below.
- Brazilian funds: the same `SearchFunds`, by name words or register number; they follow the US matches in their own section.

## Fetch by question

- **An ETF's profile:** `GetEtfProfile`: settled performance, assets, allocation and top holdings. Prices, options and shorts for the ETF ticker come from the stock tools.
- **What it holds:** `GetEtfHoldings` (`maxResults` up to 500; coverage marked full or partial) or `GetFundProfile` for a registered fund's largest holdings from its latest portfolio report.
- **Operations and costs:** `GetFundNcenReports`: the annual N-CEN data (service providers, securities lending, and other operational facts).
- **Which funds hold a stock:** `GetFundsHoldingStock` (`registrantOrSeries` to filter by sponsor). With a `MIC:TICKER` it reads the fund regimes covered for that listing (Swedish funds, Canadian ETFs, Brazilian funds, and US funds that hold it), each in its own section; never add them together.
- **A Brazilian fund's portfolio:** `GetFundProfile` with the id from `SearchFunds` or the register number.
- **Index fund flows:** `GetIndexFundFlows` for money moving into or out of the fund that tracks an index and what it traded at its last rebalance (see [index membership](index-membership.md)).
- **Overlap between two ETFs:** fetch both holdings lists and compare by ticker; say the reporting dates.

## Read

- Holdings carry their report date; fund portfolios are filed with a lag (US monthly reports are made public with a delay). Say the date.
- Weights are of net assets; positions can be derivatives, cash or bonds. Don't sum weights across funds.
- An ETF ticker's price history is in [price and returns](price-and-returns.md); total return needs its distributions (`GetDividendHistory` works for ETFs).

## Output

The fund in one line (sponsor, assets, focus), then the requested table (holdings by weight, or funds by position size) with its date, and sources.

**Card:** none.
