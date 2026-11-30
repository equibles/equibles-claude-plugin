# Equibles for Claude and ChatGPT

Stock and market research workflows that teach the model how to use Equibles data well: which Equibles tools to call, in what order, how to date and cite every figure, and when to draw a card. The result is a consistent, checkable answer instead of a one-off.

## One skill, many workflows

The plugin ships one skill, `equibles`. It reads the question, picks the smallest matching workflow, and composes several when the question needs them, so a snapshot can turn into a valuation without starting over.

| Area | Workflows |
| --- | --- |
| One company: data | snapshot, financials pull, financial model, segments and KPIs, price and returns, valuation history, adjusted earnings quality, filing research with line citations, news and events, earnings calls |
| One company: analysis | fundamentals deep dive, earnings preview, earnings recap, earnings reaction, guidance track record, analyst estimates, valuation (DCF, reverse DCF, multiples, IRR), sum of the parts, capital allocation, credit and solvency (debt maturities and covenants), quality scores, management and governance, investment memo |
| Ownership and positioning | ownership (institutions, insiders, activists), investor portfolios (13F), short interest, options and volatility, Congress and government contracts, funds and ETFs, index membership |
| Many companies | peer comparison, stock screen, industry report, thematic research, supply-chain map, watchlist monitor, IPOs and offerings, macro and markets, crypto and forex, international companies |
| Your account | portfolios, lots, watchlists and trackers; a short tour of what Equibles can do |

Sector-specific measures and multiples (banks, insurers, REITs, utilities, energy, biotech, software, retail, semiconductors, asset managers) are applied whenever the company calls for them.

In Claude Code, run it directly (`/equibles:equibles earnings preview for NVDA`) or just ask a question. In Codex, `$equibles`.

Each workflow keeps tool calls to what the question needs. A snapshot takes about seven calls; a full investment memo takes 35 to 50, which matters on the Equibles Free plan (100 requests a day). Some datasets (supply-chain relationships, option data) need a paid Equibles plan; the workflows say so and carry on without them.

## What it connects to

The plugin adds one remote MCP server, `https://mcp.equibles.com/mcp`, the same server as the Equibles connector in Claude's directory and the Equibles app in ChatGPT. The skill works with whichever Equibles connection you have.

- If the plugin's server is the one in use, sign in once with an Equibles account over OAuth (in Claude Code: `/mcp`, select it, then Authenticate). Equibles has a free plan; see https://equibles.com/pricing.
- Tool calls send only the arguments the model passes (tickers, dates, search text) to Equibles, under the Equibles privacy policy: https://equibles.com/legal/privacy.
- The plugin contains only text files (skill instructions, this README, the manifests and the MCP server address) plus its icons. It runs no code on your machine and sends nothing to any other service.

## Layout

- `.mcp.json`: the Equibles MCP server, shared by both packages.
- `.claude-plugin/plugin.json`: the Claude plugin.
- `.codex-plugin/plugin.json`: the OpenAI (ChatGPT and Codex) package, the existing Equibles listing with the skill added; see [OpenAI listing](docs/openai-listing.md) for how to upload a release.
- `skills/equibles/`: the skill (`SKILL.md`, `references/` with one file per workflow, `agents/openai.yaml` for Codex).
- `evals/`: test cases for the Claude Code plugin evaluator (prompt, graders) that check the skill fires, reads the right workflow, uses the right tools, draws no unasked card without the server's pointer, and grounds its figures. The no-card checks assume the test client declares no MCP Apps, as Claude Code does today.

## Data notes

Every workflow asks the model to state the date and source of each figure and to say plainly when data is missing. Nothing here is investment advice.

## Support

Documentation: https://equibles.com/docs/mcp. Contact: https://equibles.com/legal/contact.

## License

MIT, see `LICENSE`.
