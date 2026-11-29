# Crypto and forex

Read [the Equibles MCP contract](mcp-contract.md). Coins and currency pairs, priced from one exchange's trades in US dollars (coins) or the second currency (pairs).

## Fetch by question

- **Latest price:** `GetCryptoQuote` with up to 25 coin `symbols` (`BTC` here is Bitcoin, never a stock ticker); `GetForexQuote` with up to 25 `pairs` (`EUR/USD`).
- **History:** `GetCryptoPrices` or `GetForexPrices` (daily candles, UTC days, weekends included) with dates and `maxResults` up to 500.
- **Intraday:** `GetCryptoIntradayPrices` or `GetForexIntradayPrices` with `interval` (`1min` to `4hour`), around the clock.
- **What's covered:** `ListCryptoAssets` (symbols only: no names, market caps or supply) and `ListForexPairs` (`currency` to filter).
- **Converting a stock's figures:** use the daily pair close on the figure's date, and state the rate and date. For a whole series, convert each period at its own rate.
- **Crypto-linked stocks and funds:** the stock tools cover them (miners, exchanges, spot ETFs); use [price and returns](price-and-returns.md) and [funds and ETFs](funds-and-etfs.md).

## Read

- One exchange's price and volume, not the whole market's; there is no market cap. A forex rate is from trades, not an official reference rate.
- A day without trades has no candle; don't fill it.

## Output

Lead with the price or move and its UTC time or dates, then the table.

**Card (when asked, or unasked only after a bracketed Show line):** when the user asks to see or chart a coin or pair, draw `ShowPriceChart` with `market` set to `crypto` or `forex` and the same symbol and dates (the price answer names it).
