# Equibles for Claude

Stock research workflows that teach Claude how to use Equibles market data well. Each skill is a written recipe: which Equibles tools to call, in what order, and how to present the answer with dates and sources, so you get a consistent, checkable result instead of a one-off answer.

## Skills

One company:

| Skill | Use it for |
| --- | --- |
| `stock-snapshot` | A quick, sourced read on one stock: price and 52-week range, valuation against peers, analyst consensus, the next earnings date, recent news, and insider or short-interest flags. |
| `earnings-preview` | Before a company reports: the date, consensus against management's guidance, its record against past guidance, themes and analyst questions from recent calls, KPI trends, and the options-implied move. |
| `earnings-recap` | After a company reports: results against the consensus that stood before the release, the guidance change, management tone, key quotes with speakers, what analysts pressed on, and the stock's reaction. |
| `fundamentals-deep-dive` | The financials: multi-year growth, margins, cash conversion, dilution, returns on capital, debt maturities, capital returns, non-GAAP adjustments, and valuation history. |
| `filing-research` | What a company said or disclosed, from SEC filings and earnings calls, with verbatim quotes and the document, date, line numbers and link for each. |
| `investment-memo` | Deep research: a full report with the record, management's track record, competitive position, risks, ownership, valuation, a bull case, a bear case, and what would change the view. |

Across companies:

| Skill | Use it for |
| --- | --- |
| `peer-comparison` | Two or more companies side by side, or a peer group built for one company: growth, margins, returns, leverage, valuation, and what explains the gaps. |
| `thematic-research` | A theme across the whole market: which companies are exposed to or talking about a topic, in their own words, how the discussion is trending, and how large the exposure is. |
| `supply-chain-map` | A company's customers, suppliers, competitors and partners, who depends on whom, and what one company's results mean for the others. |
| `ownership-research` | Who owns a stock and who is buying or selling it (institutions, insiders, activists), or what a given fund holds and did last quarter. |
| `stock-screen` | An idea in plain words turned into a screen: fundamentals, valuation against history, growth, price action, short interest, insider and ownership signals. |

In Claude Code, run a skill directly, for example `/equibles:earnings-preview NVDA` or `/equibles:investment-memo UBER`, or just ask a question and Claude picks the matching skill.

Each skill tells Claude to keep tool calls to what the question needs. A snapshot takes about seven calls; a full investment memo takes 35 to 50, which matters on the Equibles free plan (100 requests a day). A few datasets (supply-chain relationships, option data) need a paid Equibles plan; the skills say so and carry on without them.

## What it connects to

The plugin adds one remote MCP server, `https://mcp.equibles.com/mcp`, the same server as the Equibles connector in Claude's directory. The skills work with whichever Equibles connection you have: the directory connector, a server you added yourself, or the plugin's own.

- If the plugin's server is the one in use, sign in once with an Equibles account over OAuth (in Claude Code: `/mcp`, select it, then Authenticate). Equibles has a free plan; some datasets need a paid plan (see https://equibles.com/pricing).
- Tool calls send only the arguments Claude passes (tickers, dates, search text) to Equibles, under the Equibles privacy policy: https://equibles.com/legal/privacy.
- The plugin contains only text files (skill instructions, this README, the manifest and the MCP server address) plus its icon. It runs no code on your machine and sends nothing to any other service.

## Data notes

Every skill asks Claude to state the as-of date and source of each figure and to say plainly when data is missing. Nothing here is investment advice.

## Support

Documentation: https://equibles.com/docs/mcp. Contact: https://equibles.com/legal/contact.

## License

MIT, see `LICENSE`.
