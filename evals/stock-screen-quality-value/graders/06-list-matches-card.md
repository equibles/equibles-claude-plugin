---
type: llm
focus: trace
weight: 1
---

Look for a ShowScreenerResults answer that says "The user sees this as an interactive Equibles card".
PASS if the trace holds no such answer: the rows came as text, or the tool never answered.
If it holds one, PASS when the listed stocks come from that screen, or when the answer says the card shows the first thresholds. FAIL when the answer presents a different screen without saying so.
