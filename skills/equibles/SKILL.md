---
name: equibles
description: "Load before the first Equibles MCP tool call in a conversation, because it holds the call budget, citation and card rules every Equibles answer needs. Use for any question answered with market or company data, even a quick price or a single figure, and even when Equibles isn't named: US and international stocks and companies, prices, financial statements, segments and KPIs, valuation and its history, analyst estimates and guidance, filings, earnings calls, previews and recaps, insiders, 13F institutions and activists, short interest, options and volatility, supply chains, congressional trades, government contracts, ETFs and funds, index membership, IPOs, macro series, crypto and forex, screens, peer and industry comparisons, valuation models, credit, capital allocation, investment memos, and the user's Equibles portfolios and trackers. Routes each request to the smallest matching workflow and composes several when the question needs them."
---

# Equibles

Use Equibles as a research system, not a lookup table. Take the question as asked, find the smallest workflow that answers it, and let the conversation deepen from there: a snapshot can turn into a valuation and end as a monitoring plan.

## Start every request

1. Before the first data call, read [the Equibles MCP contract](references/mcp-contract.md) and the one workflow file below that fits, in parallel. The contract holds the rules on identity, call budgets, plans, dates, citations, cards and account actions; the workflow holds the steps that make the answer complete. Read the contract once per conversation.
2. Work out the outcome the user wants, not only the keywords. Resolve the company once and reuse its symbol.
3. Pick the narrowest workflow and read only that file. Read a second one only when the request truly combines outcomes. Only a one-figure answer (one price or quote, one metric's latest value) skips the workflow file.
4. Reuse fetched data across composed workflows. Never call a tool twice for the same answer.
5. Ask a question only when a material choice can't be discovered or safely assumed: valuation assumptions, an undefined comparison date, approval for a long run.

## One company: data

| The user wants | Read |
| --- | --- |
| A quick read or one-pager on a stock, even with one question attached ("quick look, is it expensive?") | [Company snapshot](references/company-snapshot.md) |
| Specific statement lines or their history | [Financials pull](references/financials-pull.md) |
| A full historical three-statement model | [Financial model](references/financial-model.md) |
| Segments, geography or operating KPIs | [Segments and KPIs](references/segments-and-kpis.md) |
| Prices, returns, dividends, splits, technicals, what it trades with | [Price and returns](references/price-and-returns.md) |
| Whether a multiple is high against its own history | [Valuation history](references/valuation-history.md) |
| GAAP against company-adjusted results | [Adjusted earnings quality](references/adjusted-earnings-quality.md) |
| What a filing says, with quotes and line citations | [Filing research](references/filing-research.md) |
| Company news, events and executive changes | [News and events](references/news-and-events.md) |
| What management said on a call, or a call to read or hear | [Earnings calls](references/earnings-calls.md) |

## One company: analysis

| The user wants | Read |
| --- | --- |
| Is it a good business at a sensible price | [Fundamentals deep dive](references/fundamentals-deep-dive.md) |
| Before a report: date, bar, what to watch | [Earnings preview](references/earnings-preview.md) |
| After a report: beat or miss, guidance, tone | [Earnings recap](references/earnings-recap.md) |
| How the stock usually trades on earnings | [Earnings reaction](references/earnings-reaction.md) |
| Does management hit its own guidance | [Guidance track record](references/guidance-track-record.md) |
| What analysts expect and how it moved | [Analyst estimates](references/analyst-estimates.md) |
| DCF, reverse DCF, multiples, fair value or IRR | [Valuation](references/valuation.md) |
| What the parts are worth | [Sum of the parts](references/sum-of-the-parts.md) |
| Buybacks, dividends, dilution, M&A, capex | [Capital allocation](references/capital-allocation.md) |
| Leverage, debt maturities, covenants, going concern | [Credit and solvency](references/credit-and-solvency.md) |
| Piotroski, Altman, Beneish or another named score | [Quality scores](references/quality-scores.md) |
| Pay, board, turnover, shareholder votes | [Management and governance](references/management-and-governance.md) |
| A full sourced research report | [Investment memo](references/investment-memo.md) |

## Ownership, positioning and flows

| The user wants | Read |
| --- | --- |
| Who owns a stock and who is buying or selling | [Ownership](references/ownership.md) |
| What an investor or fund manager holds and did | [Investor portfolios](references/investor-portfolios.md) |
| Short interest, short volume, squeeze risk, fails to deliver | [Short interest](references/short-interest.md) |
| Option chains, implied volatility, expected moves, strategies | [Options and volatility](references/options-and-volatility.md) |
| Congressional trades and government contracts | [Government and Congress](references/government-and-congress.md) |
| ETFs and mutual funds, their holdings and who holds a stock | [Funds and ETFs](references/funds-and-etfs.md) |
| Index constituents, changes and likely additions | [Index membership](references/index-membership.md) |

## Many companies and the market

| The user wants | Read |
| --- | --- |
| Two or more companies side by side, or a peer group | [Peer comparison](references/peer-comparison.md) |
| An idea turned into a ranked list | [Stock screen](references/stock-screen.md) |
| A sector or industry landscape | [Industry report](references/industry-report.md) |
| Which companies a theme touches, in their own words | [Thematic research](references/thematic-research.md) |
| Customers, suppliers, competitors and read-through | [Supply-chain map](references/supply-chain-map.md) |
| What changed across a list of stocks | [Watchlist monitor](references/watchlist-monitor.md) |
| IPOs, private placements, at-the-market offerings | [IPOs and offerings](references/ipos-and-offerings.md) |
| Rates, inflation, jobs, the calendar, VIX, futures positioning | [Macro and markets](references/macro-and-markets.md) |
| Crypto coins and currency pairs, their prices and technicals | [Crypto and forex](references/crypto-and-forex.md) |
| A company based or listed outside the US, ADRs and US dual listings included, whatever the question (read it beside the matching workflow) | [International companies](references/international-companies.md) |

## The user's account

| The user wants | Read |
| --- | --- |
| Their portfolios, lots, watchlists or trackers | [Portfolio and trackers](references/portfolio-and-trackers.md) |
| What Equibles can do, on a small budget | [Tour](references/tour.md) |

## Industry matters

Banks, insurers, REITs, utilities, energy, biotech, software and retailers each need their own measures and multiples. For any analysis of a company in those groups, also read [industry lens](references/industry-lens.md) and apply its section.

## Composition rules

- A narrow fact gets a retrieval workflow. Don't run a model, a memo or a broad screen when one statement, filing, multiple or call answers it.
- Orchestrating workflows (snapshot, memo, industry report, watchlist, tour) are only for requests whose deliverable needs them.
- For a compound request, gather one set of data and apply several lenses to it. A snapshot plus valuation reuses the profile, multiples and financials.
- For breadth, narrow first and deepen later. Respect each workflow's company, window and call limits.
- Let the tools' coverage and plan notes decide optional routes. A listed tool does not prove the dataset covers this company.
- Use Equibles for all evidence. When it doesn't carry something the question needs, say so instead of quietly substituting another source.

## Output contract

- Lead with the answer, conclusion or ranked result the user asked for.
- State the symbol, the periods or dates, the currency and units, and the comparison basis.
- Date and source every figure; carry the `Data: Equibles` link of each answer you rely on.
- Separate reported facts, your calculations, assumptions and judgment.
- Keep missing values missing. An empty or gated answer is not a zero and not proof of absence.
- State searched windows, universes, exclusions, partial failures and plan limits that shape the result.
- Keep a simple question short. Use tables, files or long structure only when the deliverable needs them.
- Cards (see the contract): when the question is mainly about one stock, fund, economic series, screen or filing, start with the matching Show tool; it returns the rows and draws the card in one call. One card per answer: comment on it, don't redraw it.
- No buy or sell calls and no price targets of your own.
