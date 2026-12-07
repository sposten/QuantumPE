"""Harmonic well and double well with the same solver."""
import numpy as np
from bound_states import make_grid, solve

x, dx = make_grid(-8.0, 8.0, 3000)

# Harmonic oscillator with omega = 1: expect E_n = n + 1/2
E, psi = solve(0.5 * x**2, dx, 5)
print("harmonic:", np.round(E, 4))

# Double well: two dips at x = -a and x = +a separated by a hump of height V0
a, V0 = 2.0, 4.0
V = V0 * (x**2 - a**2) ** 2 / a**4
E, psi = solve(V, dx, 4)
print("double well:", np.round(E, 4))
print("splitting E1 - E0 =", round(float(E[1] - E[0]), 4))
