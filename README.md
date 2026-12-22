# Why 14 clock comparisons cannot pin down a drift ratio

**By Alfred Macias** ([ORCID: 0009-0009-6396-3799](https://orcid.org/0009-0009-6396-3799))  
Independent Researcher in Fundamental Physics and Metrology  
Fundamental Constants Research

[Interactive web edition](https://clock-drift-study.lonefoam1024.chatgpt.site) · 19 December 2026 · Not peer reviewed

**Result.** Consider a proposed relationship M = K A, where M is the fractional annual drift of the proton-to-electron mass ratio and A that of the fine-structure constant. In a refit of 14 published comparisons, every real K survives a 95% test. This conclusion holds under the sign checks below and after dropping any one row. A particular model predicting a nonzero amplitude could still be testable.

## A simple check for every possible slope

I used the rounded data and sensitivity coefficients from [C. J. A. P. Martins, Table 1, arXiv:2508.18458v1](https://arxiv.org/pdf/2508.18458v1#page=5). Each row is a linear measurement of three rates, A, M and the drift of the proton g-factor. The fit uses the reported standard errors as known, independent Gaussian uncertainties and retains the nuclear sensitivities in the compilation. It does not reconstruct raw clock records or shared systematics.

Fit the three rates, then set A and M to zero and refit the proton term. The residual sum of squares in standard-error units increases by only 0.957. Every proposed slope passes through A = M = 0, so fitting any one slope cannot cost more than this. A specified linear restriction has a 95% chi-square cutoff of 3.841 for one degree of freedom. Inverting those tests yields the entire real line. When A is zero, division by it is undefined. This is a statement about allowed slopes and does not assert that every slope is physically realized.

This is an application of established [Fieller-type ratio inference](https://arxiv.org/abs/0710.2024). The contribution is a reproducible check of a specific dataset. No priority is claimed.

## A convention question

[Lange et al., Eq. 2 and discussion](https://arxiv.org/pdf/2010.06620#page=4) define μ = mₚ/mₑ and give hyperfine sensitivity −1. They report the drift of Yb⁺ E3/Cs. Table 1 reverses that ratio and the measured drift, as expected. For Cs/E3 with μ = mₚ/mₑ the mass coefficient would be −1, whereas the table uses +1. [Kobayashi et al.](https://arxiv.org/abs/1908.08722) use the reciprocal mass ratio. Their positive central drift enters Table 1 with a reversed sign, consistent with converting it to mₚ/mₑ. It would be useful to clarify how the different source conventions were mapped. This comparison concerns the arXiv table. It does not establish a mistake in the original experiments or the journal analysis.

| Sensitivity choice | Fitted mass rate ± standard error, 10⁻¹⁸/year | Upper bound on added χ² |
|---|---:|---:|
| Printed table | −32.84 ± 43.39 | 0.957 |
| Global change to reciprocal variable | +32.84 ± 43.39 | 0.957 |
| Reverse only nonzero Cs mass coefficients | +32.73 ± 43.39 | 0.953 |
| Reverse only Cs/electronic mass coefficients | +32.68 ± 43.39 | 0.951 |

The global reversal is a coordinate change. The selective reversals are sensitivity tests, not certified corrections. The largest bound in any single-row omission across all four choices was 1.039 or less. The fitted direction is sensitive to sign choices, but none of the estimates resolves the direction of drift.

## Reproduction

Run these commands from the repository folder using Python 3.

```sh
python -m pip install -r requirements.txt
python check.py
```

All 56 single-row omission tests run locally. Each of the four variants reports its largest omission bound. The program reads `clocks.csv`, uses weighted QR regression and verifies the bound by a second calculation with the fitted covariance. `results.txt` contains the expected output. The first two numeric columns of the CSV are in 10⁻¹⁶ per year. The final column is the selective Cs sign test. The KRb entry represents an inferred mass drift. See the source table for each experiment and its references.

Research and authorship · Alfred Macias  
Affiliation · Independent Researcher  
Computational and analytical assistance · OpenAI ChatGPT

Prepared with AI assistance using published data. Independent review of the conventions and the error model is welcome.
