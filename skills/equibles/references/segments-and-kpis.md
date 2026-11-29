# Segments and KPIs

Read [the Equibles MCP contract](mcp-contract.md). Explain what drives the business, using only what the company itself reports; never rebuild segment tables from consolidated statements.

## Fetch

1. `GetRevenueBreakdown` (annual, `maxYears` up to 12): revenue by business segment, geography and product, plus segment operating income where the company tags it. One table per axis the company reports.
2. `GetCompanyKpis` with no `metric`: every company-stated KPI with its latest reading, source quote and like-for-like change. Then call it again with each `metric` label you need, for that KPI's full history. Pick the two to four that move the stock (backlog and deliveries for an aircraft maker, comparable sales for a retailer, net revenue retention for software, subscribers for media).
3. Quarterly segment movement, when asked: the KPI histories are quarterly where the company reports quarterly; the latest `GetEarningsBrief` says which segment moved and why.

## Read

- Keep each axis separate. Segment, geography and product tables can each sum to revenue; never add across axes.
- Watch for eliminations and "corporate and other" lines; don't drop them when checking that segments sum to the total.
- A segment renamed or resegmented breaks the series. Say where the definition changed instead of splicing.
- KPIs keep the company's own scale and currency. Year-over-year changes are only exact when the tool marks them comparable.
- Segment margins exist only where segment operating income is reported; never allocate corporate costs yourself without saying so.

## Output

Explain the drivers first in two or three sentences, then a table per axis (latest year and the trend), the mix shift, segment growth and margins where reported, and the KPI trends with their source quotes. Note discontinued or redefined segments.

**Card (when asked, or unasked only after a bracketed Show line):** none of its own. If the user wants one line charted across years, `ShowFinancialMetric` for that consolidated line.
