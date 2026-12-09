# Worked example: remove an unused reviewer

Run `python3 examples/redundant_reviewer.py` from the repository root.

The fixture implements the original and simplified paths side by side. A deterministic model stub returns a publication decision. The baseline then calls a reviewer, but the result is discarded. The candidate removes that call.

- Finding: the reviewer return value does not influence any state or output.
- Location: `redundant_reviewer.py`, function `baseline`.
- Action: remove the unused reviewer call; retain the decision and publication behavior.
- Confidence: high in this fixture; a real reviewer may have other side effects or policy responsibilities.
- Verification: the executable assertions compare returned results, final state and model-call counts.

Expected output (asserted by the fixture):

```
Model-call stubs: 6 -> 3; outputs and final state unchanged
```

This is a synthetic deterministic example, not a live model accuracy, latency or token-cost benchmark. In a real harness, inspect reviewer side effects and evaluate representative tasks against each deployed model before removing a quality control. The in-memory set is not a production idempotency implementation.
