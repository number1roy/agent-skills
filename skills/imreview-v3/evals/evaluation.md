# Offline calibration

Use only for requested skill evaluation. These short cases are reconstructions
of review patterns plus a negative control. They are not live PRs, complete
patches or ground truth for other revisions. Give a reviewer one value from
[cases](cases.json) without its ID or expected answers. Ask for a static
judgment within supplied facts, decisive counterexample, severity and score
eligibility where supported. Do not infer a complete review. Compare only after
freezing the response with [expectations](expected.json). Allow project-specific
severity and equivalent explanations. Adjudicate unexpected valid findings.

For a real paired evaluation, use independent clean contexts and the same
authorized immutable base/head, diff, description, artifacts, policy, CI,
discussion window, model and budget. Disable publication and learning.
Compare issue identity by trigger, impact and anchor, plus severity, score
dimensions, withholding reasons, disposition, time and token usage. Repeat
when measuring stability. Exclude unavailable labels from denominators.
Track confirmed recall per severity, precision after adjudication, baseline
false positives, reopened fixed issues and reviewer gaps charged to authors.
Report sample sizes and variation. Never infer recall from score agreement.

## Repeatable offline checks

Run from the skill root with Python 3.9 or later. No network or model is
invoked by the harness. Only run fixtures from the trusted installation.

1. Run `python3 -B evals/run.py` for scoring, label consistency and before/after
   behavior on the [fixed source examples](fixtures.py). The nine narrative
   case pairs get key checks only. The separate executable examples reconstruct
   six historical failure mechanisms plus one unchanged-behavior control.
2. Run `python3 -B evals/run.py --export /path/to/new-directory` to produce
   standalone unified diffs with [contracts and probes](probes.json). Use a new
   directory. Give the same diffs to isolated reviewers, never the labels.
   Ask each for verified issues and the after-result for the stated input.
   Save a JSON object per run keyed by file stem, with [] for no findings or
   a list such as `[{"observed":17,"severity":"P2","dimension":"correctness"}]`.
   Use JSON result types and lowercase dimension names.
3. Run `python3 -B evals/run.py --compare first.json second.json`. Each file
   is compared independently with [reference outcomes](labels.json). Exit 1
   indicates differences. Review unmatched items before labeling false positives.
   Matching the output alone cannot prove reasoning, attribution or coverage.
   Compare repeated run reports for stability. These fixtures do not substitute
   for paired review of a full PR or a live Direct integration test.
