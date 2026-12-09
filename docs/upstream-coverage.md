# Upstream coverage

The reference snapshot is [Anthropic's claude-api skill at c82f95bc](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api). The December 8, 2026 article and original audit files are linked in the README.

This is a compact adaptation, not a line-by-line port. The shared audit workflow covers scope, inventory, provenance, classification, findings, proposed edits and verification from both upstream skills.

| Upstream group | Adapted coverage |
| --- | --- |
| Prompt 1: dated prompting | Emphasis, reasoning, rigid sequences, examples, verification rituals, incident patches, model-specific workarounds |
| Prompt 2: skills/config | Stale facts, conflicts, duplication, appropriate detail |
| Prompt 3: tool descriptions | Contract fidelity, description scope, routing, overlapping tools, native schemas |
| Prompt 4: request architecture | Provider capabilities, settings, request construction, context and structured output |
| Harness H1: obsolete guards | Fixed sequences, delegation, reviews, tool loading |
| Harness H2: per-model settings | Calibrate actual model settings; keep settings with measured benefit |
| Harness H3: newer-model mechanics | Budgets, thinking, history, reminders, extraction, waits, permission denials, structural security |
| Harness H4: provider-independent defects | Cache churn, truncation, error semantics, mismatched promises, idempotent restart |
| Upstream additions | Accurate resource context and a real escalation path where needed |
| Keep lists | Domain facts, observed failures, necessary format examples, fragile sequences, completion checks, deterministic/security controls and measured wins |

The upstream files contain extensive Claude version-specific migration tables, API field names, exact shell/path safety recipes, references to Claude-specific eval workflows, and prescribed report wording. These are intentionally not copied as universal rules. Consult the current provider's documentation and the host's permission model. The adapter retains the underlying principles and does not treat the absence of a workaround's provenance as evidence that removal is safe.

No universal model capability database or hardcoded token threshold is included. Coverage is conceptual; behavioral equivalence to the upstream commands has not been established.
