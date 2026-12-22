# Company snapshot

Read [the Equibles MCP contract](mcp-contract.md). Give a busy investor the handful of things they check first, each dated and sourced, on one screen. Budget about five calls; enrich only when asked.

## Fetch

1. Identity only if needed: `SearchListings` for a name, a non-US company or an ambiguous symbol.
2. Core read, in parallel:
   - `ShowStockSnapshot`: the latest price (intraday on plans that include it, else the settled close) with the day's move and 52-week range, market cap, sector, and current multiples against the peer median.
   - `GetAnalystEstimates`: consensus revenue and EPS for the current and next fiscal year, with the kind of consensus the answer names.
   - `GetUpcomingInvestorEvents` with `eventType: EarningsCall`: the next report date.
   - `GetInvestorRelationsNews` with `maxResults: 5`: the latest company releases.
3. Flags in one call: `ScreenStocks` with `tickers: [TICKER]` and `columns: shortinterest, daystocover, insiderbuy, activeholderchange, change1y, offhigh52`. Open a detail tool only for a flag worth explaining: `GetInsiderTransactions` for a cluster of open-market buys or a large CEO or CFO sale, `GetShortInterest` for days to cover above about 5.
4. Only when the question calls for it:
   - "Is it expensive?": add `GetValuationMultiplesHistory` and place today's multiple in the company's own range.
   - A multiple, peer quartiles, the business description or the fiscal year end the snapshot's answer leaves out: `GetValuationMultiples` or `GetStockProfile`.
   - Management commentary: the latest `GetEarningsBrief` (see [earnings calls](earnings-calls.md)).

Pick the multiple that suits the business: P/E or EV/EBITDA for profitable companies, EV/Revenue or Price/Sales for unprofitable ones, P/FFO for REITs, Price/Book for banks and insurers (see [industry lens](industry-lens.md)).

## Output

```
## <Company> (<TICKER>) snapshot, <as-of date>
<one line: what it does, sector, market cap>

| | |
|---|---|
| Price | $X (±Y% on <date>), 52-week range $A to $B |
| Valuation | <multiple> Nx vs peer median Mx |
| Consensus | FY<YY> revenue $X, EPS $Y (<basis>, <consensus kind>, read <date>) |
| Next earnings | <date and time, or "not yet announced"> |

**Recent news:** 2 to 3 dated bullets.
**Flags:** only the notable ones, or "none notable".
**Bottom line:** one or two sentences on what stands out.
Sources: the Equibles links used.
```

- Closes, multiples, estimates and short interest each carry their own date.
- Forward P/E rests on consensus EPS that may be adjusted; don't present it as the same measure as trailing GAAP P/E.
- A row a tool could not fill reads "not available from Equibles".

**Card (first call):** `ShowStockSnapshot`. For how the stock has done, follow [price and returns](price-and-returns.md), whose card is `ShowPriceChart`.
