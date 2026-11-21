---
name: stock-snapshot
description: Quick, sourced read on one stock or a short list of stocks using Equibles data, covering price and 52-week range, valuation against peers and its own history, analyst consensus, the next earnings date, recent company news, and insider or short-interest flags. Use this whenever someone asks "what's going on with TICKER", "give me a quick look at", "is X expensive", "how is X doing", wants a stock overview, a one-pager, or a side-by-side of a few tickers, even if they don't say "snapshot".
---

# Stock snapshot

Give a busy investor the five things they check first about a stock, each with a date and a source, in under a page. The value is speed plus trust: every number should be traceable to an Equibles tool result, and anything missing should be called missing rather than filled in from memory.

## Steps

1. **Pin down the listing.** If the user gave a company name, a non-US company, or an ambiguous symbol, call `SearchListings` and use the symbol it returns (a bare ticker for US listings, `MIC:TICKER` elsewhere). Use `GetStockProfile` for the description, sector, industry, fiscal year end and market cap.
2. **Price.** Call `GetLatestClosingPrices` with every ticker in one call: settled close, one-session change, volume and 52-week range. Call `GetMarketStatus`; if a US session (pre-market, regular or after hours) is open, add `GetLiveQuote` and label it with its session and time.
3. **Valuation.** Call `GetValuationMultiples` for current multiples with the peer median and quartiles, and `GetValuationMultiplesHistory` to say whether today's level is high or low against the company's own last few years. Name the multiple that suits the business: EV/EBITDA or P/E for profitable companies, EV/Revenue or Price/Sales for unprofitable ones, P/FFO for REITs.
4. **Expectations.** Call `GetAnalystEstimates` for consensus revenue and EPS for the current and next fiscal year. Each answer states where the consensus came from; carry that through.
5. **What's next and what's new.** Call `GetUpcomingInvestorEvents` with `eventType: EarningsCall` for the next report date, and `GetInvestorRelationsNews` (about the last 30 days) for recent releases.
6. **Flags, only when they say something.** Call `GetInsiderTransactions` with `transactionType: Buy` and then `Sell` for open-market trades in the last 90 days, and `GetShortInterest` for the latest settlements and days to cover. If short interest looks heavy, `GetShortSqueezeScores` with the ticker gives short interest as a share of shares outstanding and a peer-relative score. Mention flags only if notable: a cluster of open-market buys, a large sale by the CEO or CFO, days to cover above about 5, or a short position that rose sharply over the last few settlements.

For a list of tickers, batch the calls that accept lists and present one comparison table instead of separate write-ups.

## Output

```
## <Company> (<TICKER>) snapshot, <as-of date>
<one line: what the company does, sector, market cap>

| | |
|---|---|
| Price | $X (±Y% on <date>), 52-week range $A to $B |
| Valuation | <multiple> Nx vs peer median Mx; <high/low/in line> vs its 5-year range |
| Consensus | FY<YY> revenue $X, EPS $Y (<source as stated>) |
| Next earnings | <date and time, or "not yet announced"> |

**Recent news:** 2 to 3 bullets with dates.
**Flags:** only the notable ones, or "none notable".
**Bottom line:** one or two sentences of what stands out, no buy or sell call.
Sources: the tools and dates used.
```

## Accuracy rules

- Quote dates from the tool results. Closes, multiples and estimates can each be from a different day, so say which day each is from.
- Keep reported figures and estimates visibly separate.
- If a tool returns nothing or errors, say "not available from Equibles" for that row; don't estimate it.
- Fiscal years follow the company's own calendar; say "FY2026" rather than "2026" when it differs from the calendar year.
