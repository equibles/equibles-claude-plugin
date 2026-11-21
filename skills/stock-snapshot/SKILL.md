---
name: stock-snapshot
description: Quick, sourced read on ONE stock using Equibles data, covering price and 52-week range, valuation against peers and its own history, analyst consensus, the next earnings date, recent company news, and insider or short-interest flags. Use this whenever someone asks "what's going on with TICKER", "quick look at X", "is X expensive", "how is X doing", or wants a stock overview or one-pager, even if they don't say "snapshot". For two or more companies side by side use peer-comparison; for a full research report use investment-memo.
---

# Stock snapshot

Give a busy investor the handful of things they check first about a stock, each with a date and a source, in under a page. The value is speed plus trust: every number traces to an Equibles tool result, and anything missing is called missing rather than filled in from memory.

A snapshot should cost about seven tool calls. Run the independent ones in parallel, and stop when the question is answered.

## Steps

1. **Pin down the listing, only if needed.** For a company name, a non-US company or an ambiguous symbol, call `SearchListings` and use the symbol it returns (a bare ticker for US listings, `MIC:TICKER` elsewhere).
2. **Core read, in parallel.**
   - `GetStockProfile`: what the company does, sector, industry, fiscal year end.
   - `GetLatestClosingPrices`: settled close, one-session change, 52-week closing range.
   - `GetValuationMultiples`: market cap, current multiples, and the peer median and quartiles for each.
   - `GetAnalystEstimates`: consensus revenue and EPS for the current and next fiscal year. The answer states where the consensus came from; carry that through.
   - `GetUpcomingInvestorEvents` with `eventType: EarningsCall`: the next report date.
   - `GetInvestorRelationsNews`: the last few weeks of company releases.
3. **Flags, in one call.** `ScreenStocks` with `tickers: [TICKER]` returns short interest as a percent of shares, days to cover, the squeeze score, insider sentiment, net insider buying over 90 days and the change in 13F holders in a single row. Open the detail tool (`GetInsiderTransactions`, `GetShortInterest`) only for a flag worth explaining: a cluster of open-market buys, a large sale by the CEO or CFO, days to cover above about 5, or short interest that is high for its industry.
4. **Only when the question calls for it.**
   - "Is it expensive?": add `GetValuationMultiplesHistory` and say where today's multiple sits in the company's own range, not only against peers.
   - During a US session: `GetLiveQuote`, labelled with its session and time.

Pick the multiple that suits the business: EV/EBITDA or P/E for profitable companies, EV/Revenue or Price/Sales for unprofitable ones, P/FFO for REITs. A dash in the valuation table means the input could not be proven, so report it as unavailable rather than computing your own.

## Output

```
## <Company> (<TICKER>) snapshot, <as-of date>
<one line: what the company does, sector, market cap>

| | |
|---|---|
| Price | $X (±Y% on <date>), 52-week range $A to $B |
| Valuation | <multiple> Nx vs peer median Mx (quartiles Q1 to Q3) |
| Consensus | FY<YY> revenue $X, EPS $Y (<source as stated>, read <date>) |
| Next earnings | <date and time, or "not yet announced"> |

**Recent news:** 2 to 3 bullets with dates.
**Flags:** only the notable ones, or "none notable".
**Bottom line:** one or two sentences on what stands out. No buy or sell call.
Sources: the tools and dates used.
```

## Accuracy rules

- Closes, multiples, estimates and short interest each carry their own date; say which day each is from.
- Keep reported figures and estimates visibly separate. Forward P/E rests on consensus EPS that may be adjusted, so don't present it as the same measure as trailing GAAP P/E.
- If a tool returns nothing or errors, write "not available from Equibles" for that row. Don't estimate it.
- Fiscal years follow the company's own calendar; write "FY2026" when it differs from the calendar year.
