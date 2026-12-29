# Verify claim evidence

Identify what the change promises at the affected public entry point. Check the
repository’s acceptance criteria and the workload, inputs, configuration and
revision covered by each claim. Prefer a targeted run when the environment and
review budget support it. Otherwise inspect the supplied output and raw records.
Attribute each observation to its run and report any untested paths.

| Claim | Evidence to inspect |
| --- | --- |
| Observable feature or UI behavior | Exercise the relevant interaction or inspect a capture tied to the reviewed build. A screenshot can support a visible state. A recording or trace can show a sequence or failure path. |
| Generated text, image, video or audio | Inspect the actual returned payload or decodable media and its inputs. Include the synthesis text for TTS and all claimed outputs for multimodal results. Check streaming chunks, alignment or stage traces where the claim depends on them. |
| Performance, quality or parity | Inspect both sides of a comparison, including applicable raw benchmark measurements and actual outputs. Match revisions, workload, device, model/checkpoint, input, seed and configuration where relevant. Explain differences that affect interpretation. |
| Campaign acceptance | Use the governing issue and frozen protocol. Trace the claim to its measured trials, retained failures and quality checks, then apply that campaign’s evidence and verdict rules. |

Use authorized access and any project-specific media handling rules. Check
the run identity of required artifacts or stable attachments. If inspection
is restricted, use allowed verification or state exactly what remains unknown.
A hash can check integrity but cannot show behavior on its own.
Identify missing, inaccessible or mismatched records and name which claim remains
unverified. A reviewer run can supply a required artifact when policy permits it
and its actual output is retained and tied to the reviewed revision. A failed
local preflight limits reproduction even when contributor evidence is available.

Separate an unsupported claim from a demonstrated regression. Record whether
the evidence came from the author, pinned CI or an independent reviewer run.
For a comparison, check identical measurement boundaries, warmup and sampling,
synchronization, numerical tolerances and variability where applicable. If runs
differ materially, name the confounder. Require the smallest matched comparison
that would settle the claim. Do not infer a slowdown or accuracy loss solely
from missing artifacts.

## Choose the minimum by claim

Before judging artifacts, split the current promise into primary outcomes and
secondary results. Derive each minimum from the actual promise and governing
acceptance rules. If a version changes a claim, retire withdrawn claims unless
the requirement remains binding. Record source and scope for each gap.

| Promise | Minimum to look for |
| --- | --- |
| Feature or bug fix | Supported trigger and expected versus actual result. For fixes compare the old failure and corrected behavior. |
| Resource cap | Limit setting, workload that can reach it and observation of the constrained quantity. A reduction claim additionally needs a matched baseline. |
| Numeric parity | Independent reference, representative inputs, applicable error bounds and observed errors. |
| Model support | Supported model, configuration, device, actual run and relevant output. |
| Performance improvement | Comparable before/after measurements and the underlying data required to substantiate the stated statistic. Separate kernel time from end-to-end results and inspect regressions. |
| Documentation or refactor | Check live contracts or behavior preservation. Apply the claim dimension only for a distinct verifiable promise or required artifact. |

Do not invent comparisons, devices or extra trials outside scope. A measured
limit can fully establish enforcement while leaving a separate savings claim
open. Treat a small sample as evidence for that sample only. Distinguish
known absence from a reviewer-side gap using [coverage](semantic-coverage.md#evidence-coverage).
