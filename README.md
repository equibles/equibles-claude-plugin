# Equibles for Claude and ChatGPT

Stock market data and research inside your AI assistant: live quotes and prices, options, financial statements, filings with line citations, earnings calls, 13F and insider ownership, short interest, screens and valuations, with every figure dated and sourced.

**[Add to Claude](https://claude.ai/directory/equibles)** · **[Add to ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6a64122eab2c8191ba139220db8963ef)** · **[Every other client](https://equibles.com/docs/mcp)** (Claude Code, Codex, Cursor, VS Code, Windsurf, Grok, Gemini CLI, Antigravity, Strands, or any MCP client)

Free to start: 100 requests a day, no credit card. You sign in with an Equibles account, so there is no API key to copy.

## Try it

Once Equibles is connected, ask in plain English. Starting with "Using Equibles, ..." makes sure the assistant reads the data instead of answering from memory.

| Ask | What comes back |
| --- | --- |
| Using Equibles, chart NVIDIA's price over the past year with its 50-day moving average. | A price chart card with the indicator drawn on it |
| Using Equibles, play Amazon's latest earnings call and list what analysts asked about. | The call's player card, then the analyst questions by topic |
| Using Equibles, which funds bought the most Tesla last quarter, and which sold? | The largest 13F buyers and sellers with share changes |
| Using Equibles, search Apple's latest 10-K for supply risks and cite the lines. | Quoted passages with links to the exact lines |
| Using Equibles, screen for profitable US small caps trading under 15 times earnings. | A screen of matching stocks with the columns asked for |

Cards (charts, statements, option chains, call players) open in clients that support them, such as Claude; other clients get the same answer as text.

## What the data covers

One server, `https://mcp.equibles.com/mcp`, with more than 180 tools. The full reference, with a real example for every tool, is at [equibles.com/docs/mcp/tools](https://equibles.com/docs/mcp/tools).

| Area | What you can read | Reference |
| --- | --- | --- |
| Prices and technicals | Live US quotes, daily and intraday history, 66 technical indicators, splits and dividends | [Prices](https://equibles.com/docs/mcp/tools/prices) |
| Options | US option chains with greeks and implied volatility, term structure, contract history, strategy analysis | [Options](https://equibles.com/docs/mcp/tools/options) |
| Fundamentals and valuation | Reported statements, any financial fact, KPIs, guidance, valuation multiples and their history | [Fundamentals](https://equibles.com/docs/mcp/tools/fundamentals) |
| Analyst estimates | Consensus revenue and earnings estimates with their history | [Estimates](https://equibles.com/docs/mcp/tools/analyst-estimates) |
| Filings and documents | Full-text search across filings and annual reports, with line-level reads | [Filings](https://equibles.com/docs/mcp/tools/filings) |
| Earnings calls and investor events | Transcripts, audio, tone and themes, analyst questions, slide decks, upcoming events | [Earnings](https://equibles.com/docs/mcp/tools/earnings) |
| Institutional holdings | 13F portfolios, top holders, buyers and sellers, quarterly activity, clone backtests | [13F holdings](https://equibles.com/docs/mcp/tools/holdings) |
| Funds, ETFs and advisers | Fund and ETF holdings and profiles, investment advisers | [Funds](https://equibles.com/docs/mcp/tools/funds), [ETFs](https://equibles.com/docs/mcp/tools/etfs) |
| Insiders and Congress | Insider transactions and ownership, proposed sales, congressional trades and net worth | [Insiders](https://equibles.com/docs/mcp/tools/insider), [Congress](https://equibles.com/docs/mcp/tools/congress) |
| Short selling | Short interest and volume, fails to deliver, squeeze scores, European short positions | [Short selling](https://equibles.com/docs/mcp/tools/short) |
| Capital and corporate events | Buybacks, offerings, debt profiles, executive changes, government contracts, IPOs | [Capital](https://equibles.com/docs/mcp/tools/capital), [Debt](https://equibles.com/docs/mcp/tools/debt-profiles), [IPOs](https://equibles.com/docs/mcp/tools/ipos) |
| Supply chains | Customers, suppliers and overlaps between companies | [Supply chains](https://equibles.com/docs/mcp/tools/supply-chain) |
| Indexes and screening | Index membership, changes and forecasts, a stock screener | [Indexes](https://equibles.com/docs/mcp/tools/indexes), [Screener](https://equibles.com/docs/mcp/tools/screener) |
| Macro, futures and sentiment | Federal Reserve series, the economic calendar, CFTC positioning, put/call ratios, VIX history | [Economic](https://equibles.com/docs/mcp/tools/economic) |
| Crypto and forex | Coin and currency-pair quotes, daily and intraday history | [Crypto](https://equibles.com/docs/mcp/tools/crypto), [Forex](https://equibles.com/docs/mcp/tools/forex) |
| Your account | Portfolios, lots, watchlists and trackers | [Portfolio](https://equibles.com/docs/mcp/tools/portfolio), [Trackers](https://equibles.com/docs/mcp/tools/web-data) |

Stocks outside the US use the exchange code and ticker, such as `XPAR:AIR` for Airbus; see [listings and markets](https://equibles.com/docs/mcp/tools/listings).

## What this plugin adds

The connector alone gives the assistant the tools. This plugin adds research workflows that teach the model how to use them well: which Equibles tools to call, in what order, how to date and cite every figure, and when to draw a card. The result is a consistent, checkable answer instead of a one-off.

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
