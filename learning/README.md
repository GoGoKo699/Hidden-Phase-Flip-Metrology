# Learning guide to phase estimation with hidden sign flips

## Source bridge

[G. Tóth and I. Apellaniz, Quantum metrology from a quantum information science perspective, arXiv v4 (2014)](https://arxiv.org/pdf/1405.4878v4)

Section 2.1 explains how spin rotation and a collective readout give an angular sensitivity. Section 3 connects squeezed variances to the polarized spin. Here the introductory error-propagation picture needs two additions, a pilot that limits the global angle error and a second-moment calculation conditional on the complete sign pattern. Neither the hard count nor the minimax conclusion is assumed from the review.

The first 12 questions build the experimental and statistical description of a sign fault. The remaining 18 connect a local information bound to a global estimator in two different count regimes.

Within each section, the question builds on the preceding entry unless a different dependency is given. The left column identifies the starting point and the right column points to the argument.

## Background

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M01 · start | What does a sign fault do? | A π shift reverses a qubit fringe without marking the affected call. [Model](../science/result.md) |
| M02 · M01 | How is phase error scored? | Circular loss agrees locally with squared angle and remains bounded across a wrap. [Model](../science/result.md) |
| M03 · M02 | What is a fixed pattern? | The adversary selects locations before any private assignments or measurement randomness. [Model](../science/result.md) |
| M04 · M03 | Why does majority matter? | Complementing all signs hides an antipodal shift if both patterns are permitted. [Model](../science/result.md) |
| M05 · M04 | How does a Ramsey pilot recover direction? | Sample two equatorial quadratures to estimate a complex mean. [Model](../science/result.md) |
| M06 · M05 | Which fluctuation threatens consistency? | Compare the signed mean with the square-root noise scale. [Model](../science/result.md) |
| M07 · M06 | How does spin rotation yield a slope? | Turn mean longitudinal polarization into a transverse signal. [Source](https://arxiv.org/pdf/1405.4878v4) |
| M08 · M07 | How does squeezing sharpen it? | Reduce one transverse variance while preserving an extensive mean spin. [Source](https://arxiv.org/pdf/1405.4878v4) |
| M09 · M08 | Why does this describe a neighborhood? | Error propagation needs an initial angle to orient the measurement. [Source](https://arxiv.org/pdf/1405.4878v4) |
| M10 · M09 | How can global sensitivity differ? | Multiple GHZ fringes resolve tiny changes yet repeat on the same circle. [Model](../science/result.md) |
| M11 · M10 | Which noise benchmarks are relevant? | Separate independent dephasing, erasure flags and monitored signs. [Context](../references/README.md) |
| M12 · M11 | Which variables need inference? | The unknown angle, the actual fringe visibility and the fixed upper fault count have different roles. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M13 · M12 | Why randomize a pattern for a lower bound? | An average over allowed patterns bounds a worst-case experiment. [Proof](../science/precision.md) |
| M14 · M13 | How does a local channel mixture work? | Two tangent endpoints reproduce the first derivative of a noisy phase. [Proof](../science/precision.md) |
| M15 · M14 | What can adaptive control add? | Postprocessing of the mixture labels cannot increase their local information. [Proof](../science/precision.md) |
| M16 · M15 | Why use a shrinking angle prior? | Restrict error on the rare event that the random count exceeds the budget. [Proof](../science/precision.md) |
| M17 · M16 | How does the prior affect information? | Integrate the joint score and compare prior width to the anticipated precision. [Proof](../science/precision.md) |
| M18 · M17 | Where is consistency lost? | Hold the noisy visibility at a fixed multiple of inverse square-root scale. [Proof](../science/precision.md) |
| M19 · M08 | How is the squeezed block prepared? | Put a narrow Gaussian over transverse spin eigenvalues. [Proof](../science/precision.md) |
| M20 · M19 | How large is the longitudinal mean? | Estimate neighboring amplitude overlap against the ladder coefficients. [Proof](../science/precision.md) |
| M21 · M20 | Which two moments determine a signed sum? | Permutation symmetry separates equal-site and distinct-site contractions. [Proof](../science/precision.md) |
| M22 · M21 | How can the variance identity be tested? | Compare the spin-ladder calculation with every small sign string. [Checks](../verification/README.md) |
| M23 · M22 | What does one corrupted GHZ group report? | An odd flip count reverses direction without changing harmonic order. [Proof](../science/precision.md) |
| M24 · M23 | How can a pilot tolerate concentrated faults? | Make each harmonic group count large relative to the entire budget. [Proof](../science/precision.md) |
| M25 · M24 | What controls an early unwrapping failure? | Sum later angular corrections and weight them by the first bad scale. [Proof](../science/precision.md) |
| M26 · M25 | Why can sparse estimation ignore attenuation? | Its squared effect on the remaining phase error is negligible. [Proof](../science/precision.md) |
| M27 · M12 | Why randomize the dense pilot positions? | The visibility seen in the pilot must track the remaining array. [Proof](../science/precision.md) |
| M28 · M27 | What happens near zero contrast? | Clip the estimated denominator and bound the bad event using the circular loss. [Proof](../science/precision.md) |
| M29 · M28 | Which variance dominates in both regimes? | The exact sign contribution remains after squeezing and pilot errors vanish in relative terms. [Proof](../science/precision.md) |
| M30 · M18,M29 | What survives an adversarial count? | Combine the sharp global risk with its majority threshold and distinguish the fixed-count boundary cases. [Model](../science/result.md) |

[Overview](../README.md) · [Sources](../references/README.md)
