"""A tiny state-vector simulator. Qubit 0 is the leftmost in a ket like |q0 q1 q2>."""
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)


def zero_state(n):
    """|00...0> for n qubits."""
    psi = np.zeros(2**n, dtype=complex)
    psi[0] = 1.0
    return psi


def apply_1q(psi, gate, q, n):
    """Apply a 2x2 gate to qubit q of an n-qubit state."""
    psi = psi.reshape([2] * n)                     # one axis per qubit
    psi = np.tensordot(gate, psi, axes=([1], [q])) # gate acts on axis q ...
    psi = np.moveaxis(psi, 0, q)                   # ... then put the axis back
    return psi.reshape(-1)


def apply_cnot(psi, control, target, n):
    """Flip the target qubit wherever the control qubit is 1."""
    psi = psi.reshape([2] * n).copy()
    idx = [slice(None)] * n
    idx[control] = 1                               # the control = 1 half of the state
    sub = psi[tuple(idx)]
    t = target if target < control else target - 1 # axis number after slicing
    psi[tuple(idx)] = np.flip(sub, axis=t)         # swap target 0 <-> 1 there
    return psi.reshape(-1)


def probabilities(psi):
    return np.abs(psi) ** 2


def measure(psi, n, shots, rng):
    """Sample bitstrings with the Born rule; returns a dict of counts."""
    outcomes = rng.choice(2**n, size=shots, p=probabilities(psi))
    keys, counts = np.unique(outcomes, return_counts=True)
    return {format(int(k), f"0{n}b"): int(c) for k, c in zip(keys, counts)}


if __name__ == "__main__":
    rng = np.random.default_rng(seed=1)
    n = 2
    psi = zero_state(n)
    psi = apply_1q(psi, H, 0, n)                   # (|00> + |10>)/sqrt2
    psi = apply_cnot(psi, 0, 1, n)                 # (|00> + |11>)/sqrt2
    print("amplitudes:", np.round(psi, 3))
    print("counts:", measure(psi, n, 1000, rng))
