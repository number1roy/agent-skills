# Calibrate impact and acceptance

Use the governing scale first. Otherwise choose the highest demonstrated
impact, considering reachability, scope, recovery and workarounds.

| Level | Default anchor |
| --- | --- |
| P0 | Catastrophic, widespread or irreversible harm requiring immediate intervention. |
| P1 | Broken core supported workflow, serious data loss or material silent corruption. |
| P2 | Concrete failure in a bounded supported case, actionable contract mismatch or material acceptance coverage hole. |
| P3 | Limited example blind spot or demonstrated local maintenance cost with low operational impact. |

For example, an example claiming to verify routing that cannot detect swapped
inputs usually merits P3. A required release gate that passes with a disabled
feature can merit P2. A documented migration causing nonfinite output in a
supported edge case warrants assessment of reach and impact. Do not infer a
production bug solely from a weak assertion. Unknown existence stays a gap.

Decide separately whether the issue is proven, its impact, any primary score
deduction and whether acceptance is blocked. Apply governing gates first.
Recommend holding for core failures, unmet mandatory criteria or an unresolved
material risk. Distinguish waiting for a prerequisite or more review from asking
the author for a fix. Explain why a bounded issue blocks, if it does. Low-impact
advice alone normally permits proceeding. Never derive approval from a number.
