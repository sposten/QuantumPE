import numpy as np
import wavepacket as wp     # reuse the grid, barrier and evolve()

for k0 in (0.8, 1.0, 1.2, 1.4, 1.6):
    psi = np.exp(-((wp.x - wp.x0) ** 2) / (4 * wp.sigma**2) + 1j * k0 * wp.x)
    psi /= np.sqrt(np.sum(np.abs(psi) ** 2) * wp.dx)
    psi = wp.evolve(psi, wp.dt, round(110 / k0 / wp.dt))   # long enough to clear the barrier
    T = np.sum(np.abs(psi[wp.x > wp.w / 2]) ** 2) * wp.dx
    print(f"k0 = {k0}: mean energy {k0**2 / 2:.2f}, transmitted {T:.3f}")
