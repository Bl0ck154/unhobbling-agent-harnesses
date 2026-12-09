# Verification — shared by prompt and harness audit

Modified provider-neutral adaptation of upstream Step 7 in both audits. See bundled NOTICE.

Audit findings do not establish measured improvements. Provide the verification plan with the report, including anticipated cost and any unavailable evidence. Execute verification only within the user's authorization and budget.

- Probe behavior, not the model's claims about its behavior. Use existing evals or a minimal representative scratch fixture for spot checks.
- For a measured change, choose real full-length tasks (upstream suggests 20–30 as a starting sample, not a mandatory threshold), plus hard tasks the current system fails. Measure baseline variance with repeated runs when needed.
- Hold tasks, versions, reasoning settings and environment constant except the variable being tested. Test every affected production route and fallback, in a comparable time window.
- Test one finding at a time; measure inseparable edits together. Strengthen the eval first: for a removed check, add the original failure, edge cases and tasks on which a shortcut would fail. Inspect how the candidate succeeded.
- Measure task completion, quality and actual side effects, cost per completed task including every subagent and retry, tokens, latency, turns, capped, empty, timed-out and truncated runs as applicable. A cheap incomplete run is not a completed task. Keep hard budget violations separate.
- A small sample may expose cost savings but miss quality regressions. Lifting a limit can improve quality at higher cost; report both. Change held-fixed test data or grading conditions to check whether a reported gain is robust.
- If a change regresses, inspect sanitized failure traces and the evaluation itself. Restore the requirement in the simplest effective form if the regression is real.
- Before deleting instructions or interfaces, check out-of-band dependencies such as callers, tests, graders and log parsers. If wider consumers are outside scope, flag that dependency rather than assuming it does not exist.
- Re-audit when target models, prompts, tools or harness behavior change; remeasure model-dependent settings. Do not claim a cross-model improvement from one route or one smoke test.

Use the project's existing safe rollout and recovery mechanisms when appropriate; do not require a new shadow system, feature flag or expensive evaluation by default. Report the baseline, candidate, observed results and residual uncertainty.
