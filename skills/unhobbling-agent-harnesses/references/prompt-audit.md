# Prompt audit

Modified, provider-neutral adaptation of Anthropic's prompt-audit. See NOTICE.

Inspect the assembled prompts and their sources: system/developer messages, rules, skills, examples, tool schemas/descriptions, dynamic context, request settings and model-specific adapters. Check precedence and what each model actually receives, not just individual templates.

| Candidate | What to investigate |
| --- | --- |
| Repeated emphasis and generic caution | Repeated instructions or escalating typography may bias effort or tool usage. Keep the actual requirement and explain its purpose. |
| Scripted reasoning and mandatory planning | Replace prescribed internal reasoning with outcomes and observable criteria if the target handles planning reliably. Use supported model controls when useful; do not request private reasoning. |
| Rigid sequences for semantic work | Let the model choose a method when order does not matter. Keep ordering for dependencies, transactions and external contracts. |
| Incident-specific patches and stale workarounds | Trace why the instruction exists. Fix missing context or root causes; consolidate special cases into a general rule and test the original failure. |
| Conflicts and duplication | Verify current code and instructions; retain one authoritative statement without dropping precedence or domain rules. |
| Overfitted examples and verbose skills | Keep examples that improve difficult judgments or exact formats; remove or diversify those that demonstrably bias unrelated tasks. Load reference material when relevant. |
| Misleading tool descriptions | Match real arguments, semantics, side effects, errors and when to use the tool. Remove duplicated behavioral steering and misleading promises. |
| Structured output workarounds | Check native schemas, tool calling and validation on the actual model/provider. Remove parsing or forcing workarounds only when equivalent behavior is proven. |
| Stale configuration | Confirm supported parameters, context sizes, reasoning controls, output limits, tool formats and capabilities using current target documentation. Tune using actual measurements. |
| Unnecessary context or reminders | Trace repeated data, schema overhead and reminders. Reduce duplication without losing task evidence, instructions needed after compaction, or context required by a weaker route. |

Additional candidates: generic verification rituals, mandatory delegation, unnecessary tool-use suppression, false resource countdowns, stale progress/format restrictions, and role or evaluation language that substitutes for actual requirements. Check missing or contradictory context against code. Do not shorten instructions merely because they are long; a deliberate recap, precise domain facts, and a required format example may be useful. When the deployed model needs different guidance, adding a concise instruction can be the correct fix.

A word such as MUST is not a defect by itself. A necessary restriction, domain fact, calibrated example, required output shape, visual observation or verified compatibility workaround can be load-bearing. Never infer that the removal of one instruction is safe simply because it worked on a different model.

For each proposed edit, show what changes in the assembled request and what observable result will establish that the revised prompt still works.
