---
name: supply-chain-map
description: Maps a company's value chain with Equibles data, covering its customers, suppliers, competitors and partners, who depends on whom and by how much, which suppliers and customers it shares with rivals, and what one company's results mean for the others. Use this whenever someone asks "who supplies X", "who are X's biggest customers", "who depends on X", "which companies sell to both X and Y", "what's the read-through from X's earnings for its suppliers", "second-order plays on X", or asks about customer or supplier concentration risk.
---

# Supply-chain map

Companies rarely move alone. A customer cutting orders, a supplier raising prices or a rival winning a contract shows up in the linked companies' numbers a quarter or two later. This skill maps those links, ranks them by how much money rides on each, and, when asked, traces what one company's news means for the rest of the chain.

The relationship tools need an Equibles Pro plan. If `GetSupplyChain` answers with a plan note, tell the user, then give what the open tools support: `GetCustomerConcentration` for the company's own disclosed customer dependence, and a market-wide `SearchDocuments` for the company's name to see who discusses it.

## Steps

1. **Pull the map.** `GetSupplyChain` with the ticker returns four sides (customers, suppliers, competitors, partners), each row with the relationship's role, any stated share of revenue or receivables, and supporting evidence.
   - `lens: dependsOn` orders by the share of this company's revenue: who it relies on.
   - `lens: dependents` orders by the share of the other company's revenue: who relies on it. This is the one to use for read-through.
   - `quantifiedOnly: true` keeps only relationships with a stated share. `side` narrows to one side, and `maxResults` raises the 50-per-side default.
2. **Find the shared links.** `GetSupplyChainOverlap` shows which of the company's suppliers and customers also serve its competitors. With `vs` set to one competitor it splits them into both, only the company, and only the competitor. Shared suppliers are bottlenecks; exclusive ones are potential advantages or single points of failure.
3. **Add the company's own concentration disclosure.** `GetCustomerConcentration` gives statements like "one customer accounted for 31% of revenue", including customers the company does not name.
4. **Look up counterparties that aren't listed.** A row with an organization slug instead of a ticker is a private company or government body; `GetOrganization` with that slug shows what is known about it and who else names it.
5. **Trace a read-through**, when the question is about an event or earnings report:
   - Get the news in the reporting company's words: `GetEarningsBrief` for the latest quarter, `GetRevenueBreakdown` for the segment that moved, `GetGuidance` for the outlook.
   - From the `dependents` lens, take the three to five companies with the largest stated share. A supplier that gets 40% of revenue from the reporter matters more than one that gets 2%.
   - For that shortlist: `ScreenStocks` with `tickers` and columns such as `revenuegrowth, operatingmargin, change30d, change3m` (one call), and `GetUpcomingInvestorEvents` for when each reports next.
   - `GetCorrelatedStocks` with `scope: Market` on the reporter shows which stocks actually trade with it, a check on whether the market already treats them as linked.

## Output

```
## <Company> (<TICKER>) value chain, as of <date>

**Customers** | **Suppliers** | **Competitors** | **Partners**
| Company | Role | Stated share | Evidence |
|---|---|---|---|

**Who depends on whom:** the largest dependencies in each direction, with shares.
**Shared with competitors:** suppliers or customers serving several rivals.
**Concentration risk:** disclosed customer or supplier dependence.
**Read-through** (if asked): what the news was, which linked companies it reaches, how large the link is for each, and when each reports next.
**Gaps:** relationships with no stated share; companies the evidence doesn't name.
Sources: tools and dates.
```

## Accuracy rules

- A relationship that is not listed is not evidence that none exists. Many companies never name their counterparties. Say so in every answer.
- Report a share as belonging to the company that stated it, with its date. A derived share (one computed from a stated dollar amount) should be labelled derived.
- Read-through is reasoning, not a forecast. State the link and its size, mark the inference as yours, and don't predict the linked company's results.
- Quote the evidence as the tool returns it; don't paraphrase it into a stronger claim.
