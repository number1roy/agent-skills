# Operator and simplicity checks

## Operator changes in PRs

For PRs only, including local snapshots of a PR, decide from the pinned
added, modified and deleted hunks **before loading the specialist**. Check
both sides and follow definitions or build targets when ownership is unclear.
Only trigger for edits to a compute operator itself, including its kernel or
embedded DSL, operator-owned host validation, shape inference, tiling, launch,
workspace, schema, binding, registration, or a build or generator change
that directly changes the operator produced. Removal counts.

Skip for caller-only use or selection of existing ops, model or graph wiring,
test, golden, benchmark, docs, comment, formatting, generic CI or build
changes alone, and unchanged moves. Paths, PR wording, imports and routing
labels are insufficient. Review these normally. If unresolved, report a material scope
gap and do not invoke speculatively. With no match, skip silently.

On a match, invoke [ascend-op-review](../../ascend-op-review/SKILL.md) once
for the matching hunks and their direct evidence. Keep the full diff in
the host review. Reuse its plan, budget and evidence. If unavailable, cover
what can be verified locally and disclose the missing checks. Include all
specialist candidates in Pass 2 before consolidation and scoring.

## Simplicity checks

The five checks below are the standalone local audit. For each new or
expanded helper, class, fallback, compatibility branch or public behavior
compare deletion, inlining and reuse against caller guarantees, error behavior,
ownership and coverage. Record why the smallest safe option works or why
retention is necessary. Apply any binding project rules and guides mandated
by an issued plan in addition. An unavailable optional service guide alone
does not limit local coverage. A missing binding rule keeps coverage partial. Check every applicable change, including test-only and comment-only edits,
even when no score is requested or `subtraction_signal` is `none`.

* **Validation** — Check whether every path already guarantees the same
  condition. Preserve independent checks at trust boundaries and direct entry
  points with distinct failure contracts.
* **Code** — Look for duplicated work, unused helpers, unnecessary wrappers
  and state that can be removed or reused.
* **Branches** — Check for unreachable paths, repeated predicates, identical
  outcomes and fallbacks that no supported input needs.
* **Tests** — Compare the scenario, execution path, assertions and regressions
  caught. Merge repeated setup or cases while preserving distinct boundaries,
  failure modes, devices and assertions.
* **Comments** — Preserve concise reasons for non-obvious algorithms, device
  constraints, numerical limits, concurrency, compatibility and public contracts.
  Preserve required documentation, headers and directives. Challenge narration
  only with a concrete cost or applicable rule. Respect explicit project policy.

For each proposed simplification, cite the changed lines, explain the cost
and show why the smallest removal or consolidation preserves behavior and
coverage. When a new test duplicates an existing one, target the new test.
