"""Deutsch-Jozsa and Grover search on the tiny simulator (phase-oracle versions)."""
import numpy as np
from qubits import H, zero_state, apply_1q, probabilities


def hadamard_all(psi, n):
    for q in range(n):
        psi = apply_1q(psi, H, q, n)
    return psi


def phase_oracle(f_values):
    """Diagonal of the oracle that maps |x> to (-1)^f(x) |x>."""
    return np.where(np.asarray(f_values) == 1, -1.0, 1.0)


def deutsch_jozsa(f_values, n):
    psi = hadamard_all(zero_state(n), n)
    psi = phase_oracle(f_values) * psi              # ONE call to the oracle
    psi = hadamard_all(psi, n)
    return probabilities(psi)[0]                    # P(all zeros)


n = 3
constant = [1] * 8
balanced = [0, 1, 1, 0, 1, 0, 0, 1]                 # parity of the 3 bits
print("DJ constant: P(000) =", round(deutsch_jozsa(constant, n), 6))
print("DJ balanced: P(000) =", round(deutsch_jozsa(balanced, n), 6))


def grover(marked, n, iterations):
    N = 2**n
    f = np.zeros(N, dtype=int)
    f[marked] = 1
    oracle = phase_oracle(f)
    psi = hadamard_all(zero_state(n), n)
    history = [probabilities(psi)[marked]]
    for _ in range(iterations):
        psi = oracle * psi                          # flip the sign of the answer
        psi = 2 * psi.mean() - psi                  # reflect about the average
        history.append(probabilities(psi)[marked])
    return psi, history


marked = 0b101                                      # the item we are looking for
psi, history = grover(marked, n, iterations=4)
for k, p in enumerate(history):
    print(f"after {k} iterations: P(find 101) = {p:.3f}")
print("best number of iterations ~ (pi/4)*sqrt(8) =", round(np.pi / 4 * np.sqrt(8), 2))
