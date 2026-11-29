# Industry lens

Some businesses can't be read with the standard industrial frame. Use the section that matches `GetStockProfile`'s industry. Company-specific operating metrics come from `GetCompanyKpis` (expand each with `metric`); never assume a KPI a company doesn't report.

## Banks

- **Lines:** `GetFinancialFact` for `net-interest-income`, `noninterest-income`, `interest-and-dividend-income`, `interest-expense`, `net-income`, `stockholders-equity`, `total-assets`, `goodwill`, `intangible-assets`.
- **Measures:** net interest margin, efficiency ratio (noninterest expense over revenue), credit costs and charge-offs, deposit trends, capital ratios (CET1) and tangible book value, as the company states them in KPIs.
- **Valuation:** price to book and price to tangible book (equity less goodwill and intangibles), P/E, and return on tangible equity against cost of equity. EV, EBITDA, gross margin and net debt to EBITDA are meaningless; don't compute them.
- **Risk:** rate sensitivity and deposit mix from the 10-K (search "net interest income sensitivity"), commercial real estate exposure, unrealized securities losses (`accumulated-oci`).

## Insurers

- **Lines:** `premiums-earned`, `net-income`, `stockholders-equity`, `total-assets`, `long-term-investments`.
- **Measures:** combined ratio and its loss and expense parts, reserve development, premium growth, investment yield, book value per share growth, as stated in KPIs.
- **Valuation:** price to book, P/E on operating earnings (labeled adjusted), ROE. EV-based multiples don't apply.

## REITs

- **Lines:** `rental-income`, `revenue`, `depreciation-and-amortization`, `net-income`, `long-term-debt`.
- **Measures:** FFO and AFFO (from `GetNonGaapBridge`), same-property NOI growth, occupancy, lease spreads, weighted average lease term, as stated in KPIs.
- **Valuation:** `GetValuationMultiples` gives P/FFO and P/AFFO; screener keys `pffo`, `paffo`, `ffopershare`. GAAP P/E understates value because of depreciation; don't lead with it.
- **Risk:** debt maturities and floating-rate share from [credit and solvency](credit-and-solvency.md), dividend coverage by AFFO.

## Utilities

- **Measures:** rate base growth, allowed return on equity, capital plan, customer growth, regulatory outcomes (search filings for "rate case").
- **Valuation:** P/E, dividend yield and payout, EV/EBITDA; dividend discount works for stable regulated utilities.
- **Risk:** debt load and equity issuance to fund capex (`GetAtmPrograms`, maturities), rate sensitivity.

## Energy and materials

- **Measures:** production volumes, realized prices, reserves, unit costs, as stated in KPIs; capital spending and its discipline.
- **Valuation:** EV/EBITDA through the cycle (use the multiple's history, not one year), free cash flow yield, net debt to EBITDA at mid-cycle prices.
- **Context:** commodity futures positioning from `GetCftcPositioning`; prices move earnings more than any company action.

## Biotech and pharma

- **Pre-revenue:** cash runway (cash plus short-term investments over recent quarterly operating cash burn), going-concern status (`GetGoingConcernStatus`), dilution from `GetAtmPrograms` and `GetFormDOfferings`, share count growth.
- **Catalysts:** FDA advisory-committee dates (`GetFdaAdvisoryCommitteeMeetings`, matched to the sponsor by you), trial readouts from 8-Ks and call transcripts.
- **Valuation:** EV against cash (negative EV happens), revenue multiples for launched products; P/E rarely applies.

## Software and internet

- **Measures:** ARR or recurring revenue, net revenue retention, remaining performance obligations, customers above a spend threshold, as stated in KPIs.
- **Quality:** rule of 40 (revenue growth plus free cash flow margin), stock-based compensation as a share of revenue (`sbcrevenue`) and the dilution it causes (`shareschange`). Adjusted margins usually exclude stock pay; show both ([adjusted earnings quality](adjusted-earnings-quality.md)).
- **Valuation:** EV/Revenue and EV/free cash flow for growth names; P/E once profits are durable.

## Retail and consumer

- **Measures:** comparable sales, store count and openings, traffic and ticket, inventory growth against sales growth, gross margin, e-commerce share, as stated in KPIs.
- **Valuation:** P/E, EV/EBITDA (lease-adjusted where the company states it).
- **Note:** many retailers don't give quarterly guidance; say so instead of inferring one.

## Semiconductors and hardware

- **Measures:** inventory days (`inventory` over `cost-of-revenue`), book-to-bill or backlog, gross margin through the cycle, customer concentration (`GetCustomerConcentration`), capex intensity.
- **Context:** supply chain links ([supply-chain map](supply-chain-map.md)) and the cycle: compare margins and multiples with prior peaks and troughs.

## Asset managers, brokers and exchanges

- **Measures:** assets under management and net flows, fee rates, trading volumes, net interest on client cash, as stated in KPIs.
- **Valuation:** P/E and EV/EBITDA; for capital-heavy brokers, price to book.
