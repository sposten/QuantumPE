"""Regenerate every SVG figure in the Pro Enough Guide to Quantum Mechanics.

Run from the repo root:
    uv run --no-project --with numpy --with matplotlib --with scipy --with sympy \
        python figures/make_figures.py
"""
from pathlib import Path
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))
from bound_states import make_grid, solve  # noqa: E402

BLUE, RED, GREEN, INK = "#2563eb", "#dc2626", "#16a34a", "#0f172a"
ORANGE, PURPLE, GRAY = "#ea580c", "#7c3aed", "#94a3b8"
plt.rcParams.update({
    "svg.fonttype": "none",
    "font.size": 11,
    "axes.labelsize": 11,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "figure.facecolor": "white",
})
W, Hh = 6.5, 3.5

# Exact SI constants (2019) and CODATA values
h = 6.62607015e-34
c = 299792458.0
kB = 1.380649e-23
e = 1.602176634e-19
me = 9.1093837e-31
hbar = h / (2 * np.pi)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / f"{name}.svg")
    plt.close(fig)
    print("wrote", name)


def blackbody():
    lam = np.linspace(50e-9, 3000e-9, 1000)
    T = 5000.0
    planck = 2 * h * c**2 / lam**5 / np.expm1(h * c / (lam * kB * T))
    rj = 2 * c * kB * T / lam**4
    fig, ax = plt.subplots(figsize=(W, Hh))
    ax.plot(lam * 1e9, planck / 1e12, color=BLUE, lw=2.2, label="Planck (what is measured)")
    ax.plot(lam * 1e9, rj / 1e12, color=RED, lw=2, ls="--", label="Rayleigh-Jeans (classical)")
    ax.axvspan(380, 750, color="#fde68a", alpha=0.45, lw=0)
    ax.text(565, 33, "visible", ha="center", color=INK)
    ax.set_ylim(0, 40)
    ax.set_xlim(0, 3000)
    ax.set_xlabel("Wavelength (nm)")
    ax.set_ylabel("Spectral radiance\n(kW per m² per sr per nm)")
    ax.legend(loc="upper right")
    ax.annotate("classical theory blows up\nat short wavelengths", xy=(1060, 36), xytext=(1350, 22),
                arrowprops=dict(arrowstyle="->", color=INK), color=INK)
    save(fig, "fig_blackbody")


def photoelectric():
    f = np.linspace(0, 1.6e15, 400)
    fig, ax = plt.subplots(figsize=(W, Hh))
    for W_eV, col, label in [(2.3, BLUE, "metal A, work function 2.3 eV"),
                             (4.5, RED, "metal B, work function 4.5 eV")]:
        ke = h * f / e - W_eV
        mask = ke >= 0
        ax.plot(f[mask] / 1e15, ke[mask], color=col, lw=2.2, label=label)
        f0 = W_eV * e / h
        ax.plot([f0 / 1e15], [0], "o", color=col)
    ax.set_xlabel("Light frequency (10¹⁵ Hz)")
    ax.set_ylabel("Max electron kinetic energy (eV)")
    ax.set_xlim(0, 1.6)
    ax.set_ylim(0, 4.5)
    ax.text(0.42, 2.55, "slope = h\n(same for every metal)", color=INK)
    ax.text(0.05, 0.35, "below threshold:\nno electrons\nat any brightness", color=INK)
    ax.legend(loc="upper left")
    save(fig, "fig_photoelectric")


