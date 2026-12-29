# Cover changed behavior once

Use the pinned diff, applicable project rules, Direct checklist and verified
knowledge. Reuse the owner audit, ingress matrix and producer-to-consumer trace
in `general/review/guides/review-execution-contract.md` when available within
the navigation policy. Keep them internal. A short
evidence note is enough for a simple path unless a project requires a report.

## Compare routing with the diff

Compare every changed path and the behavior it touches with
`routing.scope_validation`, the owners actually in `knowledge_routes` and
any unmatched files. `ready` can accompany partial matches. Title/body can
select a single route for a change spanning multiple owners. Files absent
from the path map can still change behavior through tests, packaging or CI.
Owner hints are leads. Open only permitted, relevant pages within the budget.
Trace affected contracts in source even when a route is missing. Record which
required checks remain unsupported. A missing optional page alone does not
prove a missed defect.

## Follow each distinct change

1. Identify changed contracts and values, including deletions, defaults,
   aliases, public flags, serialized fields and newly reachable behavior.
   Enumerate applicable owner rules and triggered groups, including core.
2. Map supported ingress → dispatcher → transformations → actual consumer →
   externally observable result. For multiple input sources or stages, check
   precedence, conflicting inputs, propagation and per-stage defaults. Verify
   that each consumer uses the supplied value.
3. Check the ordinary, feature-on, unsupported, failure and fallback paths
   where reachable. Exercise the enabled contract independently. For runtime
   changes follow partial initialization, exception propagation, timeout,
   cancellation, join, cleanup, shutdown and final output. For resource changes
   follow reservation to actual consumption, warmup and low-resource behavior.
4. Inspect existing tests and guards at the pin. Verify the assertions bind to
   production behavior. Ask which regression survives if the changed operation
   is removed. Check bug fixes against the original failure. Compare CI selector,
   markers and workload with the claimed test plan. Check new dependency calls
   against the lowest supported version, including native API boundaries.
5. For new public API candidates inspect indirect coverage and triviality before
   reporting a real gap. With `no_diff` enumerate additions from the local diff.
   Apply applicable checklist limits and repository acceptance rules.

## Classify by behavior

A docs-only budget is a cost ceiling. Determine the checks from the content.
Changes to dependencies, build files, CI, executable examples or generators
can change behavior even under `docs/` or `recipes/` or in `*.txt`. Check the
affected behavior within the issued limits. For pure prose, check diff hygiene,
links and the referenced live contract. Skip irrelevant runtime setup.

## Stop condition

For each applicable rule use the contract's `PASS`, `FAIL`, `MISSING_EVIDENCE`
or `NOT_APPLICABLE` with evidence or a reason. Keep the appropriate schema
for each matrix. Do not substitute rule labels for path evidence. A path is
covered when it has a supported finding or a supported no-issue conclusion.
After a candidate is dropped or merged, revisit the affected path's disposition.
Missing required rules, ingress, consumers or minimality checks keep the review
partial. Stop adding searches once the required paths are resolved.

If a formal report is requested, follow its full schema. The report checker
checks structure. Reserve `--require-clean` for a requirement of no open issues.
An accurate review can contain confirmed defects.

## Integration

Keep two comparisons distinct. Attribute defects to the pinned diff. Check
whether that change works on the frozen destination tip using permitted
static comparison or an isolated merge preview. Label integration-only effects
and compare against that destination without the change. Never charge an
unrelated baseline fault. A clean merge only establishes textual compatibility.

* Follow changed instructions, examples and links through unchanged pages
  to the authoritative deployment guide, hardware matrix or actual implementation.
  Compare affected translations, flags, defaults, supported versions and error
  paths. Stop at the defining contract, a cycle or a documented gap.
* Resolve imports, aliases, registries, build selection and runtime dispatch
  before relying on a definition. Verify exact arguments, supported device
  and version. A same-name search result or cut-off line cannot establish behavior.
* Separate prerequisites, acceptance sources, recommended order and background.
  Preserve scope across lists, mixed punctuation and multiple references.
  Check linked requirements only within authorized scope. If ambiguous and
  consequential, leave unresolved. For a hard dependency check standalone
  behavior, the specific dependency revision's capability and combined behavior
  where possible. State the merge condition. Never infer a fix from a PR number.
* For new modules and research trees compare placement, naming, packaging,
  reuse, generated artifacts and reproducibility against binding rules or a
  concrete maintenance consequence. Check experiment commands, input provenance,
  retained failures and whether metadata must be present as well as equal.
  Exclude taste and proposed future conventions.

## Evidence coverage

Keep a compact internal list keyed by source, revision/run and required range.
Inventory paths and obligations first. Preserve budget for high-risk consumers,
mandatory acceptance material, challenges and closure. Reuse identical records
across chunks without conflating runs. Track pages, truncated tables, code blocks
and snippets. Read decisive sections in full within allowed limits. Continue
independent checks after a failed read. Reconcile across chunks before verdict.
A description's file count cannot override a verified diff inventory.

Resolve by obligation across all permitted equivalent sources first. Keep
source-specific failures for provenance. A matching substitute can close the
gap unless the exact artifact is mandatory. Use the following defaults after
reconciliation, subject to explicit governing policy.

| State | Decision on the affected obligation | Scoring and acceptance |
| --- | --- | --- |
| VERIFIED | Record support or contradiction, identity and observation. | Rate by fact and primary cause. Apply mandatory gates. |
| MISSING | Confirm absence after checking relevant submission sources. | Rate an established unmet requirement once. Absence alone does not prevent calculation. Hold for a mandatory unmet gate. |
| INACCESSIBLE | State the access boundary. | No inferred deduction. Defer if material. |
| TRUNCATED | Recover decisive ranges where permitted. | No inferred deduction. Defer if material. |
| BUDGET_EXHAUSTED | Identify omitted scope and stop at limit. | No inferred deduction. Defer if material. |
| MISMATCHED | Exclude proven wrong revision, configuration or run. | Assess remaining evidence. If absence is confirmed, use MISSING for the obligation. If identity is unresolved defer when material. |
| NOT_APPLICABLE | Document why outside governing scope. | No deduction or hold. Exclude a dimension only if wholly outside scope. |

Defer means withhold the affected rating and total when a gap could change
the rating. Mark required unfinished review work partial. Withhold a positive
recommendation if a mandatory gate or material risk is unresolved. A completed
review can identify a failed acceptance gate. Optional missing reproduction
does not defeat sufficient evidence. Never recast unknown evidence as absent.

Map these internal observations to supported protocol values only. Distinguish
author evidence, pinned CI, reviewer runs and skipped reproduction. A material
unresolved read prevents certifying its coverage. Reassess when another source
settles the same obligation. Optional gaps do not block unrelated conclusions.
