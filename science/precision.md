# A hard-count lower bound and a two-stage estimator

## A limit from randomized signs

Put b=min(√t,η√N), and choose independent negative signs with probability p=(t−√(bt))/N. The probability of exceeding t is ≤exp(−c b) by a binomial tail. Write e=1−2p. Then e/η→1 and (1−e²)/(1−η²)→1.

At any θ the averaged channel multiplier e exp(iθ) and its derivative are reproduced to first order by a two-point mixture of fixed phase channels with multipliers exp(iθ)(e±i√(1−e²)) and weights 1/2±u e/(2√(1−e²)) for a local displacement u. Even an adaptive output is a post-processing of the N independent mixture labels to first order. Thus its Fisher information is at most I=N e²/(1−e²).

## Restricting to allowed counts

For $`V=(1-\eta^2)/(N\eta^2)`$, take a smooth vanishing prior of width b^(1/4)√V about zero with prior Fisher information O(1/(√b V)). The width vanishes since b² V≤1. Restrict estimates to this interval by nearest circular projection, which can only improve loss on a sufficiently short arc.

For clarity, let the prior be a scaled cosine squared vanishing at the endpoints. Integration by parts makes the expectation of signed error times the joint score equal to one. Applying Cauchy to that identity yields the reciprocal of the sum of prior and mean observation information as a lower bound on mean squared error.

Van Trees and uniform small-angle expansion give risk at least (1−o(1))V on the independent model. Clipped estimates incur at most O(√b V) even when the count exceeds t. Subtraction proves the hard-budget lower bound without a log N requirement.

If (N−2t)/√N is bounded above by C, take p=1/2−A/√N with A large compared with C. The i.i.d. Fisher bound is O(A²) and a small fixed prior gives risk Ω(1/A²) by the same argument, exceeding the exponentially small tail in A² for a sufficiently large fixed A. Conversely private quadrature Ramsey measurements on all slots give O(1/(Nη²)) risk when η>0. For t≥ceil(N/2), complementary patterns make antipodal phases identical.

## A squeezed block with a narrow quadrature

Achievability uses a pilot on M=o(N) calls and a permutation-symmetric block of B=N−M. In the J_y eigenbasis choose the phases making J_x a positive nearest-neighbor ladder and normalized real amplitudes proportional to exp(−m²/(4w²)), with 1≪w≪√B. Then E J_y=0, Var J_y=O(w²), μ=E J_x=B/2−O(B/w²+w²/B+1), and Var J_x=O(B²/w²).

Indeed the amplitude overlap with its one-step shift is 1−O(1/w²) by the discrete Gaussian gradient, the ladder differs from B/2 by O(1+m²/B), and the last variance bound follows from J_x²≤B²/4. Input symmetry is only within the main block. In detail the sum of squared differences of neighboring amplitudes is O(1/w²) by bounding each difference with the integral of the derivative on that interval and applying Cauchy. The Gaussian tails at the finite endpoints are exponentially suppressed. For the last inequality use Var J_x≤B²/4−μ².

## Exact variance for a fixed pattern

Given pilot angle φ and wrapped error d=θ−φ, measure the sum Y of signed rotated single-site quadratures on the main block. Equivalently after the gates measure J_y in the frame φ. Put R=J_y cos d+J_x sin d and e_f the actual mean sign there. Then E Y=e_f μ sin d and

```math
\mathrm{Var}(Y)=e_f^2\mathrm{Var}(R)+(1-e_f^2)\frac{B^2/4-\mathbb E[R^2]}{B-1}.
```

This follows by equating every distinct-pair moment under permutation symmetry.

Use estimate φ+Y/(μ h), h a pilot estimate of visibility. The second variance contribution divided by μ²h² is at most (1+o(1))V whenever h≥η, since at most t faults remain and $`1-e_f^2\le(1+o(1))(1-\eta^2)`$. For the latter compare 4x(1−x) at x=min(t/B,1/2) and t/N. We detail why the first contribution and squared bias are o(V). The bound relies on the pilot block and the main block being prepared as a product. Conditioning on assignments and pilot outcomes leaves the main state intact.

## Sparse pilot for t at most N raised to 0.9

For both pilots, define the argument of a zero complex estimate to be zero. A zero estimate falls in the concentration tail used for the corresponding pilot.

Let $`a=t^{1/16},\,M=\lfloor N/a\rfloor,\,w=t^{1/4},\,h=1`$. A multiscale pilot gives E d²=O(t/M²), E d⁴=O(t²/M⁴), uniformly even when all faults hit the pilot.

To see this, use GHZ lengths $`2^j`$, j=0,…,J, with $`n_j=\lceil C(t+J-j+1)\rceil`$ groups at level j for a sufficiently large absolute C, choosing maximal J fitting M. Then 2^J=Θ(M/t). Each group gives a bounded complex quadrature statistic of mean ±exp(i$`2^j`$ θ), by randomly measuring logical X or Y and multiplying by 2 or 2i. At most t groups per level are negative, so the expectation of their average statistic points along the true harmonic and has length at least 1−2/C. Concentration gives probability ≤4 exp(−c n_j) for angular error over π/6 and moments of orders 2,4 bounded by O(n_j^(−1)), O(n_j^(−2)).

Unwrap each level to the nearest lift to the last estimate. Prior to the first bad level errors are at most π/(6·$`2^j`$), and an initial failure at j leaves final error O(2^(−j)) by a geometric sum of later corrections. Summing gives the claimed moments. Unused pilot positions may be ignored.

The normalized intrinsic variance is O(w²/B²+E d²/w²)=o(V) by the spin bounds and Cauchy. The squared bias is O((t/B)² E d²+E d⁴)=o(V) since |sin d−d|≤C d². The circular loss never exceeds the squared error in this unwrapped expression.

## Dense pilot for t above N raised to 0.9

Let $`S=N\eta^2,\,a=\min(N^{0.01},S^{0.1}),\,M=\lfloor N/a\rfloor,\,w=N^{0.25}`$. Assign pilot positions by a uniform private permutation. The pilot averages independent single-site complex Ramsey statistics as above. Denote the complex estimate by z and the full pattern mean sign by ξ≥η. The tails of |z−ξ exp(iθ)| and |e_f−ξ| are bounded by C exp(−c M u²) at level u by bounded sampling without replacement and bounded outcomes.

Take φ=arg z and h=max(η,|z|). When the two errors total ≤η/2, e_f/h=O(1) and |d|+|1−e_f/h| is bounded by a constant times the error sum divided by η. On that event the second and fourth moments of this bound are O(a/S) and O((a/S)²). The complement costs ≤4C exp(−cS/a)=o(V) directly under circular loss.

The normalized intrinsic variance is $`O(N^{-3/2}+N^{-1/2}a/S)`$=o(V), and squared bias O((a/S)²)=o(V).

For the comparisons, if S≤N/2 then 1−η²≥1/2, while otherwise S≥N/2 and 1−η²≥2N^(−0.1). This proves uniform attainment. Random assignment is compatible with one parallel exposure and pilot-conditioned readout.

[Model and claim](result.md) · [Related work](../references/README.md) · [Reproduction guide](../verification/README.md)