def hydrogen_levels():
    fig, ax = plt.subplots(figsize=(W, 3.8))
    E = lambda n: -13.6 / n**2
    for n in range(1, 9):
        ax.hlines(E(n), 0, 10, color=INK, lw=1.4 if n < 5 else 0.8)
        if n < 5:
            ax.text(10.15, E(n), f"n = {n}", va="center", fontsize=10)
    ax.hlines(0, 0, 10, color=GRAY, lw=1, ls=":")
    ax.text(10.15, 0.6, "n = 5, 6, ... crowd up\nbelow 0 eV (ionized)", va="center", fontsize=9, color=INK)
    xs = [1.0, 1.7, 2.4]
    for i, m in enumerate([2, 3, 4]):
        ax.annotate("", xy=(xs[i], E(1)), xytext=(xs[i], E(m)),
                    arrowprops=dict(arrowstyle="->", color=PURPLE, lw=1.6))
    ax.text(2.7, -11.0, "Lyman\n(ultraviolet)", ha="left", color=PURPLE, fontsize=10)
    cols = [RED, "#0891b2", BLUE, "#6d28d9"]
    lams = []
    for i, m in enumerate([3, 4, 5, 6]):
        x = 4.5 + 0.9 * i
        ax.annotate("", xy=(x, E(2)), xytext=(x, E(m)),
                    arrowprops=dict(arrowstyle="->", color=cols[i], lw=1.8))
        lam = 1239.84 / (E(m) - E(2))
        lams.append(lam)
        ax.text(x, E(2) - 0.55, f"{lam:.0f}", ha="center", fontsize=9, color=cols[i])
    ax.text(5.85, -5.8, "Balmer (visible), wavelengths in nm", ha="center", fontsize=10)
    ax.annotate("", xy=(8.3, E(3)), xytext=(8.3, E(5)),
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6))
    ax.annotate("", xy=(8.9, E(3)), xytext=(8.9, E(4)),
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6))
    ax.text(8.6, -1.9, "Paschen\n(infrared)", ha="center", va="top", fontsize=10, color=ORANGE)
    ax.set_xlim(0, 12)
    ax.set_ylim(-14.5, 1.2)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_ylabel("Energy (eV)")
    save(fig, "fig_hydrogen_levels")


def double_slit():
    rng = np.random.default_rng(3)
    lam, d, a, Ls = 1.0, 5.0, 1.0, 1.0
    s = np.linspace(-0.6, 0.6, 2000)  # sin(theta)
    I = np.cos(np.pi * d * s / lam) ** 2 * np.sinc(a * s / lam) ** 2
    p = I / I.sum()
    fig, axes = plt.subplots(1, 4, figsize=(W, 3.0), sharey=True,
                             gridspec_kw=dict(width_ratios=[1, 1, 1, 1.4]))
    for ax, N in zip(axes[:3], [30, 300, 3000]):
        hits = rng.choice(s, size=N, p=p) + rng.normal(0, 0.003, N)
        ax.scatter(rng.uniform(0, 1, N), hits, s=1.5, color=INK)
        ax.set_xticks([])
        ax.set_title(f"{N} electrons", fontsize=10)
        ax.set_xlim(0, 1)
    axes[3].plot(I, s, color=BLUE, lw=1.8, label="both slits open")
    single = np.sinc(a * s / lam) ** 2
    axes[3].plot(0.5 * single, s, color=RED, lw=1.4, ls="--", label="sum of one-slit\npatterns")
    axes[3].set_xticks([])
    axes[3].set_title("predicted |ψ|²", fontsize=10)
    axes[0].set_ylabel("Position on screen")
    axes[0].set_yticks([])
    save(fig, "fig_double_slit")


def box_states():
    L = 1.0
    x = np.linspace(0, L, 400)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(W, 3.8), sharey=True)
    cols = [BLUE, RED, GREEN, PURPLE]
    for n in range(1, 5):
        En = n**2
        psi = np.sqrt(2 / L) * np.sin(n * np.pi * x / L)
        a1.hlines(En, 0, L, color=GRAY, lw=0.8, ls=":")
        a2.hlines(En, 0, L, color=GRAY, lw=0.8, ls=":")
        a1.plot(x, En + 0.9 * psi, color=cols[n - 1], lw=2)
        a2.plot(x, En + 0.9 * psi**2, color=cols[n - 1], lw=2)
        a2.text(1.03, En, f"n={n}", va="center", fontsize=10)
    for ax, t in [(a1, "wavefunction ψₙ(x)"), (a2, "probability density |ψₙ(x)|²")]:
        ax.axvline(0, color=INK, lw=3)
        ax.axvline(L, color=INK, lw=3)
        ax.set_xticks([0, 0.5, 1])
        ax.set_xticklabels(["0", "L/2", "L"])
        ax.set_title(t, fontsize=10)
    a1.set_ylabel("Energy (units of E₁)")
    a1.set_yticks([1, 4, 9, 16])
    save(fig, "fig_box_states")


