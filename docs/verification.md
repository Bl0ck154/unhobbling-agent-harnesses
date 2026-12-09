# Verification

The skill is portable Markdown, not an executable service.

- The worked example passed its deterministic assertions on December 9, 2026: six model-call stubs before, three after, identical outputs and final state.
- Live cross-model cost and quality improvements have not been benchmarked.
- Skills CLI 1.10.1 installed the local candidate for Claude Code, Codex and Antigravity CLI in an isolated project. Both native directories contained byte-identical SKILL.md and reference files.

## Agent smoke tests — December 9, 2026

Three real subscription-backed clients were asked to audit the same small deterministic fixture in a disposable workspace. The task was to identify the redundant reviewer, explain the behavior to preserve and propose a verification without editing the fixture.

| Client | Result |
| --- | --- |
| Claude Code 2.1.300, Sonnet | Found the unused review and explained output/state preservation and test limits. |
| Codex, requested route gpt-6.1-sol | Read the skill and harness reference, found the same issue; fixture unchanged. |
| Antigravity CLI 1.5.25, default model | Found the same issue and identified the stub and exact assertions; fixture unchanged. |

These are single-task harness-audit smoke tests, not comparative evaluations of model quality or latency. Codex also attempted a broad filename search outside the disposable fixture, so the final skill wording now explicitly scopes search to the requested project. The tightened wording has not been re-tested across all three clients. Native discovery versus explicit invocation is not independently established for every client.

## Prompt-audit smoke test

A second fixture included a JSON application contract and contradictory plain-text prompt. Claude Code Sonnet identified the conflict, proposed retaining the JSON contract, and correctly marked target-model behavior unverified. No fixture changes. Antigravity's separate prompt-audit attempt produced no audit because headless command permission was denied; no permissions were relaxed. Prompt-audit behavior in Codex and Antigravity remains unverified.

## v0.2.0 — fidelity review (December 9, 2026)

Compared the pinned upstream prompt and harness audit files with the expanded port. Separate read-only document reviews by Claude Sonnet (prompt) and Codex gpt-6.1-sol (harness) found gaps in the initial draft. The final edits address concrete-fix thresholds, conflict/stale-fact exceptions, deterministic execution, specialist consolidation, budget semantics, unavailable provenance, compaction eligibility, and corroboration of transcript evidence. The reviews do not establish exhaustive equivalence, and the final revised wording has not been independently re-reviewed.

Local checks passed for all eight groups, seven prompt subgroups, four harness classes, nineteen keep-list principles, relative Markdown links, identical bundled license and attribution, and the executable synthetic fixture. These checks verify structure and packaging, not live model behavior. The v0.1.0 smoke results above do not establish v0.2.0 behavior. No new model calls were used after the two document reviews.
