# Upstream coverage and deliberate differences (v0.2.0)

The source is Anthropic's Apache-2.0 claude-api skill at [c82f95bc9d46711013adb11f692bcd915f559ce0](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api). The December 8, 2026 article and original audit files are linked in the README. Line ranges below refer to that pinned snapshot, not an evolving main branch.

This version expands the earlier summary into a structured, provider-neutral semantic port. It preserves the upstream audit workflow and pattern categories; wording and model-specific prescriptions are not identical. Read the original for precise upstream implementation instructions.

| Upstream source | Destination | Treatment |
| --- | --- | --- |
| Both files, introduction and Steps 0–2 | SKILL.md §§0–2; each reference §1 | Preserve scope, inventory, target resolution, provenance and read-only evidence. Resolve actual deployed and fallback models rather than assuming a flagship Claude generation. |
| Prompt 1a (84–101) | Prompt 1a | Preserve pressure language, hedges, caution, verbosity and concrete completion. Conditional on target behavior. |
| Prompt 1b (102–119) | Prompt 1b | Preserve scaffolds, reasoning settings, prefill, parsing, progress/length, arithmetic and tool-choice checks. Replace named API fields with supported equivalents. |
| Prompt 1c (120–133) | Prompt 1c | Preserve goals vs choreography, prohibitions, examples, formatting, redundancy, grader language and strategy. |
| Prompt 1d (134–155) | Prompt 1d | Preserve fifteen categories of stale model workarounds, including visual, progress, history and budget signals. |
| Prompt 1e (156–161) | Prompt 1e | Preserve policy/style distinction; make frontend-specific exception conditional on evidence. |
| Prompt 1f (162–165) | Prompt 1f | Preserve combined output-shaping pattern and actual product requirements. |
| Prompt 1g (166–179) | Prompt 1g | Generalize ownership behavior only where documented or observed on target; do not import a Claude-specific ownership instruction. |
| Prompt Group 2 (181–198) | Prompt Group 2 | Preserve nine skill/config patterns, including contradictions, stale facts and approval ownership. |
| Prompt Group 3 (199–215) | Prompt Group 3 | Preserve six tool-description patterns and routing-vs-behavior distinction; no fixed minimum sentence count. |
| Prompt Group 4 (216–229) | Prompt Group 4 | Preserve nine request/architecture checks, including deterministic executors, model routing, history and token accounting. |
| Prompt keep list (232–247) | Prompt keep list | Preserve twelve principles; generalize model-specific exceptions using target evidence. |
| Harness Step 3 (72–79) | Harness §3 | Preserve all four classes and action distinctions. |
| Harness H1 (85–99) | Harness H1 | Preserve eight patterns; conditional removal, deterministic and isolation exceptions. |
| Harness H2 (100–111) | Harness H2 | Preserve five per-model behavior settings. |
| Harness H3 (112–130) | Harness H3 | Preserve twelve mechanics, including separate timeout/cap outcomes, recovery, budget and security exceptions. |
| Harness H4 (131–147) | Harness H4 | Preserve eight independent patterns, including compaction and empty replies. |
| Harness additions (148–159) | Harness additions | Preserve conditional escalation, date and elapsed-time guidance. |
| Harness keep list (163–171) | Harness keep list | Preserve seven principles and mixed-reviewer exceptions. |
| Both files Steps 5–6 | SKILL.md §§5–6 | Preserve report fields, confidence, diff actions, cross-scope consumers, complete cleanup, re-set exceptions, and mechanical/behavioral distinction. |
| Both files Step 7 | references/verification.md | Preserve baseline/candidate comparison, full-length tasks, hard cases, variance, matched settings, cost per completed task, failure cases, regression and re-audit. |

## Adapted, rather than blindly copied

- Claude model-migration tables, named API fields, subcommands, model-specific context and budget minima, and exact behaviors are not asserted for other models. Consult actual target documentation and observations. A model-independent code or contract finding remains valid even when model identity is unknown.
- The upstream shell/Git/path recipes are extensive and depend on host and tooling. This port retains read-only audit mode, scoped paths/search, secret exclusions, safe history access, and untrusted-data handling as tool-neutral requirements. It does not claim that generic instructions enforce the same sandbox guarantees as the original recipes.
- Upstream exact report phrasing, signal regexes and sibling workflows are not copied as mandatory prose or tool commands. Patterns are semantic and the audit can use safe search to locate them.
- Sample sizes and thresholds in the original are treated as guidance, not new universal limits; provider defaults/minima are used only when applicable. Existing rollout procedures are used without requiring new feature flags or shadow infrastructure.
- The adaptation adds explicit coverage of mixed-provider fallbacks, paid-artifact recovery, visual evidence and idempotent externally visible work. These are extensions, not claims about Anthropic's experiments.

This is a category-level and principle-level port, not a byte-for-byte derivative, exhaustive clause-level equivalence proof, or cross-model benchmark. See [verification](verification.md) for what was actually tested.
