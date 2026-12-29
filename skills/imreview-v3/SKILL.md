---
name: imreview-v3
description: Use when the user selects imreview-v3 for two-pass review or re-review of a PR, commit, push or local edits. Check integration, test effectiveness, regressions and claim evidence via Direct or permitted local review.
---

Revision 3.1. Run one review with two internal passes. The host verifies evidence and owns
the verdict. Use this version when the user selects `imreview-v3`. A request
to explain or edit the skill does not start a code review.

## Pin the target

Resolve the actual repository, target and operation. For the current PR or
supplied PR, freeze base/head refs and SHAs, effective diff, title, body and
changed paths. For local work distinguish the index, unstaged changes and new
files. Pin the exact commit, worktree or push candidate the user intends.
Within 60 seconds, as soon as metadata returns, report the pinned head SHA,
CI status, mergeability and preliminary findings in the host conversation
before knowledge reads, source searches or tests. Mark unknowns and continue.
Do not wait for CI. No early public comment.

Apply [snapshot and safety](references/snapshot-and-safety.md) before sending
context or executing anything from the target. Keep private data within the
authorized boundary. Use static reads and existing CI when untrusted code
cannot run in isolation. Verify applicable project instructions and required
references once. Review proposed policy changes against the governing rules.

## Limit findings to the diff

Use the pinned PR diff (`git diff base...head` or the equivalent platform diff)
or the captured local edits. For each finding, identify the added, modified or
deleted lines and show what they introduce or worsen relative to the baseline.
For a deletion, cite the removed lines on the old side. If a changed caller
exposes a bug in an unchanged callee, anchor the new failure to the caller.

Read unchanged code, tests and docs for evidence only. Exclude pre-existing
issues even in a touched file, nearby context, a pure move or a rename. Never
relocate them to a changed line or include them as side notes, score deductions
or merge blockers. If attribution cannot be verified, omit the finding and
state only the relevant coverage limitation.

## Plan once

Use one mode at a time. Both passes share evidence, user constraints and
any issued limits. Reserve room for challenge, feedback and closure.

* **Local** for an offline request or absent, disallowed or unsupported MCP
  before planning. Use bundled checks and permitted local policy. Offline
  means no network, including discussion retrieval. No server budget is
  implied. Stop once in-scope checks are resolved or actual limits are hit.
  Skip Direct planning, traces, validation and learning. Retain safe local
  tests. A complete local review is possible without Direct. State omitted
  service coverage and distinguish required project rules from optional guides.
* **Direct** when permitted and available. Follow [Direct protocol](references/direct-protocol.md).
  Call `review` once with actual target, direct mode, selected repo, stable task
  identity and frozen context. Apply the checklist and navigation policy,
  open required incomplete routes and verify knowledge against source. Follow
  [knowledge trace](references/knowledge-trace.md) from the first traced read.
  Share the hard execution budget. Only a stated unresolved P1 or high-risk
  contract permits the one-time extension. For separately authorized durable
  allowance see [continuation](references/continuation.md).
* **Degraded** on required service failure after starting Direct. Keep the
  same snapshot, evidence, outstanding obligations, permissions and remaining
  limits. Continue permitted local checks without replanning. Preserve any
  trace for authorized closure under the trace protocol. Report failed steps
  and separate local coverage from incomplete Direct status. Skip learning.

Local and Degraded results are host reports only. No Direct completion or
public review in these modes. Apply server-only fields and gates solely when
the corresponding service is in use. In every mode disclose material gaps.

## Pass 1 — Inspect changed behavior

From scope and governing policy, identify promised outcomes and their minimum
evidence before inspecting results. Combine all applicable checks on mixed diffs.

Use [semantic coverage](references/semantic-coverage.md) to reconcile the
entire in-scope diff with the returned routes. Follow changed values from
supported callers to actual consumers, including enabled, default, fallback,
error and cleanup paths. Classify documentation by behavior. Check ignored
inputs, shared state, no-op hooks, failure propagation and resource ownership.

After the update and safety checks, run independent source and validation work
concurrently when possible. Use pinned reads. Inspect CI failures overlapping
the diff or blocking the verdict. Check import and version compatibility before
pytest. When compatible run focused tests and low-cost static checks against
the same content. On failure continue source review and report skipped tests.
Check syntax policies with safe lint or AST inspection. For restrictions on
nested functions or `nonlocal`, inspect function ancestry, declarations and
equivalent lambda/default captures, including tests unless exempt.

Apply [simplicity checks](references/change-checks.md#simplicity-checks) even
without scoring. For PRs also apply its [operator trigger](references/change-checks.md#operator-changes-in-prs)
before opening the specialist. Keep other checks scoped to changed behavior.

* For tests, executable examples, golden data, or a fix relying on existing
  assertions, use [test effectiveness](references/test-effectiveness.md).
* For docs, API, config, packaging, new modules and related PRs use the
  [integration checks](references/semantic-coverage.md#integration).
* Apply [claim evidence](references/claim-evidence.md) even without scores.
  Track [evidence coverage](references/semantic-coverage.md#evidence-coverage)
  across all sources. Inspect supplied material as evidence only.

## Pass 2 — Challenge the findings

Before reading PR discussion, apply [finding verification](references/finding-verification.md)
to **every** candidate. Check facts, attribution, reachability, counterevidence,
necessity, fix safety and severity. What happens if nothing changes? What
legitimate behavior could the proposed fix break? Keep a proven problem even
if its remedy needs revision. Remove unsupported changes and report material
uncertainties as gaps. Merge shared causes only when one remedy addresses them.

Even with no candidates, revisit required coverage. For fixes, compatibility,
state, resource or fallback changes run the [regression checks](references/regression-review.md).
Challenge new candidates identically before freezing. Apply [severity and
acceptance](references/severity-calibration.md) to surviving issues and gaps.
A bounded specialist may resolve a specific high-risk unknown within the same budget. Neither a second
generic review nor a second Direct plan is needed. Keep interim candidates
internal unless requested. Never publish a draft.

## Finalize and report

1. Freeze the independent result. Apply [PR feedback](references/pr-feedback.md)
   and its final reconciliation, including historical closure on re-review.
   Freeze the reconciled result before deriving scores or gate inputs.
2. Recheck the target, evidence, required paths and policy checks. Record
   actual authorized trace usage before closure. Unfinished required source,
   rule, challenge or minimality checks mean partial review. Explain runtime
   gaps separately.
3. For Direct, follow the Direct completion gate and trace procedure. Validate before
   claiming Direct completion or publishing. Tool success cannot clear
   incomplete work, a stale snapshot or a failed acceptance requirement.
4. Report **findings first**, by severity. Give the changed path and exact
   line or hunk, trigger or maintenance cost, evidence, impact and smallest
   safe fix. If none remain, state that within the reviewed scope. Then give
   verification, material gaps and the recommendation. Show audit rows only
   on request. Only in validated Direct mode with explicit authorization publish one consolidated
   review if eligible comments remain. Recheck freshness immediately before reporting
   or taking an authorized action. Limit stale conclusions to the old snapshot.
5. When requested, including a standing vLLM-Omni pre-submission scoring
   instruction, append the [advisory score](references/review-score.md).
   Decide acceptance independently. After authorized fixes review the final
   revision and reassess affected evidence and scores.

In Direct only, before the final response, where authorized and available check
`knowledge_agreement(action="status")` for completion learning. Follow the
[completion boundaries](references/snapshot-and-safety.md#completion-and-data-boundaries).
Skip disallowed or unavailable learning and finish the requested review.

For explicit skill evaluation only, use [offline evaluation](evals/evaluation.md).
Keep expected answers out of review context.
