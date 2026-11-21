# Equibles for Claude

Stock research workflows that teach Claude how to use Equibles market data well. Each skill is a written recipe: which Equibles tools to call, in what order, and how to present the answer with dates and sources, so you get a consistent, checkable result instead of a one-off answer.

## Skills

| Skill | Use it for |
| --- | --- |
| `stock-snapshot` | A quick, sourced read on one stock or a short list: price and 52-week range, valuation against peers and its own history, analyst consensus, the next earnings date, recent news, and insider or short-interest flags. |
| `earnings-preview` | Before a company reports: the date, consensus against management's guidance, the themes and analyst questions from the last call, KPIs to watch, and the options-implied move. |
| `earnings-recap` | After a company reports: results against the consensus that stood before the release, the guidance change, management tone, key quotes with speakers, what analysts pressed on, and the stock's reaction. |
| `fundamentals-deep-dive` | Business quality: multi-year growth, margins, cash conversion, segments, company KPIs, returns on capital, debt, customer concentration, non-GAAP adjustments, and valuation history against peers. |
| `filing-research` | Questions answered from SEC filings and earnings-call transcripts, with verbatim quotes and the document, date and line numbers for each. |

In Claude Code, run a skill directly, for example `/equibles:earnings-preview NVDA`, or just ask a question and Claude picks the matching skill.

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
