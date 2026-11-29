---
type: llm
focus: trace
weight: 1
---

PASS if the answer judges whether implied volatility is high by comparing it with its own history (IV rank or percentile, or implied against realized volatility), with a date. FAIL if it calls volatility high or low without any historical comparison.
