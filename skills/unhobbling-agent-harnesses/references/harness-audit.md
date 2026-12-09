# Harness audit

Modified, provider-neutral adaptation of Anthropic's harness-audit. See NOTICE.

Map the execution loop from admission to completion and recovery. Inspect actual tool calls, model routing, validation, state, retries, concurrency and resource limits. Use representative traces when available.

| Candidate | What to investigate |
| --- | --- |
| Repeated verification or intermediate reviewers | Measure the added calls and defects caught. Prefer clear completion criteria and targeted verification where redundant quality reviews add no value. Preserve independent checks that catch consequential errors, including visual QA where needed. |
| Mandatory delegation | Identify duplicated context, repeated lookups and unnecessary handoffs. Allow delegation where it improves parallelism, specialization or context isolation. Keep actual isolation boundaries. |
| Fixed workflow for open-ended judgment | Distinguish dependencies and invariants from prescribed solution steps. Let models make semantic decisions from relevant evidence; keep deterministic mechanics in code. |
| Narrow and overlapping tools | Consolidate duplicate functionality. Offer expressive interfaces within existing permission boundaries; retain narrow tools where they enforce real contracts or improve measured reliability. |
| Artificial blockers | Trace terminal conditions, arbitrary thresholds, generic counters, forced classifications and approval stops. Identify the requirement each enforces and replace unnecessary stops with existing repair/recovery paths. |
| Retries and fallbacks | Separate transient infrastructure failure, invalid response, failed task output and legitimate policy denial. Use existing bounded retries, preserve state and recover existing paid artifacts before repeating side effects. Escalate unresolved work with evidence. |
| Resource distortion | Inspect real time, token and spend budgets, provider limits and timeouts. Avoid invented limits or hidden truncation; calibrate limits by task and model, and make genuine resource state available where helpful. |
| Context and caching | Check context truncation, compaction, history validity, schema loading and cache invalidation. Respect each provider's continuation protocol; do not reuse incompatible model-specific state. |
| Missing observability and misleading results | Return actionable failures rather than success-shaped errors. Record enough evidence to distinguish timeout, rate limit, denial, invalid output and completion. Use existing reporting or handoff channels. |
| Long-running work and restarts | Verify that completion signals actually reach the consumer, that polling is useful, and that restarts resume safely without duplicated payments, publication or lost results. |

Also inspect forced plan/read-before-edit gates, context resets and rigid sprint cycles, duplicated extraction after a decision, unnecessary preloading, and repeated diagnostic text. Preserve tool preconditions that actually enforce permissions or prevent data loss. Verify that empty final responses do not silently count as completion. Make error and denial messages describe the actual constraint and permitted recovery. Where the agent cannot complete a task, use the existing escalation path; expose real elapsed time or budget when useful, without inventing countdowns.

For model-specific settings (reasoning depth, sampling, output limit and compaction), verify accepted values and measure changes on the target. Retain the mechanism where needed. Keep actual completion checks and controls with demonstrated current benefit.

Prefer reducing repeated model calls, redundant orchestration and overlapping responsibilities to adding another layer. Do not replace required authorization, security, financial or data-integrity checks with model judgment. Do not remove actual visual evidence from image-dependent decisions. Do not invent retry counts, new approval gates or feature flags; justify any necessary new mechanism using the concrete failure.

If the audit identifies a real security or correctness gap, repair it through an existing structural boundary where possible. If a limit is necessary, distinguish the hard backstop from ordinary task completion and measure its effect on each affected route.
