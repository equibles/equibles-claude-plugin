# Supply-chain map

Read [the Equibles MCP contract](mcp-contract.md). A customer cutting orders, a supplier raising prices or a rival winning a contract shows up in linked companies' numbers a quarter or two later. Map the links, rank them by how much money rides on each, and, when asked, trace what one company's news means for the rest.

The relationship tools need a Pro plan. On a plan note, say so and use what the open tools support: `GetCustomerConcentration` for disclosed customer dependence, `GetFederalSubcontracts` for government supply links, and a market-wide `SearchDocuments` for the company's name to see who discusses it.

## Steps

1. **The map.** `GetSupplyChain` returns customers, suppliers, competitors and partners, each with the relationship's role, any stated share of revenue or receivables, and evidence.
   - `lens: dependsOn` orders by the share of this company's revenue (who it relies on); `lens: dependents` by the share of the other company's revenue (who relies on it, the one for read-through).
   - `quantifiedOnly: true`, `side`, `maxResults` and `period: past` (relationships that ended) as needed.
2. **Shared links.** `GetSupplyChainOverlap` shows which suppliers and customers also serve its competitors; `vs` one competitor splits them into both, only the company, only the rival. Shared suppliers are bottlenecks; exclusive ones are advantages or single points of failure.
3. **The company's own disclosure.** `GetCustomerConcentration` ("one customer accounted for 31% of revenue"), including customers it doesn't name.
4. **Unlisted counterparties.** A row with an organization slug instead of a ticker is a private company or government body; `GetOrganization` with the slug shows what is known and who else names it.
5. **Government links.** `GetGovernmentContracts` and `GetFederalSubcontracts` for prime and sub relationships (see [government and Congress](government-and-congress.md)).
6. **Read-through**, for an event or report:
   - The news in the reporter's words: `GetEarningsBrief`, `GetRevenueBreakdown`, `GetGuidance`.
   - From the `dependents` lens, the three to five companies with the largest stated share.
   - One `ScreenStocks` call with those `tickers` and `columns: revenuegrowth, operatingmargin, change30d, change3m`, and `GetUpcomingInvestorEvents` for when each reports.
   - `GetCorrelatedStocks` with `scope: Market` on the reporter: whether the market already treats them as linked.

## Output

```
## <Company> (<TICKER>) value chain, as of <date>
**Customers** | **Suppliers** | **Competitors** | **Partners**
| Company | Role | Stated share | Evidence |
**Who depends on whom:** largest dependencies each way, with shares.
**Shared with competitors:** suppliers or customers serving several rivals.
**Concentration risk:** disclosed dependence.
**Read-through** (if asked): the news, which linked companies it reaches, the size of each link, when each reports.
**Gaps:** relationships with no stated share; counterparties the evidence doesn't name.
```

- A relationship not listed is not evidence that none exists; many companies never name counterparties. Say so every time.
- A share belongs to the company that stated it, with its date; label derived shares.
- Read-through is reasoning, not a forecast; mark the inference as yours.
- Quote evidence as returned; don't strengthen it.

**Card:** none.
