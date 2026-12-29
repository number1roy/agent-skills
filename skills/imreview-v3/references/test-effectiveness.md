# Discriminating tests and executable examples

For each changed guarantee, follow fixture → production call → observed value
→ assertion. Identify a plausible broken implementation and predict both the
correct and broken results. Use static reasoning first. Only run a targeted
probe under the same safety, revision and budget constraints. State which was done.

| Changed guarantee | Discriminating probe |
| --- | --- |
| Input identity, ordering, layout | Swap inputs or permute tokens. Check distinct values, axes, masks and tolerances. Constant fixtures can conceal permutations. |
| Branch composition | Omit or duplicate one term. If both contributions equal V, 2V proves only the sum. Choose distinguishable contributions and verify their mapping. |
| Flags and forwarding | Drop an argument, force a default or always take fallback. Compare on, off and omitted settings at the actual consumer. |
| Numeric behavior | Return input, introduce nonfinite values or share an erroneous transformation with the reference. Check independent expected values and the comparison's NaN semantics. |
| Validation and aggregation | Remove a required field from every record, mix runs or lose one failure. Check presence, identity and completeness separately. |
| Error and cleanup | Suppress an error, skip release or fail midway. Observe externally visible failure and final state. |

Check existing independent tests and the example's advertised purpose. A smoke
example need not be a parity suite. Retain a gap only when the stated check or
required coverage would falsely succeed. Show one surviving mutation and the
smallest assertion or input change that catches it. Distinguish a weak test
from a proven production defect. Discard mutations that violate the contract.
