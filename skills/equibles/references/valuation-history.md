# Valuation history

Read [the Equibles MCP contract](mcp-contract.md). Answer "is it cheap against its own history" with the actual series and percentile, not a feeling.

## Fetch

1. `GetValuationMultiplesHistory`: up to about ten years of quarterly EV/Revenue, EV/EBIT, EV/EBITDA, P/E, Price/Sales and Price/Book (P/FFO and P/AFFO for REITs), each recomputed at its filing date from the facts filed by then.
2. `GetValuationMultiples` for today's reading and the peer median and quartiles, when the user wants both views.
3. Peers' own histories only when asked: for up to five peers, `ScreenStocks` with `tickers` and `columns: pe, peavg3, peavg5, evebitda, evebitdaavg5, evrevenue, evrevenueavg5` gives today against each company's 3- and 5-year averages in one call.

## Analyze

- Use the multiple that suits the business (see [industry lens](industry-lens.md)): EV/EBITDA or P/E when earnings are positive and stable, EV/Revenue or Price/Sales when they are not, P/FFO for REITs, Price/Book for banks and insurers.
- Report today's value, the median, the low and high, and today's percentile in the history. Use the median, not the mean, for skewed series.
- Drop dashes (inputs that could not be proven) and say how many quarters were dropped and why the reply gave.
- A multiple is cheap or expensive only next to what the business did. Note when growth, margins or rates changed enough to shift the range (a pre- and post-2022 regime, an acquisition, a spin-off).
- No fair value or target from this workflow. For that, use [valuation](valuation.md) with explicit assumptions.

## Output

```
<Company> (<TICKER>) <multiple>: <today> vs <N>-quarter median <m> (range <low> to <high>), <pct> percentile.
```
Then a short table (today, last report, 3- and 5-year averages, low, high), one or two sentences on what changed in the business over the window, and the peer context if fetched.

**Card (when asked, or unasked only after a bracketed Show line):** draw `ShowValuationHistory` with the same ticker. This card is usually the answer to "valuation against its own history"; the history answer names it.
