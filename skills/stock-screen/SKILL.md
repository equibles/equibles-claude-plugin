---
name: stock-screen
description: Turns an investing idea in plain words into an Equibles stock screen, runs it, and returns a shortlist with the numbers that matter. Handles fundamentals, valuation against a company's own history, growth rates, quality, price action, short interest, insider buying and institutional-ownership signals, across US and other markets. Use this whenever someone asks "find me stocks that...", "screen for...", "which companies have...", "cheap quality stocks", "high short interest with insider buying", "dividend growers", "what's down 30% but still growing", wants investment ideas matching criteria, or wants to filter their own watchlist.
---

# Stock screen

A screen is a hypothesis written as filters. The craft is in translating fuzzy words ("cheap", "quality", "beaten down") into thresholds the user would agree with, keeping out the junk that passes on a technicality, and being honest that a screen finds candidates, not answers.

## Steps

1. **Translate the idea, and show the translation.** Write each criterion as a metric and a threshold, and state it back in the answer. "Cheap quality compounders" might become ROIC above 15%, revenue growth above 8%, net debt under 2x EBITDA, P/E below its own 5-year average. Where a word could mean several things, pick the common reading and say which.
2. **Build the call.** `ScreenStocks` takes two kinds of filters:
   - **Bounds**, as `min...` and `max...` arguments: market cap, price, P/E, dividend yield, revenue growth, gross margin, net income, dollar volume, short interest, days to cover, squeeze score, insider sentiment and net insider buying, institutional ownership, 13F holder count and its change, conviction, crowding, holder tenure, and price against holders' estimated cost. Also `sector`, `industry`, `index` (for example `sp-500`) and `hasGoingConcernDoubt`.
   - **A `formula`** for anything else, written over metric keys with comparisons, arithmetic, AND, OR and NOT, for example `roic > 15 AND pe < peavg5 AND netdebtebitda < 2`. Percentages are plain numbers (15 means 15%). Useful keys by family:
     - valuation: `pe, evebitda, evrevenue, ps, pb, pfcf, fcfyield, earningsyield, peg`, and history `peavg5, evebitdaavg5, evrevenueavg5`
     - growth: `revenuegrowth, epsgrowth, revenuecagr3, revenuecagr5, epscagr5, fcfcagr5`
     - profitability and quality: `grossmargin, operatingmargin, netmargin, fcfmargin, roic, roe, netdebtebitda, interestcoverage, currentratio, sbcrevenue, shareschange`
     - capital returns: `dividendyield, buybackyield, shareholderyield, payoutratio, dividendgrowth, dividendyears`
     - price: `change30d, change3m, change1y, changeytd, offhigh52, pricesma50, pricesma200, rsi, beta, relativevolume, ivrank`
     - ownership: `institutionalownership, convictionshare, crowding, activeholderchange, shortinterest, daystocover, insiderbuy`
     An unknown key is answered with every accepted key, so try the natural name and correct from the reply.
   - Prefer bounds where one exists. On plans below Pro a formula is limited to three plain conditions joined by one AND or OR; bounds are never limited.
3. **Keep the junk out.** Unless the user wants them, add a liquidity floor (`minDollarVolume`, for example 5000000), a size floor (`minMarketCap`), and `minNetIncome: 0` when "quality" or "profitable" is implied. A stock missing a filtered metric is excluded, which silently removes companies with no earnings from any P/E filter. Mention that.
4. **Order and show.** `sortBy` the metric the idea is about (not market cap by default), and add `columns` (up to 12 keys) so the table shows the numbers behind each criterion. Other markets: `market` takes country codes such as `GB,FR` or `all`. To filter a watchlist, pass it as `tickers` (up to 200).
5. **Read the result before presenting it.**
   - Too many matches (over about 40): tighten the weakest threshold and say so. Too few (under 5): relax one and say which.
   - Look for outliers that suggest a data quirk or a special situation: a P/E of 2 after a one-time gain, a huge yield before a dividend cut, a return on capital of several hundred percent because the capital base is tiny. Check any you plan to highlight with `GetValuationMultiples` or `GetFinancialFact`, and consider an upper bound (for example `roic < 100`) when a ratio's top ranks are all such cases.
6. **Shortlist.** Present the top 5 to 10. For the two or three most interesting, one line each of context from `GetEarningsBrief` or `GetStockProfile` helps the user decide where to dig. Offer the next step by name: a snapshot, a peer comparison or a full memo.

Ready-made rankings exist for some ideas and save building a screen: `GetShortSqueezeScores` (squeeze candidates), `GetInsiderSentimentScores` (insider accumulation, with `clusterBuysOnly`), `GetMarketWide13FActivity` (what institutions bought and sold most), `GetMostHeldStocks`, and `GetIndexForecast` (likely index additions).

## Output

```
## Screen: <the idea in the user's words>
**Criteria as applied:** each filter with its threshold, plus the floors added.
**Matches:** N (showing the top M by <sort metric>). Data dates: <as the tool prints them>.

| Ticker | Company | Industry | Mkt cap | <criterion columns...> |
|---|---|---|---|---|

**Worth a closer look:** 2 to 3 names with one line each on why they stand out, and any caveat.
**What this screen can't see:** what the filters miss or assume.
```

## Accuracy rules

- Show the criteria exactly as run, including any you added or relaxed. A screen the user can't reproduce is not useful.
- Carry through the data dates the tool prints; prices, short interest and 13F data are each from different days.
- A screen result is a list of candidates. No buy or sell call, and no claim that passing the screen makes a stock attractive.
- Don't describe why a company passes from memory. If you say something about the business, it comes from a tool result.
