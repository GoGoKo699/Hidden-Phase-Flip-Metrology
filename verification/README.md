# Reproducing the finite checks

Use Python 3.10 or later with NumPy from the repository root. Keep Python assertions enabled.

```bash
python3 verification/check.py
```

The calculation constructs a symmetric spin state in the full computational basis and independently in the spin ladder. For every sign pattern on three through eight sites and three angles it compares the directly measured variance with the pair-moment identity to absolute error below 10⁻⁹. The test covers the signed variance, not the asymptotic efficiency of the pilot.

## Example output

```text
All signed pattern variances checked for B=3 through 8 at three angles.
```

The [analytical argument](../science/precision.md) supports the general statement.

[Code](check.py) · [Model](../science/result.md)
