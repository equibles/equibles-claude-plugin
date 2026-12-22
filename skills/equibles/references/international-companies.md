# International companies

Read [the Equibles MCP contract](mcp-contract.md). Equibles covers listings across Europe, Canada, Brazil, Japan, China, Hong Kong and India, with each country's own regulatory sources. The rules on identity, currency and accounting matter more here.

## Identity and currency

- `SearchListings` by name, ticker or ISIN returns every listing of the security with its `MIC:TICKER`, currency and whether it is the main listing. `ListExchanges` lists the codes, currencies and session hours. Never build a code yourself.
- Use the main listing for fundamentals; a secondary listing or ADR resolves to the same company but trades in another currency. `GetStockProfile` lists the company's other listings.
- Prices are in the trading currency; financials in the reporting currency; valuation multiples in USD where the tool says so. Name each currency, and convert only at a dated rate ([crypto and forex](crypto-and-forex.md)).
- Fiscal years, IFRS line names and half-yearly reporting differ from US filers. Say so when comparing with US peers.

## Data by kind, outside the US

| Need | Tool |
| --- | --- |
| Statements and series | `GetFinancialStatement`, `GetFinancialFact` (from each issuer's regulatory filings) |
| Valuation | `GetValuationMultiples`, `GetValuationMultiplesHistory` (P/E only for companies no US exchange lists) |
| Screening | `ScreenStocks` with `market` (`GB,FR`, `JP`, `CA`, `CN,HK`, `all`) |
| Live quotes | `GetLiveQuote` for Canadian, Euronext, NSE and BSE listings |
| Filings lists | `GetCanadianFilings` (SEDAR+), `GetBrazilianFilings` (B3) |
| Filing text | `SearchDocuments` with the `MIC:TICKER` for the annual reports and foreign-filer reports Equibles holds |
| Calls, guidance, estimates, KPIs, debt, supply chain | the same tools as US companies, with `MIC:TICKER` |
| Insiders | `GetCanadianInsiderTransactions` (SEDI), `GetEuropeanDirectorTransactions` (Sweden today), `GetBrazilianInsiderTrading` (monthly totals by body) |
| Board and management pay | `GetBrazilianManagement` (B3); elsewhere, the annual report through `SearchDocuments` |
| Major holders | `GetMajorShareholdings` (UK, France, Netherlands, Spain, Japan and others), `GetBrazilianShareholders` |
| Short positions | `GetEuropeanShortPositions`, `GetCanadianShortPositions` |
| Funds holding it | `GetEuropeanFundHoldings`, `GetCanadianFundHoldings`, `GetBrazilianFundHoldings` |
| Government contracts | `GetGovernmentContracts` with `country: CA` for Canada |
| Options | `GetOptionChain` and related tools for TSX, TSXV and NSE where they say so |

US-only tools (13F, Form 4, FINRA shorts, most options) answer a non-US symbol saying so. A foreign company with a US listing (an ADR or a direct listing) has both sets: US ownership and short data on the US ticker, home-market disclosures on the `MIC:TICKER`.

## Output

Name the listing and currency up front ("ASML Holding, XAMS:ASML, in EUR"), then follow the matching workflow for the question, noting which local sources answered. Its Show tool takes the `MIC:TICKER` too, except the 13F ones; `ShowInsiderTransactions` draws no card for it and answers with the local register as text.