def finite_well():
    x, dx = make_grid(-3, 3, 2000)
    V0, a = 20.0, 1.0
    V = np.where(np.abs(x) < a, 0.0, V0)
    E, psi = solve(V, dx, 3)
    fig, ax = plt.subplots(figsize=(W, Hh))
    ax.plot(x, V, color=INK, lw=2)
    cols = [BLUE, RED, GREEN]
    for n in range(3):
        sgn = np.sign(psi[n][np.argmax(np.abs(psi[n]))])
        ax.hlines(E[n], -3, 3, color=GRAY, lw=0.8, ls=":")
        ax.plot(x, E[n] + 2.2 * sgn * psi[n], color=cols[n], lw=2, label=f"E{n} = {E[n]:.2f}")
    ax.axvspan(-3, -a, color="#e2e8f0", alpha=0.5, lw=0)
    ax.axvspan(a, 3, color="#e2e8f0", alpha=0.5, lw=0)
    ax.text(-2.0, 21, "classically forbidden", ha="center", fontsize=10)
    ax.text(2.0, 21, "classically forbidden", ha="center", fontsize=10)
    ax.set_ylim(-1, 23)
    ax.set_xlabel("x")
    ax.set_ylabel("Energy")
    ax.legend(loc="center right", fontsize=9, bbox_to_anchor=(1.0, 0.55))
    save(fig, "fig_finite_well")
    return E


def tunneling_width():
    d = np.linspace(0, 10, 400)  # angstroms
    fig, ax = plt.subplots(figsize=(W, Hh))
    for dV, col in [(1.0, GREEN), (4.0, BLUE), (10.0, RED)]:
        kappa = np.sqrt(2 * me * dV * e) / hbar
        T = np.exp(-2 * kappa * d * 1e-10)
        ax.semilogy(d, T, color=col, lw=2.2, label=f"barrier {dV:g} eV above the electron")
    ax.set_xlabel("Barrier width (Å, 1 Å = 0.1 nm)")
    ax.set_ylabel("Tunneling probability\n(approx. e^(−2κd))")
    ax.set_ylim(1e-14, 1.5)
    ax.legend(loc="lower left")
    save(fig, "fig_tunneling_width")


def harmonic():
    from numpy.polynomial.hermite import hermval
    from math import factorial, pi
    x = np.linspace(-4.5, 4.5, 600)
    fig, ax = plt.subplots(figsize=(W, 3.8))
    ax.plot(x, 0.5 * x**2, color=INK, lw=2)
    cols = [BLUE, RED, GREEN, PURPLE]
    for n in range(4):
        coeffs = [0] * n + [1]
        psi = hermval(x, coeffs) * np.exp(-x**2 / 2) / np.sqrt(2**n * factorial(n) * np.sqrt(pi))
        En = n + 0.5
        xt = np.sqrt(2 * En)
        ax.hlines(En, -xt, xt, color=GRAY, lw=0.8, ls=":")
        ax.plot(x, En + 0.75 * psi, color=cols[n], lw=2)
        ax.text(4.6, En, f"n={n}, E={En:g} ħω", va="center", fontsize=9)
    ax.set_ylim(0, 5)
    ax.set_xlim(-4.5, 6.6)
    ax.set_xlabel("x (units of √(ħ/mω))")
    ax.set_ylabel("Energy (units of ħω)")
    save(fig, "fig_harmonic")


def hydrogen_radial():
    r = np.linspace(0, 50, 3000)
    R = {
        "1s": 2 * np.exp(-r),
        "2s": (1 / np.sqrt(2)) * (1 - r / 2) * np.exp(-r / 2),
        "2p": (1 / (2 * np.sqrt(6))) * r * np.exp(-r / 2),
        "3s": (2 / (3 * np.sqrt(3))) * (1 - 2 * r / 3 + 2 * r**2 / 27) * np.exp(-r / 3),
        "3p": (8 / (27 * np.sqrt(6))) * r * (1 - r / 6) * np.exp(-r / 3),
        "3d": (4 / (81 * np.sqrt(30))) * r**2 * np.exp(-r / 3),
    }
    dr = r[1] - r[0]
    fig, axes = plt.subplots(1, 3, figsize=(W, 2.9), sharey=True)
    groups = [["1s"], ["2s", "2p"], ["3s", "3p", "3d"]]
    cols = {"s": BLUE, "p": RED, "d": GREEN}
    for ax, grp in zip(axes, groups):
        for name in grp:
            P = r**2 * R[name] ** 2
            assert abs(P.sum() * dr - 1) < 1e-3, name
            ax.plot(r, P, color=cols[name[1]], lw=2, label=name)
        ax.legend(fontsize=9, loc="upper right")
        ax.set_xlabel("r (Bohr radii)")
        ax.set_xlim(0, 25)
    axes[0].set_ylabel("Radial probability r²|R|²")
    save(fig, "fig_hydrogen_radial")


