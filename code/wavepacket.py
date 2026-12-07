"""Split-operator time evolution of a Gaussian wavepacket hitting a barrier (hbar = m = 1)."""
import numpy as np

N, x_max = 8192, 204.8                     # grid spacing dx = 0.05
x = np.linspace(-x_max, x_max, N, endpoint=False)
dx = x[1] - x[0]
k = 2 * np.pi * np.fft.fftfreq(N, d=dx)          # wavenumber for each FFT bin

# Barrier: height V0, width w, centered at 0
V0, w = 1.0, 1.0
V = np.where((x >= -w / 2) & (x < w / 2), V0, 0.0)   # 20 grid points wide

# Gaussian packet starting at x0, moving right with mean momentum k0
x0, sigma, k0 = -40.0, 8.0, 1.2                  # mean energy k0^2/2 = 0.72 < V0
psi = np.exp(-((x - x0) ** 2) / (4 * sigma**2) + 1j * k0 * x)
psi /= np.sqrt(np.sum(np.abs(psi) ** 2) * dx)


def evolve(psi, dt, steps):
    half_V = np.exp(-0.5j * V * dt)              # half a step of potential
    full_T = np.exp(-0.5j * k**2 * dt)           # a full step of kinetic energy
    for _ in range(steps):
        psi = half_V * psi
        psi = np.fft.ifft(full_T * np.fft.fft(psi))
        psi = half_V * psi
    return psi


dt = 0.05                                        # time step

if __name__ == "__main__":
    snapshots = {0.0: psi}
    t = 0.0
    for t_next in (25.0, 50.0, 75.0):
        psi = evolve(psi, dt, round((t_next - t) / dt))
        t = t_next
        snapshots[t] = psi

    prob = np.abs(psi) ** 2 * dx
    print(f"total probability  {prob.sum():.6f}")
    print(f"transmitted (x>w/2) {prob[x > w / 2].sum():.4f}")
    print(f"reflected   (x<-w/2) {prob[x < -w / 2].sum():.4f}")

    # Plane-wave formula at the mean energy, for comparison
    E = k0**2 / 2
    kappa = np.sqrt(2 * (V0 - E))
    T = 1 / (1 + V0**2 * np.sinh(kappa * w) ** 2 / (4 * E * (V0 - E)))
    print(f"plane-wave T at E = {E:.2f}: {T:.4f}")
    np.savez("wavepacket_snapshots.npz", x=x, V=V, **{f"t{int(t)}": p for t, p in snapshots.items()})
