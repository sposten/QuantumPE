"""Bound states of a 1D potential by finite differences (units: hbar = m = 1)."""
import numpy as np
from scipy.linalg import eigh_tridiagonal


def make_grid(x_min, x_max, n_points):
    """Interior grid points; psi is forced to zero just outside the ends."""
    x = np.linspace(x_min, x_max, n_points + 2)[1:-1]
    return x, x[1] - x[0]


def solve(V, dx, n_states=5):
    """Lowest n_states energies and normalized wavefunctions of H = -1/2 d2/dx2 + V."""
    diag = 1.0 / dx**2 + V                         # kinetic diagonal + potential
    off = np.full(len(V) - 1, -0.5 / dx**2)        # kinetic off-diagonal
    E, psi = eigh_tridiagonal(diag, off, select="i", select_range=(0, n_states - 1))
    psi = psi / np.sqrt(dx)                        # so that sum |psi|^2 dx = 1
    return E, psi.T                                # psi[n] is the n-th state


if __name__ == "__main__":
    L = 1.0
    x, dx = make_grid(0.0, L, 2000)
    E, psi = solve(np.zeros_like(x), dx, 4)
    exact = (np.arange(1, 5) * np.pi) ** 2 / (2 * L**2)
    for n, (e, ex) in enumerate(zip(E, exact), start=1):
        print(f"n={n}: numeric {e:9.4f}   exact {ex:9.4f}")
    print("norm of ground state:", round(float(np.sum(psi[0] ** 2) * dx), 6))
