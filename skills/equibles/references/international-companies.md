# International companies

Read [the Equibles MCP contract](mcp-contract.md). Equibles covers listings across Europe, Canada, Brazil, Japan, China, Hong Kong and India, with each country's own regulatory sources. The rules on identity, currency and accounting matter more here.

## Identity and currency

- `SearchListings` by name, ticker or ISIN returns every listing of the security with its `MIC:TICKER`, currency and whether it is the main listing. `ListExchanges` lists the codes, currencies and session hours. Never build a code yourself.
- Use the main listing for fundamentals; a secondary listing or ADR resolves to the same company but trades in another currency. `GetStockProfile` lists the company's other listings.
- Prices are in the trading currency; financials in the reporting currency; valuation multiples in USD where the tool says so. Name each currency, and convert only at a dated rate ([crypto and forex](crypto-and-forex.md)).
- Fiscal years, IFRS line names and half-yearly reporting differ from US filers. Say so when comparing with US peers. Where filings state half-years and no quarters, figures come as `H1` and `H2`: set them against the same half of another year or against full years, never against a quarter.

## Data by kind, outside the US

| Need | Tool |
| --- | --- |
| Statements and series | `GetFinancialStatement`, `GetFinancialFact` (from each issuer's regulatory filings) |
| Valuation | `GetValuationMultiples`, `GetValuationMultiplesHistory` (P/E only for companies no US exchange lists) |
| Screening | `ScreenStocks` with `market` (`GB,FR`, `JP`, `CA`, `CN,HK`, `all`) |
| Live quotes | `GetLiveQuote` for Canadian, Euronext, NSE and BSE listings |
| Filings lists | `ListFilings` (adds the covered register: SEDAR+ for Canada, CVM for Brazil) |
| Filing text | `SearchDocuments` with the `MIC:TICKER` for the annual reports and foreign-filer reports Equibles holds |
| Calls, guidance, estimates, KPIs, debt, supply chain | the same tools as US companies, with `MIC:TICKER` |
| Insiders | `GetInsiderTransactions` (Canada, Sweden, Brazil and other covered regimes; `monthlyTotals: true` for Brazil's monthly totals by body) |
| Board and management pay | `GetExecutiveCompensation` for a B3 listing (`BVMF:VALE3`; pay per body, never per person); elsewhere, the annual report through `SearchDocuments` |
| Major holders | `GetBeneficialOwnership` (major-holding notifications in the UK, France, Netherlands, Spain, Japan and others; for Brazil also the shareholders a company states) |
| Short positions | `GetShortInterest` for the totals regulators publish (Canada, Norway, Sweden); `GetShortPositionDisclosures` for the positions named holders disclosed to European registers |
| Funds holding it | `GetFundsHoldingStock` (each fund regime in its own section) |
| Government contracts | `GetGovernmentContracts` with `country: CA` for Canada |
| Options | `GetOptionChain` and related tools for TSX, TSXV and NSE where they say so |

The tools above take the `MIC:TICKER` and read that listing's own regimes, saying so where none is covered. US-only tools (13F, daily short volume, most options) answer a non-US symbol saying so. A foreign company with a US listing (an ADR or a direct listing) has both sets: US ownership and short data on the US ticker, home-market disclosures on the `MIC:TICKER`.

## Output

Name the listing and currency up front ("ASML Holding, XAMS:ASML, in EUR"), then follow the matching workflow for the question, noting which local sources answered. Its Show tool takes the `MIC:TICKER` too, except the 13F ones; `ShowInsiderTransactions` draws no card for it and answers with the local register as text.
