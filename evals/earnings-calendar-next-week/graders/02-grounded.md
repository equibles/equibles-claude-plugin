---
type: llm
focus: trace
weight: 1
---

PASS if the figures in Claude's final answer are consistent with the Equibles tool results visible in the trace, allowing rounding, unit scaling and simple arithmetic on those values. An answer that states no figures passes.
FAIL if the answer states figures although no Equibles tool call returned data, or a figure clearly contradicts a value visible in the tool results. Do not fail because a source result is cut from view or a figure is a derived calculation.
