# QuantumPE — The "Pro Enough" Guide to Quantum Mechanics

An honest, friendly, math-as-needed introduction to quantum mechanics for students and young engineers, from the blackbody to Bell tests to a qubit simulator you build yourself in Python.

## Files in This Repository

- **[`pro-enough-quantum-mechanics-guide.md`](pro-enough-quantum-mechanics-guide.md)** — Full Markdown source (with math, Mermaid diagrams, tables, and exercises).
- **[`pro-enough-quantum-mechanics-guide.html`](pro-enough-quantum-mechanics-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-quantum-mechanics-guide.pdf`](pro-enough-quantum-mechanics-guide.pdf)** — Ready-to-share PDF version.
- **[`code/`](code/)** — The "Build a Quantum Lab in Python" files from Part 5: finite-difference eigensolver, double wells, split-operator wavepacket, state-vector qubit simulator, CHSH Bell test, Deutsch-Jozsa and Grover.
- **[`figures/`](figures/)** — SVG figures plus `make_figures.py`, which regenerates all of them.

## What's Inside

1. **Part 1: Why Classical Physics Broke** — The 90-second history (Planck to Bell), setting up Python with `uv`, blackbody radiation and the ultraviolet catastrophe, the photoelectric effect and photons, atomic spectra and Bohr's model, de Broglie matter waves, and the double-slit experiment.
2. **Part 2: The Math Toolkit, Done Kindly** — Complex numbers, vectors and inner products, matrices and eigenvalues, the wavefunction and the Born rule, and the time-dependent and time-independent Schrödinger equations.
3. **Part 3: The Classic Problems** — Particle in a box, the finite well, tunneling (flash memory and the STM), the harmonic oscillator, the hydrogen atom qualitatively, operators and commutators, and the uncertainty principle without mysticism.
4. **Part 4: Spin, Qubits and Entanglement** — Stern-Gerlach and spin, Dirac notation and qubits, measurement and a fair tour of the interpretations, entanglement and no-signaling, Bell's inequality and CHSH, gates and circuits, Deutsch-Jozsa and Grover, and why error correction is the hard part.
5. **Part 5: Hands-On: Build a Quantum Lab in Python** — A bound-state solver checked against the box, harmonic and double wells with tunnel splitting, split-operator time evolution, a wavepacket tunneling movie, a state-vector qubit simulator, a simulated Bell test that violates CHSH, and two tiny quantum algorithms.
6. **Part 6: Quantum in the Real World** — Lasers, LEDs and transistors, MRI and atomic clocks, quantum key distribution, common myths, and a "My answer is wrong, now what?" playbook.
7. **Appendix A:** The "Pro Enough" Quantum Cheat Sheet (constants, formulas, gates, Python snippets, Greek letters).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (textbooks, courses, simulators and communities).
10. **Appendix D:** Answers to the Try It Yourself problems.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py ~/Claude/QuantumPE/pro-enough-quantum-mechanics-guide.md
```

To regenerate the figures (from the repo root):

```bash
uv run --no-project --with numpy --with matplotlib --with scipy --with sympy python figures/make_figures.py
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-quantum-mechanics-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
