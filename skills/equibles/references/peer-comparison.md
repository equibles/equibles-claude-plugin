# Peer comparison

Read [the Equibles MCP contract](mcp-contract.md). A comparison is only as good as two choices: which companies are in the set, and whether the numbers are like for like. Make both explicit, then get the table in very few calls.

## Steps

1. **Settle the peer set.** Keep companies the user named. Otherwise build the set and say how:
   - `ScreenStocks` with `tickers: [SUBJECT]` returns its exact industry; `ScreenStocks` with that `industry` (sorted by market cap) lists the companies in it.
   - `GetSupplyChain` with `side: competitors` lists the competitors companies name, which catches rivals an industry label misses (Pro plan; carry on without it on a plan note).
   - `GetOwnershipSignals` lists holder-overlap peers (what the same active investors own); `GetCorrelatedStocks` what trades with it.
   - Keep four to eight companies of similar size and business; say which are imperfect comparables and why. Ask before going past ten.
2. **The table in one call.** `ScreenStocks` with all `tickers` and up to 12 `columns` per call:
   - Growth and profitability: `revenuegrowth, revenuecagr3, grossmargin, operatingmargin, netmargin, fcfmargin`
   - Quality and balance sheet: `roic, roe, netdebtebitda, interestcoverage, sbcrevenue, shareschange`
   - Valuation: `pe, evebitda, evrevenue, ps, fcfyield, peavg5, evebitdaavg5`
   - Returns and price: `dividendyield, buybackyield, change1y, changeytd, offhigh52, beta`
   A second call with other columns is fine.
3. **One line item, aligned:** `CompareFinancialFact` for one concept across up to 25 tickers on the same fiscal year (`basis: calendar` when year ends differ). Check the period-end column.
4. **Confirm valuation:** `GetValuationMultiples` for the subject and any company the conclusion leans on (multiples with peer median, quartiles and inputs). If it disagrees with the screener or withholds a multiple, treat the screener figure as unconfirmed.
5. **Explain the gaps** for the two to four companies that matter most: `GetRevenueBreakdown` (mix often explains a margin gap), `GetEarningsBrief` (each management's account of demand and pricing), `GetCompanyKpis`.

## Output

```
## <Subject or group>: peer comparison, as of <date>
Peer set: <names>, chosen by <how>. Imperfect comparables: <which and why>.

| Company | Mkt cap | Rev growth | Op margin | ROIC | Net debt/EBITDA | <multiple> | vs own 5y avg | 1y price |
|---|---|---|---|---|---|---|---|---|

**Where each stands:** one line per company on what it leads and trails.
**What explains the gaps:** mix, scale, pricing, investment phase, with evidence.
**Valuation read:** who trades at a premium or discount to the group and to its own history, and whether fundamentals account for it.
**Caveats:** fiscal calendars, accounting bases, currencies, missing data.
```

- Report the data dates the screener prints (prices, shorts and 13F each have their own).
- Don't rank on one metric; a higher margin with shrinking revenue is not "better".
- Leave a company out of an average it has no data for, and say so. Keep a column on one accounting basis.

**Card:** none by default. If the user asks to see the table, `ShowScreenerResults` with the arguments of step 2 as its `filters`, in place of that call and with the columns the answer rests on (a second set of columns comes from `ScreenStocks`); when the question is one line item across the peers, `ShowFinancialMetric` in place of step 3.
