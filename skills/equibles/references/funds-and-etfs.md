# Funds and ETFs

Read [the Equibles MCP contract](mcp-contract.md). Answer what a fund holds, how it performed, and which funds hold a stock.

## Find the fund

- ETFs: `SearchEtfs` by ticker, name, sponsor or ISIN (`exchange` for one non-US exchange).
- Mutual funds and other registered funds: `SearchFunds` by name, ticker, SEC series id or registrant; the profile id or series id it returns feeds the tools below.
- Brazilian funds: the same `SearchFunds`, by name words or register number; they follow the US matches in their own section.

## Fetch by question

- For an ETF's settled performance, assets, allocation, top holdings and the latest NAV per share its sponsor published, use `ShowEtf` with the `ticker` when one ETF is the question, `GetEtfProfile` beside another subject. Prices, options and shorts for the ETF ticker come from the stock tools.
- For NAV per share on earlier dates, use `GetEtfNavHistory` with the exact listing, either the US ticker or the `MIC:TICKER` that `SearchEtfs` returns. Add the optional `startDate` and `endDate` for a range. Where the same day's as-traded close is comparable, the row also gives it with the signed premium (+) or discount (−). Use only the comparisons it returns and never calculate a missing one.
- For the estimated value of a whole US fund series since its last portfolio report, use `GetFundNavEstimate`. It covers every share class together and is never a NAV per share, so don't compare it with a share price.
- **What it holds:** `ShowEtf` with `maxResults` when it is the question, `GetEtfHoldings` beside another subject or for a second ETF (`maxResults` up to 500; coverage marked full or partial), or `GetFundProfile` for a registered fund's largest holdings from its latest portfolio report.
- **Operations and costs:** `GetFundNcenReports`: the annual N-CEN data (service providers, securities lending, and other operational facts).
- **Which funds hold a stock:** `GetFundsHoldingStock` (`registrantOrSeries` to filter by sponsor). With a `MIC:TICKER` it reads the fund regimes covered for that listing (Swedish funds, Canadian ETFs, Brazilian funds, and US funds that hold it), each in its own section; never add them together.
- **A Brazilian fund's portfolio:** `GetFundProfile` with the id from `SearchFunds` or the register number.
- **Index fund flows:** `GetIndexFundFlows` for money moving into or out of the fund that tracks an index and what it traded at its last rebalance (see [index membership](index-membership.md)).
- **Overlap between two ETFs:** fetch both holdings lists and compare by ticker; say the reporting dates.

## Read

- Holdings carry their report date; fund portfolios are filed with a lag (US monthly reports are made public with a delay). Say the date.
- Give a published NAV per share with its valuation date and currency. It can be older than the latest close and in another currency than the listing trades in.
- A missing NAV, or a dash for the close or the premium or discount, is unavailable. Never fill it with another day's close, another listing or `GetFundNavEstimate`.
- Weights are of net assets; positions can be derivatives, cash or bonds. Don't sum weights across funds.
- An ETF ticker's price history is in [price and returns](price-and-returns.md); total return needs its distributions (`GetDividendHistory` works for ETFs).

## Output

The fund in one line (sponsor, assets, focus), then the requested table (holdings by weight, or funds by position size) with its date, and sources.

**Card (first call):** `ShowEtf` with the exact US ticker or `MIC:TICKER` for a question about one ETF. None for a mutual fund, NAV history, an overlap or which funds hold a stock.
