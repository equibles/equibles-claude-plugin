# Government and Congress

Read [the Equibles MCP contract](mcp-contract.md). Two kinds of public record: what members of Congress trade, and what governments pay companies.

## Congressional trades

- **For one stock:** `GetCongressionalTrades` with `ticker`, `transactionType` (`Purchase` or `Sale`) and dates (last year by default).
- **For one member:** `SearchCongressMembers` to resolve the name, then `GetMemberTrades` (optionally with `ticker`) and `GetMemberNetWorth` for the net-worth bands from annual disclosures.
- **What Congress bought or sold:** `GetMarketWideCongressionalActivity` with `days` (up to 365), `direction` (`buys` or `sells`) and `chamber`.

Read them carefully:
- Amounts are disclosed ranges, never exact values; sum ranges as ranges (low to high).
- Members can file up to 45 days after the trade. The trade date and the disclosure date are both in the answer; say both. Market-wide rankings are by disclosure date.
- The asset column says whether it was stock, an option or a bond; a spouse's or a fund's trade is reported the same way.
- A trade is not evidence of inside information. State what was disclosed, not motive.

## Government contracts

- **What a company won:** `GetGovernmentContracts` with `ticker`, dates, `sortBy` (`amount` or `date`), `agency` filter, and `country` (`US` from USAspending, `CA` from Canada's contract disclosures).
- **Who works under whom:** `GetFederalSubcontracts` with `role` for a company's subcontractors under its prime contracts, or the primes it works under.
- **Largest contractors:** `GetTopGovernmentContractors` over a date range, one country at a time.
- **Concentration:** set contract dollars against revenue (`GetFinancialFact`, `revenue`) for dependence, and `GetCustomerConcentration` for the company's own statement of government revenue share.

Read: award amounts are obligations or total award values as each source defines them, not revenue recognized in a period; say which. Contract dates are award action dates.

## Output

Lead with the answer (who traded and when, or how much was awarded and by whom), then a dated table with amounts as ranges or award values, and the sources.

**Card:** none.
