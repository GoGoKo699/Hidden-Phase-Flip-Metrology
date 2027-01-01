"""The calculation constructs a symmetric spin state in the full computational basis and independently in the spin ladder. Run from the repository root."""
import math
import numpy as np
from itertools import product
for B in range(3, 9):
    j = B / 2
    m = np.arange(-j, j + 1)
    a = np.exp(-m * m / 5)
    a /= np.linalg.norm(a)
    t = np.diag(np.sqrt((j - m[:-1]) * (j + m[:-1] + 1)), -1)
    J = (t + t.T) / 2
    for d in [0.0, 0.2, 0.7]:
        R = math.cos(d) * np.diag(m) + math.sin(d) * J
        op = np.cos(d) * np.diag([-1, 1]) + np.sin(d) * np.array([[0.0, 1.0], [1.0, 0.0]])
        x = np.array([a[s.bit_count()] / math.sqrt(math.comb(B, s.bit_count())) for s in range(2 ** B)])
        vs = np.array([np.kron(np.eye(2 ** i), np.kron(op, np.eye(2 ** (B - 1 - i)))) @ x / 2 for i in range(B)])
        for signs in product((-1.0, 1.0), repeat=B):
            e = np.mean(signs)
            y = signs @ vs
            assert abs(x @ y - e * (a @ R @ a)) < 1e-9
            v = y @ y - (x @ y) ** 2
            right = e * e * (np.linalg.norm(R @ a) ** 2 - (a @ R @ a) ** 2) + (1 - e * e) * (B * B / 4 - np.linalg.norm(R @ a) ** 2) / (B - 1)
            assert abs(v - right) < 1e-09
print('All signed pattern variances checked for B=3 through 8 at three angles.')
