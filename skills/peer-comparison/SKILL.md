---
name: peer-comparison
description: Compares two or more companies side by side using Equibles data, or builds a peer group for one company and shows where it stands. Covers growth, margins, returns on capital, leverage, valuation against each company's own history, price performance, and what differs in business mix and recent narrative. Use this whenever someone asks "X vs Y", "compare A, B and C", "who are X's competitors and how does it stack up", "which is the best-run company in this industry", "is X cheap relative to peers", or wants an industry landscape or comp table, even if they give only one ticker and say "peers".
---

# Peer comparison

A comparison is only as good as two choices: which companies are in the set, and whether the numbers are like for like. Most bad comp tables fail on one of them, by mixing businesses that don't compete, or by lining up periods and accounting bases that don't match. This skill makes both choices explicit, then gets the whole table in very few calls.

## Steps

1. **Settle the peer set.** If the user named the companies, use them. If not, build the set and say how:
   - `ScreenStocks` with `tickers: [SUBJECT]` returns the subject's exact industry name; `ScreenStocks` with that `industry` (sorted by market cap) lists the listed companies in it.
   - `GetSupplyChain` with `side: competitors` lists its competitors as Equibles maps them, which catches rivals an industry label misses. It needs an Equibles Pro plan; if it answers with a plan note, carry on without it.
   - `GetOwnershipSignals` lists holder-overlap peers (companies the same active investors own), and `GetCorrelatedStocks` the stocks that trade with it. These show what the market treats as comparable.
   - Keep four to eight companies of broadly similar size and business. Say which ones are imperfect comparables and why (a conglomerate, a much larger company, a different end market).
2. **Get the table in one call.** `ScreenStocks` with `tickers: [all of them]` and `columns` (up to 12 metric keys per call) returns one row per company. Choose columns for the question:
   - Growth and profitability: `revenuegrowth, revenuecagr3, grossmargin, operatingmargin, netmargin, fcfmargin`
   - Quality and balance sheet: `roic, roe, netdebtebitda, interestcoverage, sbcrevenue, shareschange`
   - Valuation: `pe, evebitda, evrevenue, ps, fcfyield, peavg5, evebitdaavg5`
   - Returns to owners and price: `dividendyield, buybackyield, change1y, changeytd, offhigh52, beta`
   A second call with another set of columns is fine. An unknown key is answered with the full list of keys.
3. **Line up a specific line item** when the question turns on one. `CompareFinancialFact` puts one concept (for example `revenue`, `operating-income`, `research-and-development`, `capital-expenditures`) for up to 25 tickers on the same fiscal year. Check its Period End column: fiscal years end in different months, and the tool lists tickers with no data for the period separately.
4. **Check valuation properly.** For the subject (and any company the conclusion leans on), `GetValuationMultiples` gives each multiple with the peer median, quartiles and the inputs behind it. Use it to confirm anything surprising in the screener row: if the two disagree, or the multiples tool shows a dash, treat the screener figure as unconfirmed and say so.
5. **Explain the differences**, for the two to four companies that matter most. Numbers show who is ahead; these show why:
   - `GetRevenueBreakdown`: segment and geographic mix, which often explains a margin gap.
   - `GetEarningsBrief`: each management's latest account of demand, pricing and outlook.
   - `GetCompanyKpis`: the operating metrics each company chooses to report.

## Output

```
## <Subject or group>: peer comparison, as of <date>
Peer set: <names>, chosen by <how>. Imperfect comparables: <which and why>.

| Company | Mkt cap | Rev growth | Op margin | ROIC | Net debt/EBITDA | <valuation multiple> | vs own 5y avg | 1y price |
|---|---|---|---|---|---|---|---|---|

**Where each stands:** one line per company on what it leads and trails in.
**What explains the gaps:** mix, scale, pricing, investment phase, with evidence.
**Valuation read:** who trades at a premium or discount to the group and to its own history, and whether fundamentals account for it.
**Caveats:** fiscal calendars, accounting differences, missing data.
Sources: tools and data dates.
```

## Accuracy rules

- Report the data dates the screener prints (prices, short interest and 13F data each have their own).
- Don't rank on a single metric. A higher margin with shrinking revenue is not "better".
- Mark a dash as "not available", and leave a company out of an average it has no data for; say so.
- Adjusted and GAAP figures are different measures. Keep a column on one basis.
- No buy or sell call. Describe what the market is paying for each company and what would have to be true.
