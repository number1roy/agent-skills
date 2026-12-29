# Advisory review score

Score after both passes when requested. A standing user instruction to score
vLLM-Omni pre-submission reviews counts as a request in that scope. Compute
the score in the host. Use the same pinned evidence and
give each gap a single primary dimension. Decide applicability from the scope,
claims and governing requirements before examining the available artifacts.
Apply the [diff boundary](../SKILL.md#limit-findings-to-the-diff) to every
dimension. Deduct only for the impact introduced or worsened by the change.

| Dimension | Weight | Assess |
| --- | ---: | --- |
| Scope and intent | 15 | Fit to the accepted goal, boundaries and affected entry points. |
| Correctness and safety | 25 | Reachable behavior, compatibility, resource ownership and failure handling. |
| Validation | 20 | Coverage of changed paths by relevant tests, CI and runtime checks. |
| Claim evidence | 30 | Actual outputs and comparable raw records supporting applicable claims. |
| Simplicity | 10 | Necessity, reuse and [redundancy checks](change-checks.md#simplicity-checks) for validation, code, branches, tests and comments. |

## Allocate each deduction once

Use the final reconciled issues. For each root cause record one primary
dimension, supporting fact and impact. Apply an explicit project scoring
override first and cite it. Otherwise the following allocation takes precedence
over generic rating descriptions, including the claim scale.

1. Proven wrong supported behavior, including an ignored switch or measured
   regression violating a contract, belongs to Correctness.
2. An independently weak test, CI selection or validation method belongs to
   Validation. A passing test that could never fail needs its own proof.
3. Unsupported, overstated or contradicted claims about otherwise conforming
   behavior, missing required measurements or invalid run attribution belong
   to Claim evidence. Assess evidence quality independently of whether a
   well-documented result was favorable.
4. Misaligned scope belongs to Scope and intent. Avoidable complexity belongs
   to Simplicity. Never repeat a behavior deduction under these headings.

Would the second gap remain after fixing the first? Require distinct evidence
and a separate remedy before charging both. A reliable test exposing the only
promised switch as entirely ineffective yields 3,0,3,3,3 (75/100) when all
five apply and everything else is satisfied. State the promise failed and
hold for correction. Evidence 3 reflects trustworthy measurement only.
Include live duplicates once. Exclude withdrawn nonbinding claims. Mark
unknowns unresolved. Require Scope and at least one substantive dimension for a total. Explain each
other N/A by scope. No scorable change means no total.

Rate each applicable dimension from 0 to 3. Use 3 for matching evidence across
the applicable checks, 2 for a bounded gap, 1 for a material gap with some
support, and 0 for no usable evidence or a confirmed material contract violation.
Use `N/A` only for a dimension outside the scope. An in-scope, unassessed
dimension stays unresolved.

For Claim evidence use the [claim-specific minimum](claim-evidence.md)
and [coverage states](semantic-coverage.md#evidence-coverage). Apply an explicit
governing scoring override first and cite it. Otherwise use the following scale.

| Rating | Decision across active claims |
| --- | --- |
| 3 | All applicable claims adequately evidenced after allocation, including reliable evidence of a failure charged to Correctness. |
| 2 | Core claims established, bounded gap in a secondary in-scope result or method. |
| 1 | Material core support is incomplete, with some usable support. |
| 0 | No usable core support after checking the supplied evidence, or the central claim is disproved with no corresponding correctness deduction. |

A missing optional comparison costs nothing. A known wrong-run artifact cannot
support that claim. Assess remaining evidence. Withhold a rating when reviewer
access, truncation, budget or ambiguous identity could change it. Never average
away an explicit hard acceptance failure. Give a confirmed defect one primary
deduction even when it also contradicts a claim.

* If the applicable repository policy zeroes Simplicity for added or rewritten
  explanatory comments, apply **0/3** to that dimension and cite the rule.
  Honor its scope and exemptions, such as license headers, shebangs, tool
  directives and required docstrings. Otherwise use the same simplicity checks
  as the unscored review.

Compute `100 × sum(weight × rating) / (3 × sum(applicable weights))` and
round once to the nearest integer, with halves up. For example, if all other
ratings are 3, a confirmed 0/3 for claim evidence yields **70/100**. A docs-only
change with no applicable claim and the same remaining ratings yields **100/100**
over 70 applicable weight points.

For reproducible arithmetic, use `python3 scripts/score.py 3 3 2 NA 3` from the skill directory in table order (NA or N/A for outside scope, ? for unknown, --partial or --stale to withhold). Quote ? in a shell. The helper withholds totals without both scope and a substantive rating and checks syntax. The reviewer must justify other exclusions and assign deductions before running it.

Withhold the total for a partial review, stale snapshot, or when any applicable dimension is
unassessed, or a material part of the diff could not be reviewed. Name the gap
and report supported ratings. Otherwise report the reviewed base/head (or local
snapshot), total, applicable weight, each rating with its evidence source and the
highest-priority remaining action. Keep repository review and campaign verdicts
independent of the numeric score.
