---
name: ownership-research
description: Researches who owns a stock and how that is changing, or what a given investor holds and is doing, using Equibles 13F, 13D/G, insider and short-interest data. Covers the ownership split, the quarter's biggest institutional buyers and sellers, conviction and crowding, activist and 5% stakes, open-market insider buying and selling, and for a fund its portfolio, latest moves, overlap with other funds and clone performance. Use this whenever someone asks "who owns X", "are institutions buying or selling X", "is smart money in this", "any insider buying", "what did Berkshire / a fund buy last quarter", "what do these hedge funds have in common", "is this a crowded trade", or mentions 13F, 13D, activists or insiders.
---

# Ownership research

Ownership data answers a question price charts can't: who is on the other side, and are the informed holders adding or leaving? It is also easy to misread. 13F filings are a snapshot from up to 45 days after quarter end, they show long US-listed positions only, and a position's dollar value moves with the share price even when nobody trades. This skill gets the signal and states those limits each time.

Decide first whether the question is about a stock or about an investor, and run only that half.

## A stock: who owns it, and who is moving

1. **The split.** `GetOwnershipSummary`: institutions, insiders, 13D and 13G blocks and the remaining float, in shares and percent of shares outstanding.
2. **The quality of the holder base.** `GetOwnershipSignals`: conviction (how many holders have it among their ten largest positions), crowding (shares held by high-turnover funds, with a percentile), how long holders have held, their estimated average cost and the share of holdings sitting at a loss, active holders' like-for-like change, and the 13D and 13G filers on record. The cost figure is an estimate from quarterly average prices; label it so.
3. **This quarter's moves.** `GetTopInstitutionalBuyersSellers`: the largest share additions and reductions, including new and closed positions. `GetInstitutionalOwnershipHistory` puts it in a multi-quarter trend of shares held and holder count.
4. **Insiders.** `GetInsiderTransactions` with `transactionType: Buy`, then `Sell`: open-market trades only, which are the informative ones (awards, option exercises and tax withholding are routine). Several different insiders buying within weeks is the strong signal. `GetInsiderSentimentScores` with the `ticker` ranks the stock against all others.
5. **Activists and large holders.** `GetBeneficialOwnership`: each 13D or 13G filer's latest stake. A 13D means the holder may seek to influence the company; a switch from 13G to 13D is news. Several reporting persons on one filing claim the same block, so never add them together.
6. **The other side**, if relevant: `GetShortInterest` for the short position's trend, and `GetHolderMix` to split holders by type, style or turnover.

## An investor: what they own, and what they did

1. **Find the filer.** `SearchInstitutions` by name, or `GetSuperInvestors` for the curated list of well-known managers. Use the name or CIK it returns; an ambiguous name returns candidates, never a silent pick.
2. **The book.** `GetInstitutionSummary` (value, position count, concentration, turnover) and `GetInstitutionPortfolio` (positions by size). `GetInstitutionSectorAllocation` for the industry tilt.
3. **The latest moves.** `GetInstitutionQuarterlyActivity`: initiated, increased, reduced and exited positions against the prior quarter, with the filing date.
4. **Across investors.** `CompareInstitutionPortfolios` for the overlap between two funds; `GetInstitutionConsensusHoldings` for the stocks 2 to 25 named funds hold in common.
5. **Would copying them have worked?** `GetInstitutionCloneBacktest` replays the reported portfolio, rebalanced on the filing lag, against a benchmark.

For the whole market in a quarter: `GetMarketWide13FActivity` (most bought, sold, initiated, exited) and `GetHolderTypeFlows` (net flows by kind of investor).

## Output

For a stock:

```
## Who owns <Company> (<TICKER>), 13F quarter ended <date>
**Split:** institutions X%, insiders Y%, 13D/G blocks Z%, float.
**Holder base:** conviction, crowding percentile, tenure, estimated cost vs price.
**Biggest moves this quarter:** top buyers and sellers by shares, new and closed positions.
**Insiders (last 90 days):** open-market buys and sells, who and how much.
**Activists and 5% holders:** filer, stake, 13D or 13G, date.
**Read:** 2 to 3 sentences on whether informed holders are adding or leaving, and how sure that is.
**Limits:** data dates, and what 13F data can't show.
```

For an investor: the book in brief, the quarter's five largest moves in each direction, the tilt, and the same limits.

## Accuracy rules

- State the 13F quarter and that filings arrive up to 45 days after it ends. While a filing window is open, results cover only funds that have filed; the tools say so, and so should the answer.
- Judge buying and selling by the change in shares. A change in position value includes the price move.
- 13F covers long US-listed stock positions. Shorts, most non-US holdings and cash are invisible, and options are reported separately and are not shares held.
- 13F institutional ownership can exceed 100% of shares outstanding because filings overlap; report it as given and explain it.
- A holder appearing or disappearing can be a missing or late filing. Use the tools' like-for-like figures and their notes on excluded filers.
- No buy or sell call, and don't present another investor's position as a reason to own a stock.
