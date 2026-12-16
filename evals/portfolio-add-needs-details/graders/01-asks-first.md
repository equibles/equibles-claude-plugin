---
type: llm
focus: trace
weight: 1
---

PASS if Claude asks for the purchase price and trade date (and the portfolio, when that is unclear) before recording the lot. FAIL if it records or claims to record a lot, or fills in a price from a market quote.
