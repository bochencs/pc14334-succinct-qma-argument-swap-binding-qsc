# PC-14334: Plain-Model Succinct Quantum Argument for QMA from Succinct Swap-Binding Quantum State Commitments

Complete affirmative resolution of **PC-14334** (*Delegating quantum computation under assumptions weaker than one-way functions without quantum PCP*, Sun–Vidick TCC 2025 Question 3 / `arXiv:2601.12874` Question 1.10).

## Main Result (`PROOF.md`)

In the **plain model** (no random oracle, no setup, no collapsing hash functions, and **without assuming the quantum PCP conjecture**), we construct a succinct interactive quantum argument for every language in QMA whose soundness relies solely on **succinct swap-binding quantum state commitments (QSCs)**—a Microcrypt primitive implied by post-quantum one-way functions (and by one-time-secure quantum encryption with short classical keys / pseudorandom unitaries, Gunn–Ju–Ma–Zhandry STOC 2023 `arXiv:2210.05138`) and not known to imply one-way functions:

1. **Succinct Resource Complexity:** Total communication and the verifier's quantum work are $\mathrm{poly}(\lambda, \log n)$ in security parameter $\lambda$ and instance size $n$, with polynomial-time classical verification and an honest QPT prover supplied polynomially many copies of a satisfying witness for the reduced QMA-complete relation.
2. **Single-Block Return Schedule & Terminal Opening:** Adapting the low-query interactive protocol of Sun–Vidick (`arXiv:2606.09588`) onto GJMZ commitment trees (§7.2), the verifier returns only one block commitment root per transition, replaces it with a fresh report root, and performs all openings terminally.
3. **Neighboring-Cut Soundness Without Exponential Round Loss:** Soundness against polynomial-size quantum provers with auxiliary quantum input is proved by comparing estimates of one logical predicate across neighboring cuts before and after each block return, protecting unchanged trees via GJMZ validity-gated oracle swap binding (Theorem 6.2) and binary measurement repair (`arXiv:2103.08140`), with strictly polynomial parameter dependence on round count and a classical PCP of proximity for the final test.

## Contents

- `PROOF.md`: Complete, self-contained protocol specification and security reduction.
- `PC14334.lean`: Lean 4.35.0 / Mathlib v4.35.0 companion formalizing 7 core lemmas (recording, weighted inequality, conditional row rejection, missing-coordinate bound, common decoding, telescoping, and contradiction) with `-DwarningAsError=true`, zero `sorry`, and standard axioms `[propext, Classical.choice, Quot.sound]` only.
- `verify_pc14334.py`: Standard-library offline verifier checking 65,536 Steane-code CSS matrix entries, 1,536 small-tree path flags, 2,048 rational parameter cases, and three negative controls.
- `outputs/verification_output.txt`: Recorded verification transcript.
- `trace/session_trace.jsonl` & `AI_TRAJECTORY.md`: Redacted chronological UTC session trajectory.
- `SHA256SUMS.txt`: File integrity manifest.

## Reproducibility

```sh
sh check_lean.sh
python3 -I -B verify_pc14334.py
shasum -a 256 -c SHA256SUMS.txt
```
