# Krishna's quaternionic Deutsch equality question and a short proof of Carvalho–Diogo–Mendes's shift consequence

Haobo Ma — ChronoAI Pte Ltd, Singapore  
Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore

## Mathematical contents

The note answers the central lower-equality part of Krishna's Question 2.12,
arXiv:2610.35881v1, p. 12, concerning Theorem 2.9, (11), p. 11.
For pointwise 1-bounded quaternionic Parseval frames, on the common pointwise
nonzero-coefficient domain, equality holds exactly in dimension one with both
frames unit norm almost everywhere. Both masses and the overlap then equal one.

The further written results are:

- A sharper bound using separate pointwise frame-norm bounds, with equality classification.
- Finite-mass upper equality, counting-frame consequences, and real/complex counterparts.
- Rank-one rigidity for functional lower entropy equality, including the dual formulation and the mass endpoint.
- Finite functional equality cases and the sharp nonnegative endpoint replacing a printed strict sign.
- A direct proof of the known quaternionic shift-radius formula, credited to the earlier numerical-range results of Carvalho, Diogo and Mendes.

The source coverage table identifies the precise covered statements and the
general Kraus and quaternionic Crouzeix problems outside the results above.

## Build

Use Tectonic **0.17.0**:

```sh
tectonic --untrusted note.tex
```

Alternatively, use a standard LaTeX distribution:

```sh
pdflatex -no-shell-escape note.tex
pdflatex -no-shell-escape note.tex
```

The bibliography is embedded; BibTeX, external figures and additional TeX
inputs are unnecessary.

## Algebra and examples

Python 3.10 or later, with no third-party dependencies:

```sh
python3 verify.py > actual.json
cmp verification.json actual.json
```

`verify.py` uses exact integer and rational arithmetic. It covers 360
quaternionic projection cases, 7,200 projection inner-product cases, 7,200
Buzano cases, a scalar factorization, shift quadratic coefficients in
dimensions 2–20, and the specified frame examples. The new normalization
examples use norm pairs (3/5, 4/5), (1/2, 1/3), (1, 1) and functional
exponents 1, 2, 3, 4. These are finite algebra and example checks; the general
theorems have proofs in the note.

## Quaternionic declaration

[`D5.S3.QuantumBounds.QuaternionicDeutschEquality.result`](https://github.com/the-omega-institute/trureturing/blob/ce81a81165df77896f51d50d0fe44bf07d190c92/D5/S3/QuantumBounds/QuaternionicDeutschEquality.lean)
states the quaternionic lower-equality classification, simultaneous equality,
the pointwise existence criterion, and a one-point equality model. Its
`RightHilbert` structure represents a right quaternionic Hilbert space via
the opposite-ring module; entropy is a nonnegative extended integral and
the overlap is the ordinary supremum over all indices. The additional
corollaries have written proofs separate from this declaration.

## Scientific references

- Krishna, [arXiv:2610.35881v1](https://arxiv.org/abs/2610.35881v1), Question 2.12, p. 12; Theorem 2.9, (11), p. 11.
- Krishna, [arXiv:2310.01450v1](https://arxiv.org/abs/2310.01450v1), Questions 2.4, 2.10, 2.13, pp. 4, 6, 8.
- Krishna, *Functional Deutsch uncertainty principle*, Journal of Classical Analysis 23(1) (2024), 11–18, [DOI 10.7153/jca-2024-23-02](https://doi.org/10.7153/jca-2024-23-02), Questions 1–2, pp. 15, 17; [arXiv:2309.00266v1](https://arxiv.org/abs/2309.00266v1).
- Carvalho, Diogo and Mendes, *A bridge between quaternionic and complex numerical ranges*, Linear Algebra and its Applications 581 (2019), 496–504, [DOI 10.1016/j.laa.2019.07.022](https://doi.org/10.1016/j.laa.2019.07.022), Theorem 3.7; [arXiv:1904.02757v1](https://arxiv.org/abs/1904.02757v1), released 4 April 2019.
- Carvalho, Diogo and Mendes, *Quaternionic numerical range of complex matrices*, Linear Algebra and its Applications 620 (2021), 168–181, [DOI 10.1016/j.laa.2021.02.030](https://doi.org/10.1016/j.laa.2021.02.030), Corollary 3.3; [arXiv:2008.02850v1](https://arxiv.org/abs/2008.02850v1), released 6 August 2020.

## License

Copyright 2026 Haobo Ma and Wenlin Zhang. CC BY 4.0 (`cc-by-4.0`).
See `LICENSE` and https://creativecommons.org/licenses/by/4.0/.
