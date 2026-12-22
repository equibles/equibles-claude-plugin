# Valuation

Read [the Equibles MCP contract](mcp-contract.md) and the company's [industry lens](industry-lens.md) section. Choose the method first, then fetch only its inputs. Every forward number is either consensus (labeled, with its date) or an assumption the user accepted.

## Pick the method

- **What is priced in** (reverse DCF): solve for the growth or margin the current enterprise value implies.
- **Intrinsic value** (DCF): explicit forecast, discount rate, terminal value, bridge to equity.
- **Relative value** (multiples): against peers and against the company's own history.
- **Dividend discount:** for stable payers (utilities, some banks and REITs).
- **Expected return / IRR:** entry price, assumed growth, margins, buybacks and dividends, exit multiple, horizon.
If the user doesn't say, use reverse DCF plus multiples and offer the rest.

## Fetch by method

- Always: `GetValuationMultiples` (market cap, EV and its inputs, current multiples, peer median and quartiles) and `GetStockProfile`.
- Cash-flow methods: `GetFinancialFact` with `fiscalPeriod: FY` for `revenue`, `operating-income`, `operating-cash-flow`, `capital-expenditures`, `depreciation-and-amortization`, `share-based-compensation`, `income-tax`, `pretax-income`, `weighted-average-shares-diluted`; `GetOwnerEarnings` for maintenance capex and ROIC.
- Consensus as the base case: `GetAnalystEstimates` for revenue and EPS for the next fiscal years; `GetGuidance` for management's range.
- Net debt and claims: `GetDebtProfile` for debt by instrument, `GetFinancialStatement` (`balance`) for cash, minorities and preferred.
- History of multiples: `GetValuationMultiplesHistory`. Peers: one `ScreenStocks` call with peer `tickers` and `columns: pe, evebitda, evrevenue, ps, fcfyield, revenuegrowth, operatingmargin, roic` (see [peer comparison](peer-comparison.md) for choosing peers).
- Dividends: `GetDividendHistory` and `dividendyield, dividendgrowth, payoutratio` from the screener.

## Model

- Keep reported history, derived values and assumptions in separate blocks.
- State the cash-flow definition. Unlevered free cash flow is discounted at a cost of capital and bridged through net debt; levered free cash flow at a cost of equity. Never mix them.
- Treat stock-based compensation as a cost (or count the dilution); say which.
- Show the discount rate and terminal assumptions as inputs, with a sensitivity table on the two that move the answer most.
- Multiples: compare like periods and accounting; use the peer median and range, never one outlier. A withheld multiple stays withheld.
- Reverse DCF: put the implied growth next to the company's record and consensus. That comparison is the answer.

## Output

Lead with the range or the implied expectation ("the price assumes about 14% annual revenue growth for ten years at today's margins, against 9% over the last five and 11% consensus for the next two"), then the assumptions table, the sensitivity table and the sources. No price target of your own presented as a recommendation: present values as the output of stated assumptions.

**Card:** none; the figures feed a model. If the question is the multiple's own history, `ShowValuationHistory` ([valuation history](valuation-history.md)).
