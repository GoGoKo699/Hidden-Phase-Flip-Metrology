# The sign model and the consistency threshold

With at most t hidden π flips among N phase calls, global minimax circular risk is asymptotic to (1−η²)/(Nη²) for η=1−2t/N>0, t→∞ and η√N→∞, and consistency fails when the majority margin stays of order √N or smaller.

```math
R_{N,t}\sim\frac{1-\eta^2}{N\eta^2},\qquad \eta=1-\frac{2t}{N}.
```

## An unknown list of signs

The target is θ modulo 2π. Slot i applies diag(1,s_i exp(iθ)), for fixed unknown signs s_i with at most t negative entries. The adversary cannot see private random assignments or measurement results. Use arbitrary entangled probes, memory, adaptation and one call to each slot. Loss is 4 sin²((estimate−θ)/2). The optimal constant agrees with independent dephasing despite an arbitrary pattern, unknown count and no flags. In particular for t→∞ and t=o(N) the answer is (4+o(1))t/N². The result does not treat arbitrary non-π phase errors.

## The consistency boundary

A uniformly random choice of measuring X or Y on each rotated equatorial spin gives twice the signed outcome in its corresponding real or imaginary coordinate. Averaging gives a complex estimate whose expectation points in the true direction when the majority is positive. Its squared fluctuation is O(1/N). Taking the argument therefore yields risk O(1/(Nη²)). The lower bound below shows consistency holds exactly when η√N tends to positive infinity.

## Why use entangled sensors?

For sparse faults, a Ramsey average spends order 1/N risk even when the number of faults grows very slowly. The optimum can be much smaller. A squeezed main block suppresses quantum fluctuations while a small pilot resolves the full circle. The pilot may change the final readout without changing any of the probes.

## A concrete case

If t grows as the cube root of N, the risk is asymptotic to $`4/N^{5/3}`$. If the fault fraction tends to 1/4, the risk is instead asymptotic to 3/N. In both examples the receiver gets no sign labels. These examples describe asymptotic risk.

[Continue to the proof](precision.md) · [Prior work](../references/README.md) · [Finite checks](../verification/README.md)
