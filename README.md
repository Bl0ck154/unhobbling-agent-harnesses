# Unhobbling Agent Harnesses — for any LLM

Provider-neutral prompt audit and harness audit for AI agents. Inspired by Anthropic's December 8, 2026 guide [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/), adapted for projects that use Claude, GPT, Gemini, DeepSeek, Qwen, GLM, open-weight models, or mixed-model routing.

Remove outdated instructions and unnecessary agent orchestration where evidence supports it. Keep the structure that protects correctness, security and reliable execution.

## Install

One [Agent Skills](https://agentskills.io/) skill, two audit modes. No runtime, SDK, API key or additional service is required by the skill itself.

With the [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add zabillia/unhobbling-agent-harnesses
```

Or copy `skills/unhobbling-agent-harnesses/` into your client's supported skills directory. Clients without native skill discovery can read SKILL.md and its linked audit files directly.

## Use

In Claude Code, Codex, Gemini CLI, Cursor, Antigravity, or another coding agent with access to your project, ask:

```text
Use unhobbling-agent-harnesses to run both audits on this repository.
Identify the actual production models and fallbacks.
Report findings, proposed edits, and verification steps. Do not edit yet.
```

Choose **prompt audit** for system prompts, AGENTS.md, CLAUDE.md, skills, tool descriptions and request construction. Choose **harness audit** for execution loops, routing, tool use, subagents, retries, validation, context and resource limits.

The auditing model and the model running the application can differ. Recommendations depend on the application's actual models, including fallback routes. Evidence from a frontier Claude model alone is not evidence that the same change works on a small open-weight model.

## What it checks

| Prompt audit | Harness audit |
| --- | --- |
| Repetition, conflicting or outdated instructions | Redundant intermediate reviewers and forced delegation |
| Over-prescribed reasoning and incident-specific patches | Fixed workflows and overlapping tool interfaces |
| Stale model assumptions and tool contracts | Artificial stop conditions, retries and recovery |
| Format scaffolds and context overhead | Hidden budgets, context handling, caching and silent failures |

Each finding names the affected file, target model or route, evidence, proposed action, risk and verification. An audit can return no findings. Changes are hypotheses until tested on representative tasks.

## Why this exists

Anthropic's experiments illustrate how structure tuned to an earlier model can become counterproductive. The results are specific to their tested models and benchmark. This project carries over the audit methodology, not a promise of equivalent savings for other models.

It distinguishes redundant model-quality checks from hard guarantees such as authorization, payment idempotency, external API contracts and delivery verification. Do not remove the latter to save tokens.

## Status and provenance

Initial release: December 9, 2026. Portable Markdown instructions; cross-client installation and cross-model audit quality have not yet been benchmarked. Client support and model capabilities vary.

An independent adaptation, not an official Anthropic project. See [NOTICE](NOTICE) for upstream sources and license. Contributions with reproducible before/after evaluations are welcome.

Apache-2.0.
