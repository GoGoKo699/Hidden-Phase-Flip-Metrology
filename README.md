# Phase estimation with hidden sign flips

**How much angular precision survives an adversary who reverses some fringes?** Let t of N phase calls be allowed to acquire an extra π shift at unknown positions. If t diverges and the majority margin grows faster than √N, the global worst-case circular risk obeys

```math
R_{N,t}\sim\frac{1-\eta^2}{N\eta^2},\qquad \eta=1-\frac{2t}{N}.
```

A small pilot resolves the angle. A squeezed spin block then estimates its remaining displacement. Both can be exposed in parallel. When the majority margin stays of order √N or smaller, consistent estimation is impossible. The sign pattern must be fixed before private random assignments. The theorem concerns π shifts specifically.

## Read and reproduce

- [The sign model and the consistency threshold](science/result.md)
- [A hard-count lower bound and a two-stage estimator](science/precision.md)
- [Learning guide and 30 milestones](learning/README.md) · [Related work](references/README.md)

Run `python3 verification/check.py` using Python 3.10 or later with NumPy. The [verification guide](verification/README.md) explains the finite examples and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
