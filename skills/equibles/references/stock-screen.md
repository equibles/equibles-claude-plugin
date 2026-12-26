# Stock screen

Read [the Equibles MCP contract](mcp-contract.md). A screen is a hypothesis written as filters. Translate fuzzy words into thresholds the user would agree with, keep out junk that passes on a technicality, and be honest that a screen finds candidates, not answers.

## Steps

1. **Translate the idea and show the translation.** "Cheap quality compounders" might become ROIC above 15%, revenue growth above 8%, net debt under 2x EBITDA, P/E below its own 5-year average. Where a word could mean several things, pick the common reading and say which.
2. **Build the `ShowScreenerResults` call:** one `filters` object holding the arguments of `ScreenStocks`.
   - **Bounds** as `min...` and `max...` arguments: market cap, price, P/E, dividend yield, revenue growth, gross margin, net income, dollar volume, short interest, days to cover, squeeze score, insider sentiment and net insider buying, institutional ownership, 13F holder count and change, conviction, crowding, private-fund ownership, active holders' change, tenure, and price against holders' estimated cost. Plus `sector`, `industry`, `index` (for example `sp-500`) and `hasGoingConcernDoubt`. An unknown sector, industry or index name returns the accepted list.
   - **A `formula`** for anything else, over metric keys with comparisons, arithmetic, AND, OR and NOT, for example `roic > 15 AND pe < peavg5 AND netdebtebitda < 2`. Percents are plain numbers. Useful keys:
     - valuation: `pe, evebitda, evebit, evrevenue, ps, pb, pfcf, fcfyield, earningsyield, peg, pffo`; history `peavg3, peavg5, evebitdaavg5, evrevenueavg5`
     - growth: `revenuegrowth, epsgrowth, revenuecagr3, revenuecagr5, revenuecagr10, epscagr5, fcfcagr5`
     - quality: `grossmargin, operatingmargin, netmargin, fcfmargin, roic, roe, roa, debtequity, netdebtebitda, interestcoverage, currentratio, sbcrevenue, shareschange`
     - capital returns: `dividendyield, buybackyield, shareholderyield, payoutratio, dividendgrowth, dividendyears`
     - price: `change1w, change30d, change3m, change6m, changeytd, change1y, change5y, offhigh52, offlow52, pricesma50, pricesma200, rsi, beta, volatility, relativevolume, iv30, ivrank`
     - ownership: `institutionalownership, convictionshare, crowding, activeholderchange, holdertenure, costgap, shortinterest, daystocover, squeezescore, insidersentiment, insiderbuy`
       - `insiderbuy` is officers' and directors' open-market purchases minus sales over 90 days, in USD. Exclude all trades on filings with the Rule 10b5-1 box checked. The single box per filing can't tell you which trades were under a plan. If that excludes every qualifying trade, leave the figure blank. Never read a blank as zero, equal purchases and sales or no trades.
     An unknown key is answered with every accepted key; correct once from the reply.
   - Prefer bounds where one exists. Below Pro, a formula is limited to three plain conditions with one AND or OR; bounds are never limited.
   - Other markets: `market` with country codes (`GB,FR`, `JP`, `CA`) or `all`. A watchlist: `tickers` (up to 200).
3. **Keep the junk out** unless the user wants it: a liquidity floor (`minDollarVolume`, for example 5000000), a size floor (`minMarketCap`), and `minNetIncome: 0` when "quality" or "profitable" is implied. A stock missing a filtered metric is excluded, which silently drops loss-makers from any P/E filter; say so.
4. **Order and show.** `sortBy` the metric the idea is about, and `columns` (up to 12) for the numbers behind each criterion.
5. **Read the result before presenting it.**
   - **The Show answer says the user sees the card:** that screen is the answer, however many matched. Don't run a narrower one: the card would show a different list from your text. Give the full count and shortlist from its top rows.
   - **The rows came as text and over about 40 matched:** tighten the weakest threshold with `ScreenStocks` and say so.
   - **Under 5 matched:** relax one threshold with `ScreenStocks` and say which; if a card is on screen, say that it shows the first thresholds.
   - Check outliers you plan to highlight (a P/E of 2 after a one-time gain, a yield before a cut, an ROIC of several hundred percent on a tiny capital base) with `GetValuationMultiples` or `GetFinancialFact`, or add an upper bound.
6. **Shortlist** the top 5 to 10. For the two or three most interesting, one line each from `GetEarningsBrief` or `GetStockProfile`, and offer the next step by name (snapshot, comparison, memo).

Ready-made rankings save a screen: `GetShortSqueezeScores`, `GetInsiderSentimentScores` (`clusterBuysOnly`), `GetMarketWide13FActivity`, `GetMostHeldStocks`, `GetIndexForecast`, `GetMarketWideCongressionalActivity`.

## Output

```
## Screen: <the idea in the user's words>
**Criteria as applied:** each filter and threshold, plus the floors added.
**Matches:** N (top M by <sort>). Data dates: <as printed>.
| Ticker | Company | Industry | Mkt cap | <criterion columns> |
**Worth a closer look:** 2 to 3 names, one line each, with any caveat.
**What this screen can't see:** what the filters miss or assume.
```

**Card (first call):** `ShowScreenerResults`. When the user sees the card, leave the table out: the text gives the criteria, the count, the dates and the closer look.
