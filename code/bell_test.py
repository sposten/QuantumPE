"""Run a CHSH Bell test on the simulated state (|00> + |11>)/sqrt2."""
import numpy as np
from qubits import H, X, Z, zero_state, apply_1q, apply_cnot

rng = np.random.default_rng(seed=4)
n = 2
bell = apply_cnot(apply_1q(zero_state(n), H, 0, n), 0, 1, n)


def Ry(theta):
    """Rotate a qubit by theta about the y axis."""
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return np.array([[c, -s], [s, c]], dtype=complex)


def run(alice_angle, bob_angle, shots):
    """Measure along an angle in the x-z plane: rotate by -angle, then read Z."""
    psi = apply_1q(bell, Ry(-alice_angle), 0, n)
    psi = apply_1q(psi, Ry(-bob_angle), 1, n)
    p = np.abs(psi) ** 2                            # P(00), P(01), P(10), P(11)
    outcomes = rng.choice(4, size=shots, p=p)
    a = np.where(outcomes >= 2, -1, +1)             # Alice's bit 0 -> +1, 1 -> -1
    b = np.where(outcomes % 2 == 1, -1, +1)         # Bob's bit
    return np.mean(a * b)                           # correlation E


a0, a1 = 0.0, np.pi / 2
b0, b1 = np.pi / 4, -np.pi / 4
shots = 20_000
E = {(i, j): run(a, b, shots) for i, a in enumerate((a0, a1))
                                for j, b in enumerate((b0, b1))}
S = E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1]
for key, value in E.items():
    print(f"E{key} = {value:+.3f}")
print(f"S = {S:.3f}   (local hidden variables: |S| <= 2, quantum max 2*sqrt2 = {2*np.sqrt(2):.3f})")

# Exact value from the operators, no sampling
def obs(theta):
    return np.cos(theta) * Z + np.sin(theta) * X

def corr(a, b):
    return np.real(bell.conj() @ np.kron(obs(a), obs(b)) @ bell)

S_exact = corr(a0, b0) + corr(a0, b1) + corr(a1, b0) - corr(a1, b1)
print(f"S exact = {S_exact:.4f}")

# A local hidden-variable model: each pair carries a shared random angle lam,
# and each side answers +1 or -1 using only its own setting and lam.
def lhv(a, b, shots):
    lam = rng.uniform(0, 2 * np.pi, shots)
    A = np.sign(np.cos(a - lam))
    B = np.sign(np.cos(b - lam))
    return np.mean(A * B)

S_lhv = (lhv(a0, b0, shots) + lhv(a0, b1, shots)
         + lhv(a1, b0, shots) - lhv(a1, b1, shots))
print(f"S for the hidden-variable model = {S_lhv:.3f}")