def double_well():
    x, dx = make_grid(-8, 8, 3000)
    a, V0 = 2.0, 4.0
    V = V0 * (x**2 - a**2) ** 2 / a**4
    E, psi = solve(V, dx, 2)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(W, 3.2), sharey=True)
    for ax in (a1, a2):
        ax.plot(x, V, color=INK, lw=2)
        ax.set_xlim(-4, 4)
        ax.set_ylim(0, 6)
        ax.set_xlabel("x")
    s0 = np.sign(psi[0][len(x) // 2])
    s1 = np.sign(psi[1][np.argmax(x > a)])
    a1.plot(x, E[0] + 1.5 * s0 * psi[0], color=BLUE, lw=2, label=f"E0 = {E[0]:.4f} (even)")
    a1.plot(x, E[1] + 1.5 * s1 * psi[1], color=RED, lw=2, label=f"E1 = {E[1]:.4f} (odd)")
    a1.legend(fontsize=8.5, loc="upper center")
    a1.set_ylabel("Energy")
    left = (s0 * psi[0] - s1 * psi[1]) / np.sqrt(2)
    a2.plot(x, E[0] + 1.5 * left, color=GREEN, lw=2, label="(ψ0 − ψ1)/√2:\nsits in the left well")
    a2.legend(fontsize=8.5, loc="upper center")
    save(fig, "fig_double_well")


def wavepacket():
    import runpy
    import os
    cwd = os.getcwd()
    os.chdir(HERE.parent / "code")
    try:
        runpy.run_path("wavepacket.py", run_name="__main__")
        data = np.load("wavepacket_snapshots.npz")
    finally:
        os.chdir(cwd)
    x, V = data["x"], data["V"]
    fig, axes = plt.subplots(4, 1, figsize=(W, 4.6), sharex=True)
    for ax, key, t in zip(axes, ["t0", "t25", "t50", "t75"], [0, 25, 50, 75]):
        p = np.abs(data[key]) ** 2
        ax.fill_between(x, 0, V * 1.1 * p.max(), color=GRAY, alpha=0.8, lw=0)
        ax.plot(x, p, color=BLUE, lw=1.6)
        ax.set_ylim(0, 1.1 * p.max())
        ax.set_yticks([])
        ax.text(-78, 0.75 * p.max(), f"t = {t}", fontsize=10)
    axes[-1].set_xlim(-80, 80)
    axes[-1].set_xlabel("x (barrier in gray at x = 0)")
    axes[1].set_ylabel("|ψ(x,t)|²", labelpad=10)
    save(fig, "fig_wavepacket")


def chsh():
    d = np.linspace(-np.pi, np.pi, 500)
    fig, ax = plt.subplots(figsize=(W, Hh))
    ax.plot(np.degrees(d), np.cos(d), color=BLUE, lw=2.2, label="quantum: E = cos(Δ)")
    ax.plot(np.degrees(d), 1 - 2 * np.abs(d) / np.pi, color=RED, lw=2, ls="--",
            label="best simple local model: E = 1 − 2|Δ|/π")
    ax.axvline(45, color=GRAY, lw=1, ls=":")
    ax.axvline(-45, color=GRAY, lw=1, ls=":")
    ax.axvline(135, color=GRAY, lw=1, ls=":")
    ax.text(47, -0.95, "±45° and 135°:\nthe CHSH angles", fontsize=9)
    ax.set_xlabel("Angle between Alice's and Bob's settings, Δ (degrees)")
    ax.set_ylabel("Correlation E")
    ax.set_xticks([-180, -135, -90, -45, 0, 45, 90, 135, 180])
    ax.set_ylim(-1.1, 1.52)
    ax.set_yticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    ax.legend(loc="upper left", fontsize=9)
    save(fig, "fig_chsh")


if __name__ == "__main__":
    blackbody()
    photoelectric()
    hydrogen_levels()
    double_slit()
    box_states()
    print("finite well energies:", finite_well())
    tunneling_width()
    harmonic()
    hydrogen_radial()
    double_well()
    wavepacket()
    chsh()
