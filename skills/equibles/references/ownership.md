# Ownership

Read [the Equibles MCP contract](mcp-contract.md). Ownership answers what charts can't: who is on the other side, and are the informed holders adding or leaving. It is easy to misread, so state the limits every time. For what one investor holds, use [investor portfolios](investor-portfolios.md).

## Fetch by question

1. **The split:** `GetOwnershipSummary`: 13F institutions, insiders, 13D and 13G blocks and the remaining float, in shares and percent of shares outstanding. `view: ultimate` adds the largest ultimate parents.
2. **Every holder in one table:** `GetAllHolders` with `source` (`13f`, `13dg`, `insider`, `fund`, `nonus` or `all`).
3. **Quality of the holder base:** `GetOwnershipSignals`: conviction (holders with it among their ten largest), crowding (high-turnover and private-fund shares, with a percentile), tenure, estimated average cost and the share sitting at a loss, active holders' like-for-like change, 13D and 13G filers, and holder-overlap peers. The cost figure is an estimate; label it so.
4. **Largest holders:** `ShowTopHolders` when holders are the main subject, `GetTopHolders` beside another (`holderTypes` and `styles` filter, for example index-like against concentrated). `GetHolderMix` with `dimension` (`type`, `style`, `turnover`, `horizon`, `aum`, `pf`, `country`, `fundtype`) shows which kinds of holders are adding.
5. **This quarter's moves:** `ShowInstitutionalBuyersSellers` when they are the main subject, `GetTopInstitutionalBuyersSellers` beside another (largest share additions and reductions, new and closed positions); `GetInstitutionalOwnershipHistory` for the multi-quarter trend of shares and holder count.
6. **Insiders:** `ShowInsiderTransactions` with only the `ticker` when insiders are the main subject (US listings; `monthlyTotals` and later pages stay with the data tool). Beside another subject, `GetInsiderTransactions` with `transactionType: Buy`, then `Sell`. Judge open-market trades only (awards, exercises and tax withholding are routine). Several insiders buying within weeks is the strong signal. `GetInsiderSentimentScores` with the `ticker` ranks it against all stocks; `SearchInsiders` resolves a named insider for a question about one person; `GetForm144ProposedSales` shows sales insiders have announced but not yet made.
7. **Activists and 5% holders:** `GetBeneficialOwnership`: each 13D or 13G filer's latest stake and change. A 13D means intent to influence; a switch from 13G to 13D is news. Several reporting persons on one filing claim the same block; never add them.
8. **Funds:** `GetFundsHoldingStock` for mutual funds and ETFs (see [funds and ETFs](funds-and-etfs.md)).
9. **Who might buy next:** `GetHolderTargets` lists 13F filers that own the stock's peers but not the stock.
10. **The other side:** shorts in [short interest](short-interest.md); members of Congress in [government and Congress](government-and-congress.md).

## Read

- State the 13F quarter; filings arrive up to 45 days after it ends. While the window is open the tools say results cover only funds that have filed; so should the answer.
- Judge buying and selling by the change in shares; a change in value includes the price move.
- 13F shows long US-listed stock positions. Shorts, most non-US holdings and cash are invisible; options are separate rows, never shares held.
- Institutional ownership above 100% of shares outstanding is overlap between filings; report it and explain.
- A holder appearing or vanishing can be a late filing. Use the like-for-like figures and the notes on excluded filers.
- Outside the US, see [international companies](international-companies.md) for major-holding notices and local insider registers.

## Output

```
## Who owns <Company> (<TICKER>), 13F quarter ended <date>
**Split:** institutions X%, insiders Y%, 13D/G blocks Z%, float.
**Holder base:** conviction, crowding percentile, tenure, estimated cost vs price.
**Biggest moves:** top buyers and sellers by shares, new and closed positions.
**Insiders (last 90 days):** open-market buys and sells, who and how much; Form 144 notices.
**Activists and 5% holders:** filer, stake, 13D or 13G, date.
**Read:** 2 to 3 sentences on whether informed holders are adding or leaving, and how sure that is.
**Limits:** data dates and what 13F can't show.
```

**Card (first call):** the one that matches the question. "Who holds it": `ShowTopHolders`. "Who bought and sold": `ShowInstitutionalBuyersSellers`. "What are insiders doing": `ShowInsiderTransactions`. A full review: `ShowTopHolders` only. The other lenses come from the data tools; none for activists, funds or the split alone.
