# The "Pro Enough" Guide to Quantum Mechanics

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Quantum mechanics has a reputation problem. Half the internet says it is so weird that nobody understands it, and the other half uses the word "quantum" to sell water filters and self-help courses. Both are bad news for a student who just wants to know how the thing actually works. The truth is calmer: quantum mechanics is the most precisely tested theory people have ever built, it runs on math you can learn, and it is the reason your phone, your LED desk lamp and the GPS in your car work at all.

This guide is for students and young engineers who have algebra and trigonometry under their belt and maybe a semester of calculus. If derivatives and integrals still feel shaky, keep *The "Pro Enough" Guide to Calculus* nearby; if forces, energy and waves are fuzzy, *The "Pro Enough" Guide to Physics* covers them. Everything else, including complex numbers, vectors, matrices and eigenvalues, we build here, kindly and only as far as we need.

**Pro enough, for quantum mechanics, means this:** you can read a wavefunction and a ket without flinching, set up the standard problems (a particle in a box, a barrier, an oscillator, a qubit), solve the easy ones by hand, check them with a few lines of Python, and tell a real quantum claim from a marketing one. You will not finish this guide able to do research in quantum field theory. You will finish it able to sit in an upper-level class, read a quantum computing tutorial, or argue with a friend about Schrödinger's cat, and know what you're talking about.

The guide has six parts. **Part 1** tells the story of how classical physics broke and what replaced it. **Part 2** is the math toolkit. **Part 3** solves the classic problems: boxes, wells, tunneling, oscillators and hydrogen, then the uncertainty principle. **Part 4** moves to spin, qubits, measurement and entanglement, including a Bell test and the basics of quantum computing. **Part 5** is the running project, **"Build a Quantum Lab in Python"**: a Schrödinger equation solver for bound states, a movie of a wavepacket tunneling through a wall, and a small qubit simulator that violates a Bell inequality and runs two famous quantum algorithms. **Part 6** visits the real world (lasers, LEDs, transistors, MRI, atomic clocks, quantum cryptography), busts the common myths, and ends with a playbook for when your answer comes out wrong.

Every section ends with a **Try It Yourself** box. Answers are in Appendix D. Do them; quantum mechanics is learned with a pencil, not by reading.

*Last updated: December 2026. Quantum computing hardware moves fast and press releases move faster: double-check any qubit counts, error rates or "advantage" claims against the original papers before you repeat them.*

---

## Part 1: Why Classical Physics Broke

By 1890 many physicists felt their subject was nearly finished. Newton's mechanics explained planets and pendulums, Maxwell's equations explained light, and thermodynamics explained engines. Then a handful of stubborn experiments refused to fit. This part walks through those experiments, because every strange rule in quantum mechanics was forced on people by data, not dreamed up for fun.

### 1. Why Quantum Mechanics? (And the 90-Second History)

#### Why You'll Actually Want to Know It

Quantum mechanics is the operating manual for anything small: electrons, atoms, molecules, photons, and the crystals and chips built from them. If you work on semiconductors, lasers, sensors, batteries, solar cells, chemistry, MRI, or quantum computing, it is your daily bread. Even if you don't, it is the deepest layer of the physics stack, and knowing roughly how it works makes you much harder to fool.

Here is the core idea in one paragraph. In classical physics a particle has a definite position and velocity at every moment, and if you know them now you can predict them forever. In quantum mechanics a particle is described by a **wavefunction**, a wave of complex numbers spread out in space. The wave evolves smoothly and predictably by the **Schrödinger equation**. When you measure something, you get one definite result, and the wavefunction tells you only the **probabilities** of each possible result. Energies of trapped particles come in discrete steps (they are **quantized**), waves can leak through walls (**tunneling**), and two particles can share one wavefunction in a way no classical description can copy (**entanglement**). That is the whole show. The rest is details, and the details are where the fun is.

#### The 90-Second History

1. **1900, Max Planck.** To fit the measured glow of hot objects, Planck assumed that energy is exchanged with light in lumps of size $E = hf$. He considered it a mathematical trick.
2. **1905, Albert Einstein.** Einstein took the lumps seriously: light itself comes in quanta, later called **photons**. This explained the photoelectric effect and earned his Nobel Prize (1921).
3. **1913, Niels Bohr.** Bohr's model of hydrogen let electrons sit only in certain orbits and explained hydrogen's spectral lines. It was half right and fully inspiring.
4. **1922, Stern and Gerlach.** Silver atoms in a magnetic field split into two beams, not a smear. Something inside was quantized in direction; we now call it **spin**.
5. **1924, Louis de Broglie.** If light waves act like particles, maybe particles act like waves, with wavelength $\lambda = h/p$. Electron diffraction confirmed it in 1927 (Davisson and Germer; G. P. Thomson).
6. **1925 to 1927, the theory arrives.** Heisenberg's matrix mechanics (1925), Schrödinger's wave equation (1926), Born's probability rule (1926), Heisenberg's uncertainty principle (1927), and Dirac's unification. Modern quantum mechanics is basically finished by 1930.
7. **1964 to today, the strange parts get tested.** John Bell shows that entanglement makes predictions no "hidden variable" theory can match. Experiments by Clauser (1972), Aspect (1982) and Zeilinger's group, and finally loophole-free tests in 2015, side with quantum mechanics. The 2022 Nobel Prize went to Aspect, Clauser and Zeilinger for this work, and the 2025 prize went to Clarke, Devoret and Martinis for showing in the 1980s that a whole superconducting circuit can tunnel and have quantized energy levels, the ancestor of today's superconducting qubits.

```mermaid
flowchart LR
    A["1900 Planck: E = hf"] --> B["1905 Einstein: photons"]
    B --> C["1913 Bohr: quantized orbits"]
    C --> D["1924 de Broglie: matter waves"]
    D --> E["1925-27 Heisenberg, Schrodinger, Born"]
    E --> F["1964 Bell: a testable inequality"]
    F --> G["1982-2015 Bell tests close loopholes"]
    G --> H["Today: lasers, chips, qubits"]
```

Each big idea gets a picture, the equation, a worked example and a few lines of Python. When this guide gives the engineer's version instead of the full proof, it says so and points to Appendix C.

> [!NOTE]
> **About that "nobody understands quantum mechanics" line.** People can calculate with quantum mechanics extremely well; predictions for some quantities match experiment to better than one part in a billion. What people still debate is what the wavefunction *is*. You can be pro enough at the first without settling the second (Section 22).

> **Try It Yourself (5 mins):** Planck's constant is exactly $h = 6.62607015 \times 10^{-34}\ \text{J·s}$. A green laser pointer emits light at 532 nm, so its frequency is $f = c/\lambda$. Compute the energy of one green photon in joules and in electronvolts ($1\ \text{eV} = 1.602176634 \times 10^{-19}\ \text{J}$). Then estimate how many photons per second a 1 mW pointer emits.

### 2. Setting Up Your Quantum Lab

#### Why Bother With Code?

Quantum mechanics produces equations that are easy to write and hard to solve by hand. A computer turns "I can't integrate that" into "here's the picture." Every working physicist leans on numerics, and you'll get a feel for wavefunctions much faster by watching them move than by staring at symbols.

#### One-Time Setup

The hands-on language is **Python 3** with four libraries: **NumPy** (arrays and linear algebra), **SciPy** (eigenvalue solvers and more), **matplotlib** (plots) and **SymPy** (symbolic algebra). The least painful way to get them in 2026 is `uv`, a fast Python package manager that can fetch Python itself. If terminals are new to you, *The "Pro Enough" New User's Guide to Linux* covers the basics (the same commands work on macOS, and in WSL or PowerShell on Windows).

```bash
# Install uv once (macOS / Linux); see docs.astral.sh/uv for Windows
curl -LsSf https://astral.sh/uv/install.sh | sh

# Make a folder for the lab and check that everything imports
mkdir -p ~/quantum-lab && cd ~/quantum-lab
uv run --no-project --with numpy --with scipy --with matplotlib --with sympy \
    python -c "import numpy, scipy, matplotlib, sympy; print('ready')"
```

From now on, to run a script called `box.py` you type:

```bash
uv run --no-project --with numpy --with scipy --with matplotlib --with sympy python box.py
```

That's a mouthful, so make an alias in your shell profile: `alias qpy='uv run --no-project --with numpy --with scipy --with matplotlib --with sympy python'`. Then `qpy box.py` does the job. If you prefer notebooks, `uv run --with jupyter --with numpy --with scipy --with matplotlib jupyter lab` opens JupyterLab in your browser.

**Also handy:** Desmos or GeoGebra for slider-driven graphs, Wolfram Alpha for checking integrals and small eigenvalue problems, Quirk (algassert.com/quirk) for drag-and-drop quantum circuits, and Qiskit (IBM) or Cirq (Google), the professional quantum frameworks. We'll build our own tiny simulator first so you know what they do inside.

#### Units: Pick Ones That Don't Hurt

Quantum numbers in SI units are tiny and awkward: an electron's mass is about $9.109 \times 10^{-31}$ kg. Two tricks keep you sane:

- For atoms and light, use **electronvolts** (eV) for energy and **nanometers** (nm) for length. One shortcut covers most photon problems: $hc \approx 1239.84\ \text{eV·nm}$, so a photon's energy in eV is about $1240/\lambda$ with $\lambda$ in nm.
- For simulations, use units where $\hbar = m = 1$ (Part 5). Every equation loses its clutter, and you convert back at the end if you need real numbers.

Here $\hbar$ ("h-bar") is $h/2\pi$, about $1.0546 \times 10^{-34}$ J·s. It shows up whenever angular frequency $\omega = 2\pi f$ appears, which in quantum mechanics is almost always.

> **Try It Yourself (5 mins):** Install `uv`, run the import check above, then save this as `photon.py` and run it.
> ```python
> h = 6.62607015e-34          # J s, exact
> c = 299792458.0             # m/s, exact
> eV = 1.602176634e-19        # J, exact
> for nm in (405, 532, 650):
>     E = h * c / (nm * 1e-9)
>     print(f"{nm} nm photon: {E:.3e} J = {E / eV:.3f} eV")
> ```
> Check that the results match the $1240/\lambda$ shortcut.

### 3. Blackbody Radiation: The Ultraviolet Catastrophe

#### Why It Matters

Heat a poker and it glows dull red, then orange, then yellow-white. The color of that glow depends only on temperature, not on what the object is made of, which is why astronomers can read a star's surface temperature from its color. Explaining that glow broke classical physics, and the fix introduced Planck's constant, the number that sets the scale of everything quantum.

#### The Idea

A **blackbody** is an ideal object that absorbs all light falling on it and, when hot, emits a spectrum fixed by temperature alone. A small hole in a hot oven is a near-perfect one. Classical physics treated the light inside the oven as a collection of standing waves (modes) and gave each mode the same average energy, $k_B T$, where $k_B$ is Boltzmann's constant. The trouble: there are more and more modes at shorter wavelengths, without limit. Give each one $k_B T$ and the predicted brightness shoots to infinity in the ultraviolet. This is the **Rayleigh-Jeans law**, and its failure got a dramatic name: the **ultraviolet catastrophe**.

Planck's fix was to say that a mode of frequency $f$ can only hold energy in whole multiples of $hf$. A high-frequency mode needs a big lump just to get started, and at temperature $T$ the oven rarely has enough to spare, so those modes stay mostly empty. The spectrum turns over and falls to zero at short wavelengths, matching experiment perfectly.

![Planck's law and the Rayleigh-Jeans law for a 5000 K blackbody. The classical curve shoots upward at short wavelengths while Planck's curve peaks near 580 nm and falls to zero.](figures/fig_blackbody.svg)

*Figure 1. A 5000 K blackbody. Classical physics (red dashed) predicts infinite brightness at short wavelengths; Planck's quantized version (blue) matches what is measured.*

#### The Equation

Planck's law for spectral radiance (power per area, per solid angle, per wavelength) is

$$
B_\lambda(T) = \frac{2hc^2}{\lambda^5}\,\frac{1}{e^{hc/(\lambda k_B T)} - 1}
$$

When $hc/\lambda \ll k_B T$ (long wavelengths), $e^x - 1 \approx x$ and you recover the classical result $2ck_BT/\lambda^4$. The quantum correction only bites when a photon's energy is comparable to $k_B T$. That's a pattern you'll see again and again: **quantum effects matter when the energy steps are not small compared with the energy available.**

Two handy results fall out of Planck's law. **Wien's displacement law** says the peak wavelength is $\lambda_{\text{max}} = b/T$ with $b \approx 2.898 \times 10^{-3}\ \text{m·K}$. The **Stefan-Boltzmann law** says total power per area is $\sigma T^4$, with $\sigma \approx 5.670 \times 10^{-8}\ \text{W/(m}^2\text{K}^4)$.

#### Worked Example

**Where does the Sun's spectrum peak?** The Sun's surface is about 5772 K.

$$
\lambda_{\text{max}} = \frac{2.898 \times 10^{-3}\ \text{m·K}}{5772\ \text{K}} \approx 5.02 \times 10^{-7}\ \text{m} = 502\ \text{nm}
$$

That's blue-green, right in the middle of the band our eyes evolved to see. A person at about 310 K peaks near $9.3\ \mu\text{m}$, in the infrared, which is why thermal cameras work in the 8 to 14 μm band.

#### In Code

```python
import numpy as np

h, c, kB = 6.62607015e-34, 299792458.0, 1.380649e-23   # exact SI values


def planck(lam, T):
    return 2 * h * c**2 / lam**5 / np.expm1(h * c / (lam * kB * T))


lam = np.linspace(100e-9, 3000e-9, 200_000)
for T in (3000, 5772):
    peak = lam[np.argmax(planck(lam, T))]
    print(f"T = {T} K: peak at {peak * 1e9:.0f} nm, Wien says {2.898e-3 / T * 1e9:.0f} nm")
```

```text
T = 3000 K: peak at 966 nm, Wien says 966 nm
T = 5772 K: peak at 502 nm, Wien says 502 nm
```

(`np.expm1(x)` computes $e^x - 1$ accurately even when $x$ is tiny.)

> **Try It Yourself (5 mins):** An incandescent bulb filament runs near 2800 K. Where is its peak wavelength? Is most of its output visible or infrared? Then modify the code to plot `planck(lam, 2800)` with matplotlib and shade 380 to 750 nm.

### 4. The Photoelectric Effect: Light Comes in Lumps

#### Why It Matters

Shine light on a clean metal and electrons can pop out. That's how old phototubes and photomultipliers work, and the same physics (one photon, one electron) underlies every camera sensor and solar cell. The details of this effect are what convinced physicists that light is made of particles.

#### What Classical Physics Expected, and What Happened

If light is a continuous wave, brighter light carries more energy, so it should knock electrons out harder, and even dim red light should eventually eject electrons if you wait long enough for energy to build up. Experiments said otherwise:

- Below a certain **threshold frequency**, no electrons come out at all, however bright the light.
- Above it, electrons come out **immediately**, even in very dim light.
- The **maximum kinetic energy** of the electrons depends on the light's frequency, not its brightness. Brighter light just means more electrons.

Einstein's 1905 explanation: light arrives as photons of energy $hf$. One photon gives all its energy to one electron. The electron spends at least the metal's **work function** $W$ (the energy that binds it to the surface) to escape and keeps the rest as kinetic energy:

$$
K_{\text{max}} = hf - W
$$

Brightness is the number of photons, which sets how many electrons come out, not how fast. A red photon with $hf < W$ can't free an electron no matter how many of its friends show up, because electrons almost never absorb two photons at once at ordinary intensities.

![Maximum electron kinetic energy versus light frequency for two metals. Each line has slope h and starts at that metal's threshold frequency.](figures/fig_photoelectric.svg)

*Figure 2. Einstein's prediction: straight lines with the same slope $h$ for every metal, shifted by each metal's work function. Robert Millikan measured exactly this (published 1916), even though he had hoped to disprove it.*

#### Worked Example

**Violet light (400 nm) hits a metal with $W = 2.30$ eV. What is the fastest electron's energy, and what reverse voltage stops it?**

1. Photon energy: $E = hc/\lambda = 1239.84\ \text{eV·nm} / 400\ \text{nm} = 3.10$ eV.
2. Leftover kinetic energy: $K_{\text{max}} = 3.10 - 2.30 = 0.80$ eV.
3. An electron with 0.80 eV of kinetic energy is stopped by a 0.80 V opposing voltage (that's what an electronvolt means). So the **stopping voltage** is 0.80 V.
4. Threshold wavelength: $\lambda_0 = 1239.84/2.30 \approx 539$ nm. Green light at 532 nm just barely works; red light at 650 nm never does.

#### The Photon in a Sentence

A photon has energy $E = hf$ and momentum $p = h/\lambda = E/c$. It has no mass, always moves at $c$, and is absorbed or emitted whole. That doesn't mean light is "really" a stream of little bullets; Section 7 will show it's both less and more than that.

> **Try It Yourself (5 mins):** (a) A metal emits electrons only for light shorter than 270 nm. What is its work function in eV? (b) UV light at 200 nm hits it. What stopping voltage do you need? (c) Check both with three lines of Python.

### 5. Atomic Spectra: Why Atoms Only Sing Certain Notes

#### Why It Matters

Pass the light from a neon sign or a sodium street lamp through a prism and you don't get a rainbow. You get a few sharp colored lines, a fingerprint unique to each element. That's how we know what stars are made of, how a spectrometer identifies a gas, and why a sodium lamp is orange. Classical physics couldn't explain why the lines are sharp, or why atoms exist at all.

#### The Classical Problem

Picture hydrogen as a tiny solar system: an electron circling a proton. Maxwell's equations say an accelerating charge radiates, and a circling electron is always accelerating. It should spiral into the proton in roughly ten trillionths of a second, emitting a smear of colors on the way. Atoms are stable, and they emit only certain colors. Two strikes.

#### Bohr's Stepping Stone

In 1913 Bohr simply declared that the electron can only occupy certain orbits, labeled $n = 1, 2, 3, \dots$, and that it doesn't radiate while in one. Light is emitted only when the electron jumps from a higher level to a lower one, and the photon carries the difference. For hydrogen the allowed energies are

$$
E_n = -\frac{13.6\ \text{eV}}{n^2}, \qquad n = 1, 2, 3, \dots
$$

The minus sign means "bound": it takes 13.6 eV to pull the electron out of the ground state ($n=1$) completely. A jump from level $m$ down to level $n$ emits a photon of energy $E_m - E_n$.

![Energy level diagram of hydrogen with arrows for the Lyman series to n = 1, the Balmer series to n = 2 at 656, 486, 434 and 410 nm, and the Paschen series to n = 3.](figures/fig_hydrogen_levels.svg)

*Figure 3. Hydrogen's energy levels. Jumps down to $n=2$ (the Balmer series) land in visible light; jumps to $n=1$ are ultraviolet and jumps to $n=3$ are infrared.*

#### Worked Example

**What color is the $3 \to 2$ jump in hydrogen?**

1. $E_3 = -13.6/9 = -1.511$ eV, and $E_2 = -13.6/4 = -3.400$ eV.
2. Photon energy: $\Delta E = -1.511 - (-3.400) = 1.889$ eV.
3. Wavelength: $\lambda = 1239.84/1.889 \approx 656$ nm. Deep red.

That's the famous **hydrogen-alpha** line, the red glow in photos of star-forming nebulae.

#### What Bohr Got Right and Wrong

Bohr got the energies of hydrogen right and introduced the key idea of **quantized energy levels** with **transitions** between them. He got the picture wrong: electrons don't travel in neat circular orbits, and his model fails for every atom with more than one electron. The Schrödinger equation (Section 12) reproduces his energies without his ad hoc rules and explains much more. Think of Bohr's model as scaffolding: useful for getting the building up, then taken down. Section 17 shows the real hydrogen atom.

> **Try It Yourself (10 mins):** (a) Compute the wavelength of the $4 \to 2$ line by hand. (b) Write a Python loop that prints every hydrogen line with $\lambda$ between 380 and 750 nm for upper levels up to $n=10$. How many visible lines are there? (c) What is the shortest wavelength any hydrogen line can have? (Hint: $n=\infty \to 1$.)

### 6. Matter Waves: de Broglie's Bold Guess

#### Why It Matters

Electron microscopes resolve single atoms because electrons have wavelengths far shorter than visible light. Chips are inspected with electron beams, crystal structures are mapped with electron and neutron diffraction, and the whole Schrödinger equation is built on the idea that matter is wavy. That idea started as a guess in a PhD thesis.

#### The Idea

Light, which everyone agreed was a wave, turned out to have particle properties: $E = hf$ and $p = h/\lambda$. In 1924 Louis de Broglie flipped it around: maybe particles have wave properties, with a wavelength set by their momentum,

$$
\lambda = \frac{h}{p} = \frac{h}{mv}
$$

The bigger the momentum, the shorter the wavelength. For everyday objects $h$ is so tiny that the wavelength is absurdly small and no experiment could ever see it. For electrons it lands right around the spacing between atoms in a crystal, so a crystal acts as a diffraction grating for electrons. In 1927 Davisson and Germer saw exactly that, bouncing electrons off nickel.

A convenient form for a particle accelerated from rest through a voltage $V$: its kinetic energy is $eV = p^2/2m$, so $p = \sqrt{2meV}$ and $\lambda = h/\sqrt{2meV}$.

#### Worked Examples

**An electron accelerated through 100 V.**

$$
\lambda = \frac{6.626 \times 10^{-34}}{\sqrt{2 (9.109 \times 10^{-31})(1.602 \times 10^{-19})(100)}} \approx 1.23 \times 10^{-10}\ \text{m}
$$

That's 0.123 nm, about the size of an atom. (A handy shortcut: $\lambda \approx 1.226/\sqrt{V}$ nm for non-relativistic electrons.)

**A 145 g baseball at 40 m/s.** $p = 5.8$ kg·m/s, so $\lambda = 6.626 \times 10^{-34}/5.8 \approx 1.1 \times 10^{-34}$ m. That's about $10^{-19}$ times smaller than a proton. Nobody will ever diffract a baseball, which is why your intuition, trained on baseballs, never needed quantum mechanics.

> [!TIP]
> **When does an object act quantum?** Compare its de Broglie wavelength with the size of whatever it's moving through or confined in. Wavelength comparable to the slits, the crystal spacing or the box? Expect wave behavior. Wavelength a trillion times smaller? Classical physics is fine.

Neutrons, atoms and even molecules of about two thousand atoms have been diffracted. There's no known size limit in principle; in practice big objects are hard to isolate (Section 22, **decoherence**).

> **Try It Yourself (5 mins):** (a) Find the de Broglie wavelength of a neutron ($m \approx 1.675 \times 10^{-27}$ kg) moving at 2200 m/s, the standard "thermal neutron" speed. Compare it with typical atomic spacings (0.1 to 0.5 nm). (b) What voltage gives an electron a wavelength of 0.005 nm, the scale used in transmission electron microscopes? Is the non-relativistic formula still trustworthy there? (Compare the kinetic energy with the electron's rest energy, 511 keV.)

### 7. The Double-Slit Experiment

#### Why It Matters

Richard Feynman called the double-slit experiment a phenomenon that holds the central mystery of quantum mechanics. It shows wave behavior and particle behavior in the same setup, and it is the cleanest way to see what the wavefunction means.

#### The Setup

Send a beam at a barrier with two narrow slits, and put a screen behind it.

- **Water waves** go through both slits, and the two outgoing waves overlap. Where crests meet crests, you get big waves; where crests meet troughs, they cancel. The screen shows a pattern of bright and dark bands, called **interference fringes**. Bright fringes appear where the path difference from the two slits is a whole number of wavelengths: $d \sin\theta = m\lambda$.
- **Paintballs** go through one slit or the other. The screen shows two blobs, each the shadow of one slit. No fringes.

Now send electrons, **one at a time**, slowly enough that only one is in the apparatus at once. Each electron lands at a single spot on the detector, like a paintball. But after thousands of them, the spots build up the interference pattern of a wave, including dark bands where *no* electrons land, even though each slit alone would send electrons there.

![Electron detection spots accumulating on a screen: 30 random-looking dots, then 300 with bands starting to show, then 3000 forming a clear interference pattern, beside the predicted probability curve.](figures/fig_double_slit.svg)

*Figure 4. Simulated single-electron hits. Each electron lands at one spot, but the spots follow the wave's interference pattern (blue). The red dashed curve is what you'd get if each electron went through one slit or the other.*

#### What It Means

Here is the quantum account, without mysticism:

1. Each electron is described by a wavefunction $\psi$ that passes through **both** slits.
2. The two parts of $\psi$ add up at the screen, as amplitudes, and can cancel.
3. The probability of detecting the electron at a spot is $|\psi|^2$ there (the **Born rule**, Section 11).
4. Each detection is a single, random event drawn from that probability distribution.

The critical step is that amplitudes add, then you square. With amplitudes $\psi_1$ and $\psi_2$ from the two slits,

$$
P = |\psi_1 + \psi_2|^2 = |\psi_1|^2 + |\psi_2|^2 + 2\,\text{Re}(\psi_1^*\psi_2)
$$

The last term is the interference term. It can be negative, which is how dark fringes happen. Classical probabilities can only add, $P = P_1 + P_2$; there is no way to get less by opening a second slit.

#### "Which Way?" Kills the Pattern

Put a detector at the slits that records which slit each electron used, and the fringes vanish: you get the two-blob pattern. This is not because the detector "disturbs" the electron in some clumsy way (though it may). It's deeper: if *any* record of the path exists anywhere, even in principle, the two parts of the wavefunction are tagged as different and no longer interfere. The interference term needs the two paths to be indistinguishable. This idea, that information leaking to the environment destroys interference, is the heart of **decoherence**, and it's the main enemy of quantum computers (Section 27).

> [!CAUTION]
> **The observer isn't a person.** "Observation" in quantum mechanics means any physical interaction that records information: a photon scattering off the electron, a stray air molecule, a detector click. No consciousness required. Section 38 busts this myth properly.

#### Worked Example

**Fringe spacing.** Electrons at 50 kV have $\lambda \approx 5.4$ pm (relativistically corrected). With slits $d = 1\ \mu\text{m}$ apart and a screen $L = 1$ m away, the fringe spacing for small angles is

$$
\Delta y = \frac{\lambda L}{d} = \frac{5.4 \times 10^{-12} \times 1}{1 \times 10^{-6}} = 5.4\ \mu\text{m}
$$

Tiny, which is why electron interference experiments use electron optics to magnify the pattern.

> **Try It Yourself (10 mins):** (a) Red laser light (650 nm) passes two slits 0.25 mm apart onto a wall 3 m away. How far apart are the bright fringes? You can do this one for real with a laser pointer and a slide of slits from a physics kit (never look into the beam). (b) In Python, plot $|\psi_1 + \psi_2|^2$ and $|\psi_1|^2 + |\psi_2|^2$ for $\psi_{1,2} = e^{\pm i k d \sin\theta / 2}$ with $kd = 20$ and $\theta$ from $-0.5$ to $0.5$ rad. Where does the interference term vanish on average?

## Part 2: The Math Toolkit, Done Kindly

Quantum mechanics is written in the language of linear algebra with complex numbers. That sounds scarier than it is. You need about five ideas: complex numbers, vectors, inner products, matrices, and eigenvalues. This part gives you each one with a picture, a worked example and a few lines of NumPy, then uses them to state the two rules everything else is built on: the Born rule and the Schrödinger equation.

### 8. Complex Numbers Without Fear

#### Why They're Everywhere

Waves have two pieces of information at each point: how big (amplitude) and where in the cycle (phase). A complex number holds exactly those two things in one package. Quantum mechanics uses complex numbers not as a convenience but because interference (Section 7) depends on phases, and phases are what complex numbers are for.

#### The Basics

A complex number is $z = a + bi$, where $i^2 = -1$, $a$ is the **real part** and $b$ the **imaginary part**. Picture it as a point $(a, b)$ in the **complex plane**. Its **modulus** (length) is $|z| = \sqrt{a^2 + b^2}$ and its **phase** (angle from the positive real axis) is $\theta = \operatorname{atan2}(b, a)$.

The **complex conjugate** flips the sign of the imaginary part: $z^* = a - bi$. The single most useful identity in quantum mechanics is

$$
z^* z = (a - bi)(a + bi) = a^2 + b^2 = |z|^2
$$

which is always real and never negative. That's why probabilities in quantum mechanics are computed as $\psi^*\psi$.

#### Euler's Formula: Phases as Rotations

Euler's formula ties complex numbers to trigonometry:

$$
e^{i\theta} = \cos\theta + i\sin\theta
$$

So $e^{i\theta}$ is a point on the unit circle at angle $\theta$, and any complex number can be written in **polar form** $z = r e^{i\theta}$. Multiplying two complex numbers multiplies their lengths and **adds their angles**. Multiplying by $e^{i\theta}$ just rotates by $\theta$ without changing the length. A wave $e^{i(kx - \omega t)}$ is a little arrow spinning as you move along $x$ or wait in $t$. *(The Pro Enough Guide to Trigonometry has a whole section on phasors if you want more.)*

#### Worked Example

**Let $z = 3 + 4i$ and $w = e^{i\pi/2}$. Find $|z|$, $z^*z$, and $wz$.**

1. $|z| = \sqrt{9 + 16} = 5$.
2. $z^* z = (3 - 4i)(3 + 4i) = 9 + 12i - 12i - 16i^2 = 9 + 16 = 25 = |z|^2$. ✓
3. $w = \cos(\pi/2) + i\sin(\pi/2) = i$, so $wz = 3i + 4i^2 = -4 + 3i$. The length is still 5; the point rotated 90° counterclockwise.

#### Global Phase Doesn't Matter; Relative Phase Does

If you multiply a whole wavefunction by $e^{i\alpha}$, every probability $|\psi|^2$ is unchanged, so no experiment can tell. That's a **global phase**, and we ignore it. But if two parts of a wavefunction get *different* phases, their interference changes, and that's measurable. Keep that distinction in mind; it comes back in qubits (Section 21).

#### In Code

Python writes $i$ as `j`:

```python
import numpy as np

z = 3 + 4j
w = np.exp(1j * np.pi / 2)
print(abs(z), (z.conjugate() * z).real, np.round(w * z, 10))
print("phase of z in degrees:", np.degrees(np.angle(z)))
```

```text
5.0 25.0 (-4+3j)
phase of z in degrees: 53.13010235415598
```

> **Try It Yourself (5 mins):** (a) Write $-1$ and $-i$ in polar form $re^{i\theta}$. (b) Show by hand that $|e^{i\theta}| = 1$ for every real $\theta$. (c) If $\psi_1 = 1$ and $\psi_2 = e^{i\phi}$, find $|\psi_1 + \psi_2|^2$ as a function of $\phi$. For which $\phi$ is it 0 and for which is it 4? That's the double-slit in one line.

### 9. Vectors and Inner Products

#### Why It Matters

A quantum state is a vector. Not an arrow in 3D space, but an arrow in an abstract space whose directions are the possible outcomes of a measurement. The length and angles of that arrow encode probabilities. Once that clicks, a lot of quantum mechanics becomes geometry.

#### Vectors With Complex Entries

A vector is a list of numbers, written as a column:

$$
\mathbf{v} = \begin{pmatrix} v_1 \\ v_2 \end{pmatrix}
$$

In quantum mechanics the entries are complex. Vectors add entry by entry and can be multiplied by numbers. A **basis** is a set of vectors you can build every other vector from; the standard one in two dimensions is $(1, 0)$ and $(0, 1)$.

#### The Inner Product

The **inner product** of $\mathbf{u}$ and $\mathbf{v}$ (the complex version of the dot product) is

$$
\langle \mathbf{u}, \mathbf{v} \rangle = \sum_i u_i^*\, v_i
$$

Note the conjugate on the first vector. It guarantees that a vector's inner product with itself is real and non-negative: $\langle \mathbf{v}, \mathbf{v} \rangle = \sum |v_i|^2$, the squared length. Two vectors are **orthogonal** when their inner product is zero, and a vector is **normalized** when its length is 1.

The inner product answers the question "how much of $\mathbf{v}$ points along $\mathbf{u}$?" If the basis vectors $\mathbf{e}_1, \mathbf{e}_2, \dots$ are orthonormal (orthogonal and normalized), the components of any vector are just inner products: $v_i = \langle \mathbf{e}_i, \mathbf{v} \rangle$. In quantum mechanics, that component is an **amplitude**, and its squared modulus is a **probability** (Section 11).

#### Worked Example

**Show that $\mathbf{u} = \frac{1}{\sqrt{2}}(1, i)$ and $\mathbf{v} = \frac{1}{\sqrt{2}}(1, -i)$ are orthonormal.**

1. $\langle \mathbf{u}, \mathbf{u} \rangle = \frac{1}{2}(1^* \cdot 1 + i^* \cdot i) = \frac{1}{2}(1 + (-i)(i)) = \frac{1}{2}(1 + 1) = 1$. ✓
2. $\langle \mathbf{u}, \mathbf{v} \rangle = \frac{1}{2}(1 \cdot 1 + (-i)(-i)) = \frac{1}{2}(1 + i^2) = \frac{1}{2}(1 - 1) = 0$. ✓

Without the conjugate, step 1 would give $\frac{1}{2}(1 + i^2) = 0$, claiming a nonzero vector has zero length. The conjugate is not optional.

#### Functions Are Vectors Too

A wavefunction $\psi(x)$ is a vector with one entry for every point $x$, infinitely many of them. Sums become integrals:

$$
\langle f, g \rangle = \int f^*(x)\, g(x)\, dx
$$

On a computer you sample $\psi$ on a grid of points spaced $dx$ apart, and it literally becomes a long NumPy array; the integral becomes `np.sum(np.conj(f) * g) * dx`. That's exactly how Part 5 works.

```python
import numpy as np

u = np.array([1, 1j]) / np.sqrt(2)
v = np.array([1, -1j]) / np.sqrt(2)
print(np.vdot(u, u), np.vdot(u, v))      # vdot conjugates the first argument
```

```text
(0.9999999999999998+0j) 0j
```

(That `0.9999999999999998` is ordinary floating-point rounding. Section 39 talks about when to worry.)

> **Try It Yourself (5 mins):** (a) Normalize $\mathbf{w} = (3, 4i)$. (b) Find the components of $\mathbf{w}$ (normalized) along $\mathbf{u}$ and $\mathbf{v}$ from the worked example, and check that the squared moduli add to 1. (c) Verify with `np.vdot`.

### 10. Matrices, Eigenvalues and Eigenvectors

#### Why It Matters

In quantum mechanics every measurable quantity (energy, momentum, spin) is represented by a **matrix** (more generally, an **operator**). The possible results of measuring it are its **eigenvalues**, and the states with definite results are its **eigenvectors**. Solving for the allowed energies of an atom *is* an eigenvalue problem. This is the single most important piece of math in the subject.

#### Matrices as Machines

A matrix takes in a vector and puts out a vector. For a $2\times2$ matrix,

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}
$$

Applying two matrices in a row is matrix multiplication, and order matters: in general $AB \ne BA$. That non-commuting is not a nuisance, it is physics (Section 18).

Two special kinds of matrix run quantum mechanics:

- **Hermitian** matrices equal their own conjugate transpose, $A = A^\dagger$ (flip across the diagonal and conjugate every entry). Observables are Hermitian. Their eigenvalues are always real (measurement results are real numbers), and eigenvectors with different eigenvalues are orthogonal.
- **Unitary** matrices satisfy $U^\dagger U = I$. They preserve lengths, so they preserve total probability. Time evolution and quantum gates are unitary.

#### Eigenvalues and Eigenvectors

An **eigenvector** of $A$ is a vector that $A$ only stretches, without changing its direction:

$$
A\mathbf{v} = \lambda \mathbf{v}
$$

The stretch factor $\lambda$ is the **eigenvalue**. To find eigenvalues by hand, solve $\det(A - \lambda I) = 0$; then plug each $\lambda$ back in to find its eigenvector.

#### Worked Example

**Find the eigenvalues and eigenvectors of $X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.** (This is the Pauli $X$ matrix, the quantum NOT gate.)

1. $\det\begin{pmatrix} -\lambda & 1 \\ 1 & -\lambda \end{pmatrix} = \lambda^2 - 1 = 0$, so $\lambda = +1$ or $-1$.
2. For $\lambda = +1$: $\begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = 0$ gives $y = x$. Normalized: $\frac{1}{\sqrt{2}}(1, 1)$.
3. For $\lambda = -1$: $x + y = 0$, so $\frac{1}{\sqrt{2}}(1, -1)$.
4. Check orthogonality: $\frac{1}{2}(1 \cdot 1 + 1 \cdot (-1)) = 0$. ✓

So if $X$ is an observable, the only possible measurement results are $+1$ and $-1$, and those two vectors are the states that give each result with certainty.

```python
import numpy as np

X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
vals, vecs = np.linalg.eigh(X)          # eigh: for Hermitian matrices, sorted output
print(vals)
print(np.round(vecs, 4))                # columns are the eigenvectors
print("XZ == ZX?", np.allclose(X @ Z, Z @ X))
```

```text
[-1.  1.]
[[-0.7071+0.j  0.7071+0.j]
 [ 0.7071+0.j  0.7071+0.j]]
XZ == ZX? False
```

The first column is $(-1, 1)/\sqrt2$, which is our $\lambda = -1$ eigenvector times $-1$. An eigenvector times any nonzero number is still an eigenvector, so don't panic when software returns a different sign or phase than your hand calculation.

> [!TIP]
> **Always use `eigh` for Hermitian matrices**, not `eig`. It's faster, guarantees real eigenvalues, returns them sorted, and gives orthonormal eigenvectors. The general `eig` can hand back tiny imaginary parts from rounding and unsorted results.

> **Try It Yourself (10 mins):** (a) By hand, find the eigenvalues and eigenvectors of the Pauli $Y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}$. Is $Y$ Hermitian? (b) Check that the Hadamard matrix $H = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ is unitary by computing $H^\dagger H$. (c) Confirm both in NumPy.

### 11. The Wavefunction and the Born Rule

#### Why It Matters

This is the rule that connects the math to the lab. Everything you compute in quantum mechanics ends up as a probability, and the Born rule is how you get it.

#### The Wavefunction

For one particle moving along a line, the state is a complex-valued function $\psi(x, t)$, the **wavefunction**. It is not a physical wave in a medium, like sound in air. It's a mathematical object that encodes everything that can be predicted about the particle.

#### The Born Rule

Max Born's 1926 rule says:

$$
P(a \le x \le b) = \int_a^b |\psi(x,t)|^2\, dx
$$

So $|\psi|^2$ is a **probability density**: probability per unit length. Since the particle must be somewhere, the total probability is 1, and the wavefunction must be **normalized**: $\int_{-\infty}^{\infty} |\psi|^2 dx = 1$.

For a discrete set of outcomes the rule is even simpler. If a state is written as a combination of the eigenvectors $\mathbf{e}_n$ of some observable, $\psi = \sum_n c_n \mathbf{e}_n$, then measuring that observable gives result $\lambda_n$ with probability $|c_n|^2$. The complex coefficients $c_n$ are called **probability amplitudes**.

The **expectation value** is the average result over many identical experiments:

$$
\langle x \rangle = \int x\, |\psi|^2\, dx, \qquad \langle A \rangle = \sum_n \lambda_n |c_n|^2
$$

It's the average over many runs, not the value you "expect" on any single run (for a fair coin worth 0 or 1, the expectation value is 0.5, which never comes up).

#### Worked Example

**A particle is confined between $x=0$ and $x=L$ with $\psi(x) = A\,x(L - x)$. Find $A$, the probability of finding it in the left quarter, and $\langle x \rangle$.**

1. Normalize: $\int_0^L A^2 x^2 (L-x)^2 dx = A^2 \frac{L^5}{30} = 1$, so $A = \sqrt{30/L^5}$. (Expand $x^2(L-x)^2 = L^2x^2 - 2Lx^3 + x^4$ and integrate term by term: $\frac{L^5}{3} - \frac{L^5}{2} + \frac{L^5}{5} = \frac{L^5}{30}$.)
2. Left quarter: $\frac{30}{L^5}\int_0^{L/4} (L^2x^2 - 2Lx^3 + x^4)\,dx = \frac{53}{512} \approx 0.104$. A bit over 10%, less than a quarter, because $\psi$ is small near the wall.
3. By symmetry about $L/2$, $\langle x \rangle = L/2$.

Let SymPy check the algebra:

```python
import sympy as sp

x, L, A = sp.symbols("x L A", positive=True)
psi = A * x * (L - x)
A_val = sp.solve(sp.integrate(psi**2, (x, 0, L)) - 1, A)[0]
psi = psi.subs(A, A_val)
print("A =", A_val)
print("P(left quarter) =", sp.integrate(psi**2, (x, 0, L / 4)))
print("<x> =", sp.integrate(x * psi**2, (x, 0, L)))
```

```text
A = sqrt(30)/L**(5/2)
P(left quarter) = 53/512
<x> = L/2
```

#### What the Wavefunction Is Not

It's not a cloud of smeared-out electron stuff: when you detect the electron, you find all of it in one place. It's not merely our ignorance of a definite hidden position either, because ignorance can't produce interference with dark fringes, and Bell tests (Section 24) rule out the simplest versions of that idea. What it *is* remains an interpretation question (Section 22). For calculation, the Born rule is all you need.

> **Try It Yourself (10 mins):** A state of a three-outcome observable has amplitudes $c_1 = \frac{1}{2}$, $c_2 = \frac{i}{2}$, $c_3 = c$. (a) What must $|c|$ be for the state to be normalized? (b) If the outcomes are energies 1, 2 and 3 eV, what's the expectation value of the energy? (c) For the box example above, compute the probability of finding the particle in the middle half, $L/4 < x < 3L/4$, with SymPy.

### 12. The Schrödinger Equation

#### Why It Matters

Newton's $F = ma$ tells you how a classical particle's position changes in time. The **Schrödinger equation** is the quantum version: it tells you how the wavefunction changes. Every result in Parts 3 and 5 is a solution of it.

#### The Time-Dependent Equation

For one particle of mass $m$ in one dimension with potential energy $V(x)$:

$$
i\hbar \frac{\partial \psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2 \psi}{\partial x^2} + V(x)\,\psi
$$

Read the right side as "kinetic energy plus potential energy, applied to $\psi$." The combination on the right is the **Hamiltonian** operator $\hat{H}$, so the compact form is $i\hbar\,\partial_t \psi = \hat{H}\psi$.

#### Where It Comes From (the Engineer's Version)

You can't derive it from classical physics; it's a postulate checked by experiment. But you can make it plausible. A free particle with definite momentum should be a wave $\psi = e^{i(kx - \omega t)}$, with de Broglie's $p = \hbar k$ and Planck's $E = \hbar\omega$. Taking derivatives:

$$
i\hbar\,\partial_t \psi = \hbar\omega\,\psi = E\,\psi, \qquad -\frac{\hbar^2}{2m}\partial_x^2 \psi = \frac{\hbar^2 k^2}{2m}\psi = \frac{p^2}{2m}\psi
$$

So the equation is just "$E = p^2/2m + V$" with energy and momentum replaced by derivatives. Schrödinger's actual 1926 reasoning was more involved, but this is the version worth remembering.

#### The Time-Independent Equation

Most of the time we want states with a definite energy. Try a solution that separates into space times time, $\psi(x,t) = \phi(x)\,e^{-iEt/\hbar}$. Plug it in and the time parts cancel, leaving

$$
-\frac{\hbar^2}{2m}\frac{d^2\phi}{dx^2} + V(x)\,\phi = E\,\phi
$$

This is the **time-independent Schrödinger equation (TISE)**, and look at its shape: $\hat{H}\phi = E\phi$. It's an **eigenvalue equation**. The allowed energies are the eigenvalues of the Hamiltonian, and the corresponding wavefunctions are its eigenvectors. When boundary conditions (like "the particle stays in the box") are imposed, only certain $E$ work, and that's where quantization comes from. No ad hoc rules, just a wave that has to fit.

Solutions of the form $\phi(x)e^{-iEt/\hbar}$ are **stationary states**: their probability density $|\phi|^2$ doesn't change in time, because the time factor is a pure phase. Anything interesting that moves is a **superposition** of stationary states with different energies:

$$
\psi(x,t) = \sum_n c_n\,\phi_n(x)\,e^{-iE_n t/\hbar}
$$

The equation is **linear**, so sums of solutions are solutions. The different phase-spinning rates make the parts interfere differently over time, and $|\psi|^2$ sloshes around. Section 30 shows a particle tunneling back and forth between two wells for exactly this reason.

#### Worked Example

**Check that $\psi = e^{i(kx - \omega t)}$ solves the free ($V=0$) equation, and find $\omega(k)$.**

1. Left side: $i\hbar \cdot (-i\omega)\psi = \hbar\omega\,\psi$.
2. Right side: $-\frac{\hbar^2}{2m}(ik)^2\psi = \frac{\hbar^2k^2}{2m}\psi$.
3. Equal when $\omega = \frac{\hbar k^2}{2m}$. This relation between frequency and wavenumber is the **dispersion relation** for matter waves.

Because $\omega$ grows like $k^2$, different wavelengths travel at different speeds, so a localized wavepacket spreads out as it moves (you'll watch this in Section 32). The packet as a whole moves at the **group velocity** $d\omega/dk = \hbar k/m = p/m$, the classical velocity. Good: quantum mechanics agrees with Newton where it should.

```python
import sympy as sp

x, t, k, m, hbar = sp.symbols("x t k m hbar", positive=True)
omega = sp.symbols("omega")
psi = sp.exp(sp.I * (k * x - omega * t))
lhs = sp.I * hbar * sp.diff(psi, t)
rhs = -hbar**2 / (2 * m) * sp.diff(psi, x, 2)
print(sp.solve(sp.simplify((lhs - rhs) / psi), omega))
```

```text
[hbar*k**2/(2*m)]
```

> [!IMPORTANT]
> **The two equations do different jobs.** Use the time-independent equation to find the allowed energies and stationary states of a system (Sections 13 to 17, Section 29). Use the time-dependent equation to watch a state evolve (Sections 31 and 32). In 3D, $\partial_x^2$ becomes the Laplacian $\nabla^2$, and the ideas carry over unchanged.

> **Try It Yourself (10 mins):** (a) Show that if $\psi_1$ and $\psi_2$ solve the time-dependent equation, so does $a\psi_1 + b\psi_2$ for any constants $a$, $b$. (b) Suppose $\psi = \frac{1}{\sqrt2}(\phi_1 e^{-iE_1t/\hbar} + \phi_2 e^{-iE_2t/\hbar})$ with real $\phi_1$, $\phi_2$. Show that $|\psi|^2$ contains a term oscillating as $\cos((E_2 - E_1)t/\hbar)$. What is the period?

## Part 3: The Classic Problems

With the Schrödinger equation in hand, we can solve the problems every quantum course is built on. Each one is a simplified model of something real: a box is a quantum dot, a barrier is the oxide in a flash memory cell, an oscillator is a vibrating molecule, and hydrogen is, well, hydrogen. Then we look at operators and commutators, and use them to state the uncertainty principle properly.

### 13. Particle in a Box

#### Why It Matters

This is the "hello, world" of quantum mechanics: the simplest system where energy quantization falls out of the math. It's also a decent model of real things, including electrons in **quantum dots** (nanocrystals whose color is set by their size, used in some TV displays and recognized by the 2023 Nobel Prize in Chemistry) and electrons along long dye molecules.

#### The Setup

A particle of mass $m$ lives on a line between $x = 0$ and $x = L$. Inside, $V = 0$. Outside, $V = \infty$, so the particle can't be there and $\psi = 0$. Picture a guitar string pinned at both ends: only waves that fit a whole number of half-wavelengths into the box are allowed.

#### Solving It

Inside the box the TISE is $-\frac{\hbar^2}{2m}\phi'' = E\phi$, or $\phi'' = -k^2\phi$ with $k = \sqrt{2mE}/\hbar$. The general solution is $\phi = A\sin kx + B\cos kx$.

1. **Left wall:** $\phi(0) = 0$ forces $B = 0$.
2. **Right wall:** $\phi(L) = A\sin kL = 0$. We can't take $A=0$ (then there's no particle), so $kL = n\pi$ with $n = 1, 2, 3, \dots$ ($n = 0$ gives $\phi = 0$ everywhere, and negative $n$ just flips the sign).
3. **Energies:** from $k = n\pi/L$,

$$
E_n = \frac{\hbar^2 \pi^2 n^2}{2mL^2} = \frac{h^2 n^2}{8mL^2}
$$

4. **Normalize:** $\int_0^L A^2\sin^2(n\pi x/L)\,dx = A^2 L/2 = 1$, so

$$
\phi_n(x) = \sqrt{\frac{2}{L}}\,\sin\frac{n\pi x}{L}
$$

![The first four particle-in-a-box wavefunctions and their probability densities, drawn at their energy levels 1, 4, 9 and 16 in units of the ground-state energy.](figures/fig_box_states.svg)

*Figure 5. Box states. Energies grow as $n^2$, state $n$ has $n-1$ nodes (zeros inside the box), and the probability density is not uniform: the ground state is most likely found in the middle.*

#### Three Lessons in One Problem

- **Quantization comes from confinement.** A free particle can have any energy; a trapped one can't. The walls plus the wave nature force discrete levels.
- **Zero-point energy.** The lowest energy is $E_1$, not zero. A confined particle can never be perfectly still. (Section 19 connects this to the uncertainty principle.)
- **Smaller box, bigger steps.** $E_n \propto 1/L^2$. Squeeze the box and the levels spread apart. That's why smaller quantum dots glow bluer.

#### Worked Example

**An electron is trapped in a 1.0 nm box. Find $E_1$, and the wavelength of the photon emitted in the $2 \to 1$ jump.**

1. $E_1 = \frac{(6.626 \times 10^{-34})^2}{8 (9.109 \times 10^{-31})(1.0 \times 10^{-9})^2} = 6.02 \times 10^{-20}\ \text{J} = 0.376\ \text{eV}$.
2. $E_2 = 4E_1$, so $\Delta E = 3E_1 = 1.13$ eV.
3. $\lambda = 1239.84/1.13 \approx 1100$ nm, in the near infrared.

```python
h, m_e, eV = 6.62607015e-34, 9.1093837e-31, 1.602176634e-19
L = 1.0e-9
E1 = h**2 / (8 * m_e * L**2) / eV
print(f"E1 = {E1:.3f} eV, 2->1 photon at {1239.84 / (3 * E1):.0f} nm")
```

```text
E1 = 0.376 eV, 2->1 photon at 1099 nm
```

Shrink the box to 0.6 nm and $E_1$ grows by $(1/0.6)^2 \approx 2.8$, pushing the photon to about 396 nm, violet. That size-to-color dial is the whole quantum dot idea (real dots are 3D and the electron's effective mass in a crystal differs from its free mass, so real numbers differ, but the trend holds).

> **Try It Yourself (10 mins):** (a) For the box, show that $\langle x \rangle = L/2$ for every $n$. (b) What's the probability of finding a particle in state $n=2$ in the middle 10% of the box? Why is it so small? (c) A proton in a box the size of a nucleus ($L = 10^{-14}$ m): compute $E_1$ in MeV ($m_p \approx 1.673 \times 10^{-27}$ kg). This rough estimate explains why nuclear energies are about a million times chemical ones.

### 14. The Finite Square Well

#### Why It Matters

Real walls aren't infinitely high. Electrons in a semiconductor quantum well (the thin layers that make laser diodes work) sit in a well a few hundred meV deep. Making the walls finite introduces the most surprising feature of quantum mechanics: the particle has a nonzero chance of being found **inside the wall**, where classically it doesn't have enough energy to be.

#### The Setup

$V = 0$ for $|x| < a$ and $V = V_0$ outside. Look for bound states with $0 < E < V_0$.

- **Inside**, $E > V$: the solution oscillates, $\cos kx$ or $\sin kx$, with $k = \sqrt{2mE}/\hbar$.
- **Outside**, $E < V$: the equation becomes $\phi'' = \kappa^2\phi$ with $\kappa = \sqrt{2m(V_0 - E)}/\hbar$. The solutions are $e^{\pm\kappa x}$; keep the one that decays away from the well. This is an **evanescent** wave.

The rule at each wall is that $\phi$ and $\phi'$ must both be continuous (no kinks where $V$ is finite). Matching an oscillating inside to a decaying outside only works for certain energies, which gives a transcendental equation like $k\tan(ka) = \kappa$ for the even states. It has no closed-form solution, so you solve it graphically or numerically. Section 29 skips the algebra entirely and lets a matrix eigensolver do it.

![Finite well of depth 20 with its lowest three bound states. Each wavefunction oscillates inside the well and decays exponentially into the shaded classically forbidden walls.](figures/fig_finite_well.svg)

*Figure 6. A finite well (units $\hbar = m = 1$, half-width $a = 1$, depth $V_0 = 20$). The lowest three bound states are shown; their wavefunctions leak into the walls and decay there. Computed with the solver you'll build in Section 29.*

#### What Changes Compared With the Infinite Box

- **Tails leak into the walls**, decaying like $e^{-\kappa |x|}$. The **penetration depth** $1/\kappa$ shrinks as the wall gets higher.
- **Energies are lower** than in an infinite box of the same width, because the wave has a bit more room. In Figure 6 the ground state is at 0.92, versus 1.23 for an infinite well of width 2.
- **Only finitely many bound states.** A shallow well holds just a few; any 1D well, however shallow, holds at least one. States with $E > V_0$ aren't trapped: they're free states that scatter off the well.

#### Worked Example

**How far does an electron's wavefunction penetrate a wall 0.30 eV above its energy?** (Typical of a GaAs/AlGaAs quantum well.)

$$
\frac{1}{\kappa} = \frac{\hbar}{\sqrt{2m(V_0 - E)}} = \frac{1.055 \times 10^{-34}}{\sqrt{2 (9.109 \times 10^{-31})(0.30 \times 1.602 \times 10^{-19})}} \approx 0.36\ \text{nm}
$$

About one or two atomic layers, using the free-electron mass; inside a crystal the **effective mass** is smaller (about 0.07 of the free mass in GaAs), which makes the tail several times longer. Either way, if the wall is only a few nanometers thick, a noticeable fraction of the wave reaches the other side. That's the next section.

> **Try It Yourself (5 mins):** (a) Double $V_0 - E$. By what factor does the penetration depth change? (b) The probability density decays as $e^{-2\kappa x}$. How deep into the wall in the worked example does the density fall to 1% of its value at the wall?

### 15. Tunneling (and Why It Powers Flash Memory and the STM)

#### Why It Matters

A ball rolling at a hill without enough energy to climb it bounces back, every time. A quantum particle sometimes appears on the other side. **Tunneling** makes the Sun shine (protons tunnel through their electrical repulsion to fuse), makes some nuclei decay (George Gamow's 1928 explanation of alpha decay), stores the bits on your SSD, and lets a scanning tunneling microscope image single atoms.

#### The Idea

Send a particle with energy $E$ at a barrier of height $V_0 > E$ and width $d$. Inside the barrier the wavefunction decays like $e^{-\kappa x}$ (Section 14). If the barrier is thin, the wave hasn't died out by the far side, and it continues as a smaller traveling wave. The **transmission probability** $T$ is the ratio of transmitted to incoming probability current. For a rectangular barrier,

$$
T = \left[1 + \frac{V_0^2 \sinh^2(\kappa d)}{4E(V_0 - E)}\right]^{-1}
$$

For thick or high barriers ($\kappa d \gg 1$), this simplifies to the version worth memorizing:

$$
T \approx 16\,\frac{E}{V_0}\left(1 - \frac{E}{V_0}\right) e^{-2\kappa d}
$$

The exponential is everything. **Tunneling falls off exponentially with barrier width and with the square root of the energy deficit.**

![Tunneling probability on a log scale versus barrier width from 0 to 10 angstroms for barriers 1, 4 and 10 eV above the electron's energy. All three fall as straight lines; higher barriers fall faster.](figures/fig_tunneling_width.svg)

*Figure 7. Exponential sensitivity. For a barrier about 4 eV high (typical of a metal's work function), each extra ångström of gap cuts the tunneling probability by roughly a factor of 8.*

#### Worked Example

**An electron with $E = 1$ eV meets a barrier $V_0 = 5$ eV high and 0.50 nm wide. Find $T$.**

1. $\kappa = \sqrt{2m(V_0 - E)}/\hbar = \sqrt{2(9.109 \times 10^{-31})(4 \times 1.602 \times 10^{-19})}/(1.055 \times 10^{-34}) = 1.024 \times 10^{10}\ \text{m}^{-1}$, or $10.24\ \text{nm}^{-1}$.
2. $2\kappa d = 2 \times 10.24 \times 0.50 = 10.24$, and $e^{-10.24} \approx 3.57 \times 10^{-5}$.
3. Prefactor: $16 \times 0.2 \times 0.8 = 2.56$. So $T \approx 9.1 \times 10^{-5}$.

About 1 in 11,000 electrons gets through. Widen the barrier to 0.60 nm and $T$ drops to about $1.2 \times 10^{-5}$, nearly 8 times less from one extra ångström.

```python
import numpy as np

hbar, m_e, eV = 1.054571817e-34, 9.1093837e-31, 1.602176634e-19


def transmission(E_eV, V0_eV, d_nm):
    """Exact rectangular-barrier transmission for E < V0."""
    E, V0, d = E_eV * eV, V0_eV * eV, d_nm * 1e-9
    kappa = np.sqrt(2 * m_e * (V0 - E)) / hbar
    return 1 / (1 + V0**2 * np.sinh(kappa * d) ** 2 / (4 * E * (V0 - E)))


for d in (0.4, 0.5, 0.6):
    print(f"d = {d} nm: T = {transmission(1.0, 5.0, d):.2e}")
```

```text
d = 0.4 nm: T = 7.05e-04
d = 0.5 nm: T = 9.08e-05
d = 0.6 nm: T = 1.17e-05
```

#### Where Tunneling Works for a Living

- **Scanning tunneling microscope (STM).** Gerd Binnig and Heinrich Rohrer at IBM Zurich built it in 1981 and shared the 1986 Nobel Prize. A sharp metal tip hovers a few ångströms above a conducting surface with a small voltage across the gap. Electrons tunnel across, and because the current changes by roughly an order of magnitude per ångström of gap, a feedback loop holding the current steady traces the surface's bumps with sub-ångström height resolution, enough to see individual atoms.
- **Flash memory.** Each cell in a NAND flash chip (your SSD, phone storage, USB stick) is a transistor with an extra, electrically isolated gate (a floating gate, or a charge-trapping layer in newer designs) wrapped in a thin insulating oxide. Applying a high voltage tilts the barrier into a thinner triangle, and electrons tunnel through it (**Fowler-Nordheim tunneling**) onto the storage layer to write, or off it to erase. At normal voltages the barrier is thick enough that the charge stays put for years. The stored charge shifts the transistor's switching voltage, and that's the bit. Every write slightly damages the oxide, which is why flash wears out after a limited number of write cycles.
- **Tunnel diodes and Josephson junctions** use tunneling directly, and in modern transistors unwanted tunneling through ultra-thin gate insulators is a real source of leakage current that chip designers fight.

> **Try It Yourself (10 mins):** (a) Using the code, find the barrier width at which $T$ falls to $10^{-10}$ for $E = 1$ eV, $V_0 = 5$ eV. (b) Keep $d = 0.5$ nm and raise $E$ to 3 eV. How much does $T$ change? (c) A proton is about 1836 times heavier than an electron. Recompute (the worked example) for a proton. Why don't protons tunnel through chemistry-scale barriers nearly as easily as electrons?

### 16. The Harmonic Oscillator

#### Why It Matters

Anything near the bottom of a smooth energy valley behaves like a mass on a spring: atoms vibrating in a molecule, atoms jiggling in a crystal (phonons), the electric and magnetic fields in a single mode of light (photons are its quanta), and the circuits in superconducting qubits. Solve the oscillator once and you've solved all of them, at least to first approximation.

#### The Setup

The potential is a parabola, $V(x) = \frac{1}{2}m\omega^2x^2$, where $\omega$ is the classical angular frequency. The TISE

$$
-\frac{\hbar^2}{2m}\phi'' + \frac{1}{2}m\omega^2x^2\phi = E\phi
$$

can be solved exactly, either by series (giving Hermite polynomials) or by the elegant ladder-operator method in every textbook in Appendix C. We'll take the results:

$$
E_n = \left(n + \tfrac{1}{2}\right)\hbar\omega, \qquad n = 0, 1, 2, \dots
$$

and the ground state is a Gaussian, $\phi_0(x) \propto e^{-m\omega x^2/(2\hbar)}$.

![Harmonic oscillator potential with the first four energy levels equally spaced at one-half, three-halves, five-halves and seven-halves of hbar omega, each with its wavefunction drawn on top.](figures/fig_harmonic.svg)

*Figure 8. The quantum oscillator: equally spaced levels, a Gaussian ground state, and tails that poke past the classical turning points (where the dotted lines meet the parabola).*

#### What to Notice

- **Equal spacing.** Every step is exactly $\hbar\omega$. That's why a vibrating molecule absorbs infrared light at one main frequency, and why light of frequency $\omega$ comes in quanta of $\hbar\omega$: a mode of the electromagnetic field is a harmonic oscillator.
- **Zero-point energy** $\frac{1}{2}\hbar\omega$. The oscillator can't sit perfectly still at the bottom. This is measurable: it's why helium stays liquid down to absolute zero at normal pressure.
- **Tunneling into the forbidden region.** The wavefunction extends past the classical turning points, just like the finite well.
- **Nonuniform spacing means anharmonic.** Real molecular bonds aren't perfect parabolas, so higher levels crowd together. Superconducting **transmon** qubits rely on deliberately anharmonic circuits so that the lowest two levels can be addressed alone and used as a qubit.

#### Worked Example

**Check by hand that $\phi_0 = e^{-x^2/2}$ solves the oscillator in units $\hbar = m = \omega = 1$, and find its energy.**

In these units the TISE is $-\frac{1}{2}\phi'' + \frac{1}{2}x^2\phi = E\phi$.

1. $\phi_0' = -x e^{-x^2/2}$, and $\phi_0'' = (x^2 - 1)e^{-x^2/2}$.
2. Left side: $-\frac{1}{2}(x^2 - 1)\phi_0 + \frac{1}{2}x^2\phi_0 = \frac{1}{2}\phi_0$.
3. So $E_0 = \frac{1}{2}$, which is $\frac{1}{2}\hbar\omega$. ✓

```python
import sympy as sp

x = sp.symbols("x", real=True)
for n in range(4):
    phi = sp.hermite(n, x) * sp.exp(-x**2 / 2)
    E = sp.simplify((-sp.diff(phi, x, 2) / 2 + x**2 * phi / 2) / phi)
    print(f"n = {n}: E = {E}")
```

```text
n = 0: E = 1/2
n = 1: E = 3/2
n = 2: E = 5/2
n = 3: E = 7/2
```

> **Try It Yourself (10 mins):** The carbon monoxide molecule absorbs infrared light most strongly near a wavenumber of 2143 cm⁻¹ (that's $1/\lambda$). (a) Find the photon energy in eV and the wavelength in μm. (b) Treating the bond as a harmonic oscillator, what is CO's zero-point vibrational energy? (c) At room temperature $k_BT \approx 0.026$ eV. Are most CO molecules vibrating in their ground state or excited?

### 17. The Hydrogen Atom, Qualitatively

#### Why It Matters

Hydrogen is the one real atom we can solve exactly, and its solutions (the **orbitals**) are the vocabulary of all of chemistry. The periodic table, chemical bonds and the colors of fireworks all follow from the pattern you'll see here.

#### The Setup and the Answer

The electron feels the proton's Coulomb attraction, $V(r) = -\frac{e^2}{4\pi\varepsilon_0 r}$, in three dimensions. Because the potential depends only on distance, the 3D Schrödinger equation separates in spherical coordinates into a radial part and an angular part. Doing it in full is an afternoon of special functions (any textbook in Appendix C walks through it). The results are what matter:

$$
E_n = -\frac{13.6\ \text{eV}}{n^2}
$$

exactly Bohr's energies, now derived instead of assumed. The natural length scale is the **Bohr radius**, $a_0 \approx 0.0529$ nm.

#### Quantum Numbers: The Electron's Address

Each state is labeled by four quantum numbers:

| Symbol | Name | Allowed values | Controls |
| :--- | :--- | :--- | :--- |
| $n$ | principal | 1, 2, 3, ... | energy and overall size |
| $\ell$ | orbital angular momentum | 0 to $n-1$ | shape (s, p, d, f for $\ell$ = 0, 1, 2, 3) |
| $m_\ell$ | magnetic | $-\ell$ to $+\ell$ | orientation |
| $m_s$ | spin | $+\frac{1}{2}$ or $-\frac{1}{2}$ | spin direction (Section 20) |

Counting gives $2n^2$ states at level $n$: 2 for $n=1$, 8 for $n=2$, 18 for $n=3$. With the **Pauli exclusion principle** (no two electrons in an atom can share all four quantum numbers), those numbers are the row lengths of the periodic table, give or take the shuffling that electron-electron repulsion causes in heavier atoms. Chemistry is, at bottom, electrons filling quantum-number slots.

#### Orbitals Are Probability Maps

An orbital is not a path. It's a wavefunction $\psi_{n\ell m}(r, \theta, \varphi)$, and $|\psi|^2$ is a 3D probability cloud: s orbitals are spherical, p orbitals have two lobes, d orbitals four (mostly). The **radial probability** $P(r) = r^2|R_{n\ell}(r)|^2$ tells you how likely the electron is to be found at distance $r$, in a thin shell.

![Radial probability distributions for hydrogen: 1s peaks at one Bohr radius; 2s and 2p peak farther out; 3s, 3p and 3d farther still, with s states having extra inner bumps.](figures/fig_hydrogen_radial.svg)

*Figure 9. Radial probability for hydrogen's lowest orbitals. Higher $n$ means bigger atoms. The number of radial nodes is $n - \ell - 1$, which is why 2s has one inner bump and 3s has two.*

#### Worked Example

**Where is the 1s electron most likely to be found?** The 1s radial function is $R_{10} = 2a_0^{-3/2}e^{-r/a_0}$, so $P(r) \propto r^2 e^{-2r/a_0}$.

1. Set $dP/dr = 0$: $2r e^{-2r/a_0} - \frac{2r^2}{a_0}e^{-2r/a_0} = 0$.
2. Divide out $2re^{-2r/a_0}$: $1 - r/a_0 = 0$, so $r = a_0$.

Bohr's radius survives as the most likely distance, but the electron has a spread of distances, not an orbit. (The average distance is $\frac{3}{2}a_0$, a reminder that "most likely" and "average" differ for lopsided distributions.)

#### Spectra, Refined

Photons carry angular momentum, so only jumps with $\Delta\ell = \pm 1$ are strongly allowed (a **selection rule**). Up close, lines split: relativity and spin give **fine structure**, the proton's magnetism gives **hyperfine structure**. Hydrogen's ground-state hyperfine flip is the **21 cm line** (about 1420 MHz) that radio astronomers use to map the galaxy.

> **Try It Yourself (10 mins):** (a) List every $(n, \ell, m_\ell)$ for $n = 3$ and confirm there are 9 (18 with spin). (b) How much energy ionizes hydrogen from the $n = 2$ state? Which wavelengths of light can do it? (c) Using the 1s radial probability $P(r) = 4r^2e^{-2r}$ ($a_0 = 1$), compute the probability that the electron is farther than $2a_0$ from the proton (SymPy or by hand with integration by parts).

### 18. Operators, Observables and Commutators

#### Why It Matters

You've seen that energy is an eigenvalue problem. This section generalizes: **every** measurable quantity is an operator, measurement results are its eigenvalues, and whether two quantities can be known together depends on whether their operators commute. This is the machinery behind the uncertainty principle and behind every quantum gate.

#### Observables as Operators

An **operator** acts on a wavefunction to produce another wavefunction. The basic ones in 1D:

| Quantity | Operator | What it does |
| :--- | :--- | :--- |
| position | $\hat{x}$ | multiply by $x$ |
| momentum | $\hat{p} = -i\hbar\,\dfrac{d}{dx}$ | differentiate |
| energy | $\hat{H} = \dfrac{\hat{p}^2}{2m} + V(\hat{x})$ | the Hamiltonian |

The momentum operator follows from the plane wave of Section 12: $-i\hbar\frac{d}{dx}e^{ikx} = \hbar k\,e^{ikx}$, so plane waves are momentum eigenstates with eigenvalue $p = \hbar k$. Operators for observables are **Hermitian** (Section 10), which guarantees real measurement results.

The **postulates** in one breath:

1. A measurement of observable $\hat{A}$ gives one of its eigenvalues.
2. The probability of eigenvalue $a_n$ is $|\langle \phi_n, \psi \rangle|^2$, where $\phi_n$ is its normalized eigenvector (the Born rule).
3. After the measurement the state is $\phi_n$ (Section 22 discusses this "collapse").
4. The average result is $\langle A \rangle = \int \psi^*\hat{A}\psi\,dx$.

#### Commutators

The **commutator** of two operators measures how much order matters:

$$
[\hat{A}, \hat{B}] = \hat{A}\hat{B} - \hat{B}\hat{A}
$$

If it's zero, the operators **commute**, they share a set of eigenvectors, and the two quantities can both have definite values at once (they're **compatible**). If it's not zero, there are states where you can't pin both down.

#### Worked Example

**Compute $[\hat{x}, \hat{p}]$.** Apply it to an arbitrary test function $f(x)$, because operators are defined by what they do:

1. $\hat{x}\hat{p}f = x \cdot (-i\hbar f') = -i\hbar x f'$.
2. $\hat{p}\hat{x}f = -i\hbar\frac{d}{dx}(xf) = -i\hbar(f + xf')$ (product rule).
3. Subtract: $[\hat{x}, \hat{p}]f = -i\hbar xf' + i\hbar f + i\hbar xf' = i\hbar f$.

Since this holds for every $f$:

$$
[\hat{x}, \hat{p}] = i\hbar
$$

This one line is the **canonical commutation relation**, and arguably the most important equation in quantum mechanics. Position and momentum don't commute, so no state has both a definite position and a definite momentum.

```python
import sympy as sp

x, hbar = sp.symbols("x hbar", real=True)
f = sp.Function("f")(x)
p = lambda g: -sp.I * hbar * sp.diff(g, x)
print(sp.simplify(x * p(f) - p(x * f)))
```

```text
I*hbar*f(x)
```

For spin (Section 20) the operators are $2\times2$ matrices, and the Pauli matrices satisfy $[X, Y] = 2iZ$ and its cyclic partners: no two spin components can be known at once.

> **Try It Yourself (10 mins):** (a) Show that $[\hat{x}^2, \hat{p}] = 2i\hbar\hat{x}$. (b) Compute $XZ - ZX$ for the Pauli matrices by hand and in NumPy. Express the answer in terms of $Y$. (c) Show that $\langle p \rangle = 0$ for any real-valued, normalized wavefunction that vanishes at infinity. (Hint: $\int f f'\,dx = \frac{1}{2}[f^2]$.)

### 19. The Uncertainty Principle Without the Mysticism

#### Why It Matters

The uncertainty principle is the most quoted and most misquoted idea in physics. It doesn't say "everything is uncertain," and it isn't mainly about clumsy measurements. It's a precise mathematical statement about waves, with real engineering consequences: why atoms have the size they do, why confined particles can't be still, and why short pulses have broad spectra.

#### The Statement

For any two observables, the **Robertson uncertainty relation** says that in any state,

$$
\sigma_A\,\sigma_B \ge \frac{1}{2}\left|\langle [\hat{A}, \hat{B}] \rangle\right|
$$

where $\sigma$ is the standard deviation (the spread of results over many identical runs). For position and momentum, $[\hat{x}, \hat{p}] = i\hbar$ gives Heisenberg's version:

$$
\sigma_x\,\sigma_p \ge \frac{\hbar}{2}
$$

#### What It Really Means

Prepare a million particles in the same state. Measure position on half of them and momentum on the other half. The spread of the position results times the spread of the momentum results can never be less than $\hbar/2$, no matter how perfect your instruments. It's a property of the **state**, not of the measuring device.

The root cause is just Fourier analysis, the same math as signal processing. A wavefunction narrow in $x$ must be built from many different wavelengths, so it's wide in $k$ (and $p = \hbar k$). A pure single wavelength (sharp momentum) is a wave that goes on forever (no position at all). An audio engineer knows the same rule: a short click contains every frequency; a pure tone must last a long time. A Gaussian is the shape that hits the limit exactly, with $\sigma_x\sigma_p = \hbar/2$.

#### Worked Examples

**An electron confined to an atom.** Take $\sigma_x \approx 0.1$ nm. Then $\sigma_p \ge \hbar/(2\sigma_x) = 5.3 \times 10^{-25}$ kg·m/s, so $\sigma_v \ge 5.8 \times 10^5$ m/s. Electrons in atoms must move fast, hundreds of kilometers per second. This momentum spread is the kinetic energy that keeps atoms from collapsing: squeeze the electron closer to the nucleus and its kinetic energy goes up faster than the potential energy goes down. The balance point is the Bohr radius.

**A 1 microgram dust grain located to within 1 micrometer.** $\sigma_v \ge \hbar/(2m\sigma_x) \approx 5 \times 10^{-20}$ m/s. Completely negligible. Quantum fuzziness is real for everything, but only matters for small things.

#### Check It Numerically

```python
import numpy as np

N, Lbox = 4096, 200.0
x = np.linspace(-Lbox / 2, Lbox / 2, N, endpoint=False)
dx = x[1] - x[0]
p = 2 * np.pi * np.fft.fftfreq(N, d=dx)            # momentum grid (hbar = 1)

for sigma in (0.5, 2.0, 8.0):
    psi = np.exp(-x**2 / (4 * sigma**2))           # Gaussian with position spread sigma
    prob_x = np.abs(psi) ** 2 / np.sum(np.abs(psi) ** 2)
    phi = np.fft.fft(psi)                          # the same state in momentum space
    prob_p = np.abs(phi) ** 2 / np.sum(np.abs(phi) ** 2)
    sx = np.sqrt(np.sum(x**2 * prob_x) - np.sum(x * prob_x) ** 2)
    sp_ = np.sqrt(np.sum(p**2 * prob_p) - np.sum(p * prob_p) ** 2)
    print(f"sigma_x = {sx:.3f}, sigma_p = {sp_:.3f}, product = {sx * sp_:.4f}")
```

```text
sigma_x = 0.500, sigma_p = 1.000, product = 0.5000
sigma_x = 2.000, sigma_p = 0.250, product = 0.5000
sigma_x = 8.000, sigma_p = 0.062, product = 0.5000
```

Squeeze in $x$, spread in $p$; the product stays pinned at $\hbar/2 = 0.5$. For the particle-in-a-box ground state the product is about $0.568\hbar$, a little above the limit, because a sine hump isn't a Gaussian.

#### Energy and Time

You'll see $\Delta E\,\Delta t \gtrsim \hbar/2$. It's real but different in kind: time isn't an operator in quantum mechanics, so this isn't a Robertson relation. It means that a state that lives only for a time $\tau$ has an energy spread of about $\hbar/\tau$. Short-lived excited states emit spectral lines with a natural width; an ultrashort laser pulse has a broad spectrum. It does **not** mean energy conservation can be "borrowed against" for a while.

> [!WARNING]
> **Not the observer effect.** Heisenberg's first explanation (a photon kicking an electron as you look at it) is a real effect, but it's not the principle. The uncertainty relation holds for the state itself, before anyone measures anything. See Section 38 for the myth roundup.

> **Try It Yourself (10 mins):** (a) Estimate the minimum kinetic energy of a proton confined to a nucleus of size $\sigma_x = 5 \times 10^{-15}$ m using $\sigma_p \ge \hbar/2\sigma_x$ and $K \approx \sigma_p^2/2m$. Give it in MeV. (b) An excited atomic state lives about 16 ns. Estimate the natural linewidth $\Delta E \approx \hbar/\tau$ in eV and as a frequency $\Delta E/h$. (c) Modify the code to use the box ground state $\sqrt{2}\sin(\pi x)$ on $0 < x < 1$ (zero elsewhere) and confirm the product is near 0.568.

## Part 4: Spin, Qubits and Entanglement

Wavefunctions over space are infinite-dimensional vectors. Spin gives us the simplest possible quantum system, a two-dimensional one, and it turns out that two dimensions are enough to show off almost everything strange about quantum mechanics: superposition, measurement, entanglement and Bell's theorem. They're also exactly what a **qubit** is, so this part ends with the basics of quantum computing.

### 20. Spin and the Stern-Gerlach Experiment

#### Why It Matters

Spin is why magnets work, why MRI scanners can image soft tissue, why electrons fill atoms in the pattern that makes chemistry, and why the simplest qubits exist. It's also the cleanest place to watch quantum measurement in action.

#### The Experiment

In 1922 Otto Stern and Walther Gerlach fired a beam of silver atoms through a magnetic field that was stronger at the top than the bottom. A tiny magnet in such a field feels a force that depends on its orientation. Classically, atoms arrive with magnets pointing every which way, so the beam should smear into a vertical stripe. Instead it split cleanly into **two** spots: one deflected up, one down.

Silver's outer electron carries an intrinsic angular momentum called **spin**, and its component along any axis you measure comes out as only $+\hbar/2$ or $-\hbar/2$, nothing in between. We call these "spin up" and "spin down." Electrons, protons and neutrons are all **spin-1/2** particles. Spin is not literally a ball spinning (an electron would have to rotate faster than light to carry that much angular momentum with any reasonable size); it's an intrinsic property, like charge, that behaves like angular momentum in every measurable way.

#### Chaining Magnets

The real lesson comes from putting Stern-Gerlach (SG) devices in a row:

1. **SG along z, keep only the up beam, then SG along z again:** 100% up. Measurements repeat.
2. **SG along z, keep up, then SG along x:** 50% $+x$, 50% $-x$. Fair enough: z-up says nothing about x.
3. **SG along z, keep up, SG along x, keep $+x$, then SG along z again:** 50% up, 50% down. The particles that were definitely z-up before the x measurement have forgotten it.

```mermaid
flowchart LR
    S["Silver atoms (random spins)"] --> Z1["SG along z"]
    Z1 -->|"up, 50%"| X["SG along x"]
    Z1 -->|"down, 50%"| B1["blocked"]
    X -->|"+x, 50%"| Z2["SG along z again"]
    X -->|"-x, 50%"| B2["blocked"]
    Z2 -->|"up, 50%"| U["detector"]
    Z2 -->|"down, 50%"| D["detector"]
```

Measuring x erased the z information. The z and x spin components are incompatible observables, like position and momentum (their operators don't commute, Section 18). There's no hidden list of "z value and x value" each atom carries around; at least, not one that survives the experiments of Section 24.

#### The Math

A spin state is a two-component complex vector. With the z-basis $\mathbf{e}_\uparrow = (1, 0)$ and $\mathbf{e}_\downarrow = (0, 1)$, the spin operators are $\hat{S}_i = \frac{\hbar}{2}\sigma_i$, built from the **Pauli matrices**

$$
X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix},\quad
Y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix},\quad
Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}
$$

(often written $\sigma_x, \sigma_y, \sigma_z$). Each has eigenvalues $\pm1$, so each spin component has measured values $\pm\hbar/2$. You found $X$'s eigenvectors in Section 10: $\frac{1}{\sqrt2}(1, \pm1)$ are the $\pm x$ states.

#### Worked Example

**A spin is prepared in the $+x$ state. What are the probabilities of up and down along z? Along x?**

1. $+x = \frac{1}{\sqrt2}(1, 1) = \frac{1}{\sqrt2}\mathbf{e}_\uparrow + \frac{1}{\sqrt2}\mathbf{e}_\downarrow$.
2. Born rule: $P(\uparrow) = |1/\sqrt2|^2 = \frac{1}{2}$, $P(\downarrow) = \frac{1}{2}$. That's step 2 of the chain above.
3. Along x the state *is* an eigenvector, so $P(+x) = 1$.

> **Try It Yourself (5 mins):** (a) Find the eigenvectors of $Y$ (the $\pm y$ spin states). (b) A spin is in $+y$. What are the probabilities for z? For x? (c) Prepare a spin in $\cos(\theta/2)\,\mathbf{e}_\uparrow + \sin(\theta/2)\,\mathbf{e}_\downarrow$. Show that $\langle Z \rangle = \cos\theta$ and $\langle X \rangle = \sin\theta$: the state points at angle $\theta$ from the z axis in the x-z plane.

### 21. Dirac Notation and the Qubit

#### Why It Matters

Every quantum computing paper, textbook and software library uses **Dirac notation** (bra-ket notation). It looks odd for about a day and then becomes the most convenient notation you've ever used. And with it, a qubit is easy to define.

#### Kets, Bras and Brackets

- A **ket** $\ket{\psi}$ is a state vector, a column.
- A **bra** $\bra{\phi}$ is its conjugate transpose, a row: $\bra{\phi} = \ket{\phi}^\dagger$.
- A **bracket** $\braket{\phi}{\psi}$ is the inner product of Section 9, a number.
- $\bra{\phi}\hat{A}\ket{\psi}$ is a "matrix element," and $\bra{\psi}\hat{A}\ket{\psi} = \langle A \rangle$ is an expectation value.

So the Born rule reads: the probability of finding state $\ket{\psi}$ in state $\ket{\phi}$ is $|\braket{\phi}{\psi}|^2$. Clean.

#### The Qubit

A **qubit** is any two-level quantum system: an electron's spin, a photon's polarization, two energy levels of an ion, or the two lowest states of a superconducting circuit. We name its basis states $\ket{0}$ and $\ket{1}$ (the **computational basis**), and a general state is

$$
\ket{\psi} = \alpha\ket{0} + \beta\ket{1}, \qquad |\alpha|^2 + |\beta|^2 = 1
$$

Measuring in the computational basis gives 0 with probability $|\alpha|^2$ and 1 with probability $|\beta|^2$. Two other states are so common they have names:

$$
\ket{+} = \frac{\ket{0} + \ket{1}}{\sqrt2}, \qquad \ket{-} = \frac{\ket{0} - \ket{1}}{\sqrt2}
$$

Both give 50/50 in the computational basis, yet they're different states: the relative sign shows up when they interfere, or when you measure in the $\ket{\pm}$ basis instead.

#### The Bloch Sphere

Throw away the unobservable global phase and every qubit state can be written as $\ket{\psi} = \cos\frac{\theta}{2}\ket{0} + e^{i\varphi}\sin\frac{\theta}{2}\ket{1}$, a point on a sphere with polar angle $\theta$ and azimuth $\varphi$. $\ket{0}$ is the north pole, $\ket{1}$ the south pole, and $\ket{\pm}$ sit on the equator along $\pm x$. Single-qubit gates are rotations of this sphere. It's the best mental picture for one qubit, though it doesn't extend to several.

#### Many Qubits: The Tensor Product

Two qubits have four basis states: $\ket{00}, \ket{01}, \ket{10}, \ket{11}$. In general $n$ qubits need $2^n$ complex amplitudes. The combined state of two independent qubits is the **tensor (Kronecker) product**:

$$
(\alpha\ket{0} + \beta\ket{1}) \otimes (\gamma\ket{0} + \delta\ket{1}) = \alpha\gamma\ket{00} + \alpha\delta\ket{01} + \beta\gamma\ket{10} + \beta\delta\ket{11}
$$

That $2^n$ growth is both the promise of quantum computing (a lot of room to compute in) and the reason simulating it classically gets hard: 50 qubits need $2^{50} \approx 10^{15}$ amplitudes, about 18 petabytes at 16 bytes each.

#### Worked Example

**For $\ket{\psi} = \frac{1}{\sqrt2}(\ket{0} + i\ket{1})$, find $P(0)$, $P(+)$.**

1. $P(0) = |\braket{0}{\psi}|^2 = |1/\sqrt2|^2 = \frac{1}{2}$.
2. $\braket{+}{\psi} = \frac{1}{\sqrt2}(\bra{0} + \bra{1}) \cdot \frac{1}{\sqrt2}(\ket{0} + i\ket{1}) = \frac{1}{2}(1 + i)$.
3. $P(+) = \frac{1}{4}|1 + i|^2 = \frac{1}{4} \cdot 2 = \frac{1}{2}$.

Fifty-fifty in both bases. This is the $+y$ state, on the equator of the Bloch sphere pointing along y, so it's unbiased with respect to both z and x measurements.

```python
import numpy as np

ket0, ket1 = np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)
plus = (ket0 + ket1) / np.sqrt(2)
psi = (ket0 + 1j * ket1) / np.sqrt(2)
print("P(0) =", round(abs(np.vdot(ket0, psi)) ** 2, 3), " P(+) =", round(abs(np.vdot(plus, psi)) ** 2, 3))
print("|+> (x) |0> =", np.kron(plus, ket0).round(3))
```

```text
P(0) = 0.5  P(+) = 0.5
|+> (x) |0> = [0.707+0.j 0.   +0.j 0.707+0.j 0.   +0.j]
```

The Kronecker product's ordering, $\ket{00}, \ket{01}, \ket{10}, \ket{11}$, with the first qubit as the most significant bit, is the convention we'll use in Part 5. (Qiskit orders qubits the other way around, which has confused everyone at least once.)

> **Try It Yourself (5 mins):** (a) Where on the Bloch sphere is $\ket{-}$? $\ket{1}$? (b) Write $\ket{0}$ in the $\ket{\pm}$ basis. (c) Compute $\ket{1} \otimes \ket{+}$ by hand and with `np.kron`.

### 22. Measurement, Collapse and the Interpretations Debate

#### Why It Matters

This is where quantum mechanics gets philosophical, and where most of the internet nonsense comes from. The practical rules are uncontroversial and work perfectly. The question of what is "really" happening is genuinely open. A pro enough engineer knows which is which.

#### The Practical Rules

1. Between measurements, a state evolves smoothly and deterministically by the Schrödinger equation (a unitary evolution).
2. A measurement gives one eigenvalue at random, with Born-rule probabilities.
3. Right after, the state is the corresponding eigenvector. Measure again immediately and you get the same answer. This update is called **collapse** (or reduction, or projection).

Rule 3 is what you saw in the Stern-Gerlach chain. It's also why you can't learn an unknown qubit state from one copy: one measurement gives one bit and destroys the rest. Relatedly, the **no-cloning theorem** says no device can copy an arbitrary unknown quantum state, a fact that quantum cryptography (Section 37) relies on.

#### The Measurement Problem

Rules 1 and 3 seem to conflict. A measuring device is made of atoms, which should obey rule 1. Then a detector looking at a superposition should itself end up in a superposition of "saw up" and "saw down." Yet we always see one result. When, exactly, does rule 3 take over, and why? That's the **measurement problem**. Schrödinger's cat (1935) was his deliberately absurd illustration of it, not a claim that cats are half dead.

#### Decoherence: Most of the Answer, Not All

When a quantum system interacts with its environment (air molecules, stray photons, the detector's trillions of atoms), information about its state leaks out and becomes entangled with the environment. The superposition doesn't vanish, but its parts can no longer interfere in any experiment you could practically do, so they act like separate classical alternatives. That's **decoherence**, and it explains why you never see cats in superposition, why the which-way detector of Section 7 kills the fringes, and why qubits are so fragile. It happens extremely fast for big, warm objects. What decoherence alone doesn't explain is why *one* particular outcome is the one you experience. That's where interpretations differ.

#### The Interpretations, Briefly and Fairly

| Interpretation | The wavefunction is... | Collapse is... | Cost or worry |
| :--- | :--- | :--- | :--- |
| **Copenhagen** (and textbook) | a tool for predicting results | a rule applied when results are recorded | vague about what counts as a measurement |
| **Many-worlds** (Everett, 1957) | real, and all there is | never; every outcome happens in a branch | explaining where Born probabilities come from |
| **Pilot wave** (de Broglie, Bohm) | real, guiding particles with definite positions | apparent only | explicitly nonlocal dynamics |
| **Objective collapse** (GRW and others) | real | a physical process, rare for small systems | modifies the equations; testable, not yet seen |
| **QBism and relational views** | an agent's information or a relation between systems | an update of information | what the world is like between agents |

All but objective collapse make **identical predictions** for every experiment we know how to do, so the choice is currently about taste, simplicity and philosophy, not data. Physicists split across them, and many shrug and "shut up and calculate." You may pick a favorite; just don't let anyone tell you that theirs is proven.

> [!NOTE]
> **Consciousness isn't required by any mainstream interpretation.** Some early writers speculated about it; modern versions locate the "cut" at decoherence, at branching, or in the dynamics itself. A Geiger counter is an observer.

> **Try It Yourself (10 mins):** (a) A qubit in $\ket{+}$ is measured in the computational basis and gives 1. It's then measured in the $\ket{\pm}$ basis. What are the probabilities? (b) Explain in two sentences why being able to copy an unknown state would let you determine it. (c) Read one short article each by advocates of two different interpretations (see Appendix C) and write down one experiment on which they'd predict different results. Can you find one?

### 23. Entanglement

#### Why It Matters

Entanglement is the resource behind quantum teleportation, quantum key distribution, and the speedups of quantum algorithms. It's also what Einstein called "spooky action at a distance" and spent decades doubting. It is real, routine in labs, and misunderstood almost everywhere.

#### The Definition

A two-qubit state is a **product state** if it can be written as $\ket{a} \otimes \ket{b}$, one state per qubit. Otherwise it's **entangled**. The most famous entangled state is a **Bell state**:

$$
\ket{\Phi^+} = \frac{\ket{00} + \ket{11}}{\sqrt2}
$$

#### Worked Example: Proving It's Entangled

Suppose $\ket{\Phi^+}$ were a product $(\alpha\ket{0} + \beta\ket{1})(\gamma\ket{0} + \delta\ket{1}) = \alpha\gamma\ket{00} + \alpha\delta\ket{01} + \beta\gamma\ket{10} + \beta\delta\ket{11}$.

1. Matching $\ket{01}$: $\alpha\delta = 0$, so $\alpha = 0$ or $\delta = 0$.
2. If $\alpha = 0$, the $\ket{00}$ coefficient $\alpha\gamma = 0$, but we need $1/\sqrt2$. Contradiction.
3. If $\delta = 0$, the $\ket{11}$ coefficient $\beta\delta = 0$, but we need $1/\sqrt2$. Contradiction.

No product works. The two qubits don't have individual states at all; only the pair does.

#### What You See

Measure both qubits of $\ket{\Phi^+}$ in the computational basis: you get 00 or 11, each half the time, never 01 or 10. Perfectly correlated. So far a classical trick could do that: put a red ball in one box and a red ball in the other, or blue and blue, at random.

The quantum part: measure both in the $\ket{\pm}$ basis and you *also* get perfect correlation. (Rewrite $\ket{\Phi^+}$ in that basis and it becomes $\frac{1}{\sqrt2}(\ket{++} + \ket{--})$.) In fact, if both sides measure along the same axis in the x-z plane, they always agree. A pair of balls can carry a predetermined answer for one question; carrying consistent answers for every possible question, in a way that matches all of quantum mechanics' predictions for *mismatched* questions too, is what turns out to be impossible. That's the next section.

#### No Faster-Than-Light Signaling

If Alice measures her qubit and gets 0, Bob's qubit is now $\ket{0}$, however far away it is. Doesn't that send a message? No. Look at Bob's statistics on his own: whatever Alice does, or doesn't do, Bob sees 50/50 random results in any basis he picks. Only when the two compare notes, over an ordinary channel at or below light speed, do the correlations appear. This is the **no-signaling theorem**, and it holds for every possible measurement strategy. Entanglement gives correlation, not communication.

> [!CAUTION]
> **"Quantum entanglement enables instant communication" is always false.** If you see it in a headline or a product pitch, you've learned something about the headline, not about physics.

> **Try It Yourself (10 mins):** (a) Show that $\frac{1}{\sqrt2}(\ket{++} + \ket{--})$ equals $\frac{1}{\sqrt2}(\ket{00} + \ket{11})$ by expanding. (b) Is $\frac{1}{2}(\ket{00} + \ket{01} + \ket{10} + \ket{11})$ entangled? Find a product form or prove there isn't one. (c) For $\ket{\Phi^+}$, compute the probability that Bob gets 0 when Alice measures first and gets 1, and when Alice doesn't measure at all. Does Bob's overall $P(0)$ change?

### 24. Bell's Inequality and CHSH

#### Why It Matters

In 1935 Einstein, Podolsky and Rosen argued that quantum mechanics must be incomplete: the particles must carry hidden instructions. For 30 years this looked like philosophy. Then John Bell showed in 1964 that it's an **experimental question**, and the experiments have answered it. This is one of the deepest results in all of science, and you'll reproduce it in Section 34.

#### The Game

Alice and Bob each receive one particle of a pair and are far apart. Each picks one of two measurement settings at random: Alice chooses $a$ or $a'$, Bob chooses $b$ or $b'$. Each measurement gives $+1$ or $-1$. After many rounds they compute the average product of their results, the **correlation** $E(a, b)$, for each setting pair, and combine them into

$$
S = E(a, b) + E(a, b') + E(a', b) - E(a', b')
$$

This is the **CHSH** form of Bell's inequality, from Clauser, Horne, Shimony and Holt (1969).

#### The Classical Limit: $|S| \le 2$

Suppose the particles carry **local hidden variables**: predetermined answers $A, A'$ for Alice's two settings and $B, B'$ for Bob's, each $\pm1$, fixed at the source and not influenced by the faraway choice. In any single round,

$$
A(B + B') + A'(B - B')
$$

Either $B = B'$, so the first bracket is $\pm2$ and the second is 0, or $B = -B'$, so the reverse. Either way the expression is $\pm 2$. Averaging over many rounds can't exceed the largest single value, so $|S| \le 2$. That's the whole proof, and it assumes only locality, predetermined outcomes, and that the settings are chosen independently of the hidden variables.

#### The Quantum Prediction: $2\sqrt2$

For $\ket{\Phi^+}$ with measurements along angles $\alpha$ and $\beta$ in the x-z plane (the observable $\cos\alpha\, Z + \sin\alpha\, X$ on each side), quantum mechanics predicts

$$
E(\alpha, \beta) = \cos(\alpha - \beta)
$$

Pick $a = 0°$, $a' = 90°$, $b = 45°$, $b' = -45°$. Then three of the angle differences are $45°$ in magnitude and one ($a'$ to $b'$) is $135°$:

$$
S = 3\cos 45° - \cos 135° = \frac{3}{\sqrt2} + \frac{1}{\sqrt2} = 2\sqrt2 \approx 2.83
$$

That violates $|S| \le 2$, and $2\sqrt2$ is the most quantum mechanics allows (the **Tsirelson bound**).

![Correlation versus angle difference: the quantum cosine curve bulges above the straight-line correlation of a simple local model at ±45 degrees and dips below it at 135 degrees, the angles used in the CHSH test.](figures/fig_chsh.svg)

*Figure 10. Quantum correlations (blue) versus a simple local hidden-variable model (red dashed). At the CHSH angles the cosine sits outside what any local model can reach in combination.*

#### What the Experiments Say

Starting with Clauser and Freedman (1972) and Aspect's group (1982), experiments found violations in agreement with quantum mechanics. Skeptics pointed to **loopholes**: detectors missing too many particles, or settings chosen too slowly to rule out a light-speed message between the sides. In 2015 three groups (at Delft, Vienna and NIST in Boulder) closed both major loopholes in the same experiments, and still saw violations. The 2022 Nobel Prize recognized this line of work.

#### What It Does and Doesn't Mean

- It **does** mean no theory with local, predetermined outcomes can reproduce nature. At least one of locality, pre-existing values ("realism"), or free choice of settings has to go. Different interpretations (Section 22) give up different ones.
- It **doesn't** allow faster-than-light signaling (Section 23). Each side's results alone are 50/50 noise.
- It **doesn't** prove consciousness, telepathy, or that "everything is connected" in any useful sense.
- It **does** power device-independent cryptography and certified random number generators, which trust the inequality violation rather than the hardware.

> **Try It Yourself (10 mins):** (a) Recompute $S$ for $a = 0$, $a' = 90°$, $b = 30°$, $b' = -30°$. Is it still above 2? (b) Show that for the simple local model $E = 1 - 2|\Delta|/\pi$ (with $|\Delta| \le \pi$), the CHSH angles give exactly $S = 2$. (c) Why can't Alice and Bob use this setup to send a message? Answer in one sentence.

### 25. Quantum Gates and Circuits

#### Why It Matters

A quantum computer runs **circuits**: sequences of gates applied to qubits, followed by measurement. Once you can read a circuit diagram and multiply the matrices, you can follow any quantum computing tutorial.

#### Single-Qubit Gates

Gates are unitary matrices (Section 10), so they're reversible and preserve probability.

| Gate | Matrix | Effect |
| :--- | :--- | :--- |
| $X$ (NOT) | $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ | $\ket{0} \leftrightarrow \ket{1}$ |
| $Z$ | $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ | flips the sign of $\ket{1}$ |
| $H$ (Hadamard) | $\frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ | $\ket{0} \to \ket{+}$, $\ket{1} \to \ket{-}$ |
| $S$ | $\begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}$ | quarter turn about z |
| $T$ | $\begin{pmatrix} 1 & 0 \\ 0 & e^{i\pi/4} \end{pmatrix}$ | eighth turn about z |
| $R_y(\theta)$ | $\begin{pmatrix} \cos\frac{\theta}{2} & -\sin\frac{\theta}{2} \\ \sin\frac{\theta}{2} & \cos\frac{\theta}{2} \end{pmatrix}$ | rotate by $\theta$ about y |

The Hadamard is the workhorse: it creates superpositions, and applied twice it undoes itself ($H^2 = I$).

#### The CNOT

The **controlled-NOT** acts on two qubits: if the control is $\ket{1}$, it flips the target; otherwise it does nothing. On basis states, $\ket{00} \to \ket{00}$, $\ket{01} \to \ket{01}$, $\ket{10} \to \ket{11}$, $\ket{11} \to \ket{10}$. It's the gate that creates entanglement. H, T and CNOT together are **universal**: any quantum computation can be approximated as closely as you like with just those.

#### Worked Example: The Bell Circuit

Start in $\ket{00}$, apply $H$ to qubit 0, then CNOT with qubit 0 as control.

1. $H$ on the first qubit: $\ket{00} \to \frac{1}{\sqrt2}(\ket{0} + \ket{1})\ket{0} = \frac{1}{\sqrt2}(\ket{00} + \ket{10})$.
2. CNOT: $\ket{00}$ stays, $\ket{10} \to \ket{11}$. Result: $\frac{1}{\sqrt2}(\ket{00} + \ket{11}) = \ket{\Phi^+}$.

Two gates, one entangled pair. Here it is as a block diagram (real circuit diagrams draw qubits as horizontal wires; Quirk or Qiskit will draw those for you):

```mermaid
flowchart LR
    Q0["qubit 0: |0>"] --> H0["H"]
    H0 --> C["CNOT control"]
    Q1["qubit 1: |0>"] --> T["CNOT target"]
    C -.-> T
    C --> M0["measure"]
    T --> M1["measure"]
    M0 --> R["results: 00 or 11, 50/50"]
    M1 --> R
```

#### Reading a Circuit as Math

Time runs left to right on the diagram, but matrices act right to left: a circuit $A$ then $B$ then $C$ is the unitary $CBA$. On $n$ qubits a single-qubit gate on qubit $k$ is $I \otimes \cdots \otimes G \otimes \cdots \otimes I$, a $2^n \times 2^n$ matrix. Real simulators never build that big matrix; they apply the small gate directly to the right axis of the state array, which is what you'll do in Section 33.

> **Try It Yourself (10 mins):** (a) Show that $HZH = X$ by multiplying matrices. (b) What does the Bell circuit produce if you start from $\ket{10}$ instead? From $\ket{01}$? (These are the other Bell states.) (c) Build the Bell circuit in Quirk (algassert.com/quirk) and watch the output amplitudes.

### 26. Deutsch-Jozsa and Grover: What Quantum Speedups Look Like

#### Why It Matters

Quantum computers aren't faster at everything. They win on specific problems where interference can make wrong answers cancel and right ones add up. These two small algorithms show the trick in its cleanest forms.

#### The Oracle Model

Both algorithms ask questions of a black-box function $f(x)$ that outputs 0 or 1 for $n$-bit inputs. Quantum algorithms usually query it as a **phase oracle**: $\ket{x} \to (-1)^{f(x)}\ket{x}$. It doesn't output $f(x)$ directly; it marks the inputs where $f = 1$ with a minus sign, and interference does the rest.

#### Deutsch-Jozsa (1992)

**The promise:** $f$ is either **constant** (same output for every input) or **balanced** (0 for exactly half the inputs, 1 for the other half). Which?

A classical computer that must be certain may need $2^{n-1} + 1$ queries: it could see the same output on half the inputs and still not know. The quantum algorithm uses **one**:

1. Start in $\ket{0\cdots0}$ and apply $H$ to every qubit, making an equal superposition of all $2^n$ inputs.
2. Apply the phase oracle once.
3. Apply $H$ to every qubit again and measure.

If $f$ is constant, every amplitude got the same sign, the final Hadamards undo the first ones, and you get $\ket{0\cdots0}$ with certainty. If $f$ is balanced, the signs cancel exactly in the $\ket{0\cdots0}$ amplitude (it's proportional to the sum of $(-1)^{f(x)}$, which is zero), and you never see all zeros.

**Honest caveat:** a classical computer allowed a tiny chance of error can guess with a handful of random queries. Deutsch-Jozsa is a teaching example of interference, not a useful speedup. Its descendants (Simon's algorithm, then Shor's) are where the real power showed up.

#### Grover's Search (1996)

**The problem:** among $N$ items, exactly one is marked, and the only way to check is the oracle. Classically you need about $N/2$ checks on average. Grover's algorithm needs about $\frac{\pi}{4}\sqrt{N}$.

The picture is geometric. Start in the equal superposition $\ket{s}$, which overlaps the marked state $\ket{w}$ with amplitude $1/\sqrt N$, a small angle $\theta$ away from the "not $w$" direction with $\sin\theta = 1/\sqrt N$. Each **Grover iteration** does two reflections:

1. **Oracle:** flip the sign of the marked item's amplitude.
2. **Diffusion:** reflect every amplitude about the average amplitude ($a_i \to 2\bar{a} - a_i$).

Two reflections make a rotation by $2\theta$ toward $\ket{w}$. After $k$ iterations the success probability is $\sin^2((2k+1)\theta)$. Rotate too far and you overshoot, so stopping at the right count matters.

#### Worked Example

**$N = 8$ (3 qubits). How many iterations, and what's the success probability?**

1. $\sin\theta = 1/\sqrt8$, so $\theta \approx 20.7°$.
2. Best $k$: make $(2k+1)\theta$ close to $90°$. $k = 1$ gives $62.1°$; $k = 2$ gives $103.5°$, slightly past but closer.
3. $P(k=2) = \sin^2(103.5°) \approx 0.945$. Versus $1/8 = 0.125$ for a random guess.

You'll see exactly 0.945 come out of your simulator in Section 34.

#### Keep the Speedups in Perspective

Grover's speedup is **quadratic**, not exponential, and it's provably the best possible for unstructured search. Shor's factoring algorithm (1994) is exponentially faster than the best known classical methods, which is why it threatens today's RSA and elliptic-curve cryptography once large error-corrected machines exist. Quantum computers are not believed to solve NP-complete problems efficiently. The most likely early wins are in simulating molecules and materials, which is a quantum problem to begin with.

> **Try It Yourself (10 mins):** (a) For $N = 1024$, how many Grover iterations are optimal, and how many classical queries would you expect on average? (b) In Deutsch-Jozsa with $n = 2$, write out the amplitude of $\ket{00}$ after step 3 for $f = (0, 1, 1, 0)$. (c) Why does Grover's algorithm get worse if you run too many iterations?

### 27. Why Quantum Computing Is Hard: Noise and Error Correction

#### Why It Matters

If quantum computers are so powerful, why can't you buy one that breaks encryption? Because qubits are fragile, and protecting them is the central engineering problem of the field. Understanding this will help you read quantum news without either hype or dismissal.

#### Three Problems Classical Bits Don't Have

- **Decoherence.** Every qubit is slowly entangling with its environment (Section 22). Its relaxation time $T_1$ (how long before $\ket{1}$ decays to $\ket{0}$) and dephasing time $T_2$ (how long the relative phase survives) range from microseconds to seconds depending on the technology, and a computation has to finish well inside them.
- **Analog errors.** A gate is a rotation by some angle, and a rotation that's off by a fraction of a degree is a small error that compounds. Today's best two-qubit gates have error rates around a tenth of a percent to a percent, compared with essentially zero for a transistor.
- **You can't just copy and check.** Classical error correction copies bits and takes a majority vote. The no-cloning theorem forbids copying unknown qubit states, and measuring a qubit to check it destroys its superposition.

#### The Trick: Measure Parities, Not Data

Quantum error correction spreads one **logical qubit** across many **physical qubits** and measures only joint properties that reveal errors without revealing the data. The simplest example, the **3-qubit bit-flip code**, encodes $\alpha\ket{0} + \beta\ket{1}$ as $\alpha\ket{000} + \beta\ket{111}$ (with CNOTs, not copying). Now measure "do qubits 1 and 2 agree?" and "do qubits 2 and 3 agree?" using extra helper qubits. Those answers (the **syndrome**) say which qubit, if any, flipped, but they're the same whatever $\alpha$ and $\beta$ are, so the superposition survives. Flip the culprit back and carry on.

A full code also has to catch phase flips, and the leading design, the **surface code**, arranges qubits on a 2D grid with parity checks on neighboring groups. Its **code distance** $d$ sets how many errors it can catch, and the **threshold theorem** says that if physical error rates are below a threshold (roughly 1% for the surface code), making the code bigger makes the logical qubit exponentially better.

#### Where Things Stand (December 2026)

In December 2024, Google Quantum AI reported in *Nature* that surface-code logical qubits on its 105-qubit Willow chip got better as the code grew from distance 3 to 5 to 7, with the logical error rate roughly halving at each step, an important first demonstration of "below threshold" operation. Other groups are pursuing trapped ions, neutral atoms in optical tweezers, photonics, and spin qubits in silicon, each with different trade-offs in speed, connectivity and error rates.

For scale: a 2025 resource estimate by Craig Gidney (Google) put factoring a 2048-bit RSA key at somewhat under a million noisy physical qubits running for under a week, under stated assumptions about error rates and speed. That's down from about 20 million in a 2019 estimate, but today's machines have on the order of hundreds to low thousands of physical qubits. Organizations are already moving to **post-quantum cryptography** (NIST published its first such standards in 2024), because encrypted data stolen today could be decrypted later.

> [!IMPORTANT]
> **How to read a quantum hardware headline.** Ask: physical or logical qubits? What are the two-qubit gate error rates? Was the task useful, or a benchmark chosen to be hard for classical computers? Has the result been published and reproduced, and has a better classical algorithm since closed the gap? "Quantum advantage" claims have a history of being narrowed by improved classical methods.

> **Try It Yourself (10 mins):** (a) In the 3-qubit bit-flip code, list the syndrome (agree/disagree for pairs 1-2 and 2-3) for no error and for a flip on each of the three qubits. (b) If each physical qubit independently flips with probability $p = 0.01$, the code fails when two or more flip. Estimate the logical failure probability. Is it better than 0.01? (c) Why can't this code correct a $Z$ (phase) error?

## Part 5: Hands-On: Build a Quantum Lab in Python

Time to build. Over the next seven sections you'll write a small, honest quantum lab: a solver that finds the bound states of any 1D potential, a time-evolution engine that films a wavepacket tunneling through a barrier, and a qubit simulator that runs a Bell test and two quantum algorithms. Every number in the earlier parts that came from a computer came from this code. Each file is short enough to read in one sitting, and each is checked against an answer you already know before it's trusted with one you don't.

### 28. The Plan: Units, Grids and the Project Layout

#### The Project

```mermaid
flowchart TD
    A["bound_states.py: finite-difference eigensolver"] --> B["check: particle in a box (Section 29)"]
    A --> C["wells.py: harmonic and double wells (Section 30)"]
    D["wavepacket.py: split-operator evolution"] --> E["plot_snapshots.py and energy_scan.py (Section 32)"]
    F["qubits.py: state-vector simulator (Section 33)"] --> G["bell_test.py: CHSH (Section 34)"]
    F --> H["algorithms.py: Deutsch-Jozsa and Grover (Section 34)"]
```

Make a folder (`mkdir -p ~/quantum-lab && cd ~/quantum-lab`), save each file there as you go, and run it with the `qpy` alias from Section 2. The finished files also live in the `code/` folder of this guide's repository.

#### Units: $\hbar = m = 1$

In simulation we set $\hbar = 1$ and $m = 1$. The time-dependent Schrödinger equation becomes

$$
i\,\partial_t\psi = -\tfrac{1}{2}\,\partial_x^2\psi + V(x)\,\psi
$$

Lengths, energies and times are then in "natural" units for whatever system you have in mind. For an electron, if you choose a length unit of $a$, the energy unit is $\hbar^2/(ma^2)$ and the time unit is $ma^2/\hbar$. With $a$ = 1 nm that's about 76 meV and 8.6 fs. Do the physics in clean units, convert once at the end.

#### Grids: Turning Functions Into Arrays

A wavefunction becomes an array of values on equally spaced points $x_j$, spacing $dx$. Two derivatives are all we need:

- **Second derivative by finite differences:** $\psi''(x_j) \approx \dfrac{\psi_{j+1} - 2\psi_j + \psi_{j-1}}{dx^2}$. The error shrinks like $dx^2$.
- **Derivatives by FFT:** in momentum space, $\partial_x$ is just multiplication by $ik$. The FFT moves between the two pictures in $N\log N$ time and is extremely accurate for smooth functions.

The rule of thumb for grid spacing: at least 10 to 20 points per shortest wavelength you care about, and enough points to resolve the narrowest feature in the potential. Section 39 shows what happens when you skip the second half of that rule.

> **Try It Yourself (5 mins):** In these units, a particle in a box of length 1 has $E_1 = \pi^2/2 \approx 4.93$. If the "1" means 1 nm and the particle is an electron, convert $E_1$ to eV using the 76 meV energy unit, and compare with the 0.376 eV of Section 13.

### 29. A Finite-Difference Eigensolver (Checked Against the Box)

#### The Idea

Replace $-\frac{1}{2}\partial_x^2$ with the finite-difference formula and the Hamiltonian becomes a matrix: $\frac{1}{dx^2} + V_j$ on the diagonal and $-\frac{1}{2dx^2}$ just above and below it. The TISE $\hat{H}\phi = E\phi$ becomes a matrix eigenvalue problem (Section 10), and the matrix is **tridiagonal**, which SciPy diagonalizes very fast. Leaving the endpoints out of the grid forces $\phi = 0$ just beyond the edges, an infinite wall at each end for free.

```python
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
```

```text
n=1: numeric    4.9348   exact    4.9348
n=2: numeric   19.7392   exact   19.7392
n=3: numeric   44.4131   exact   44.4132
n=4: numeric   78.9566   exact   78.9568
norm of ground state: 1.0
```

The solver reproduces the exact box energies to four or more significant figures, and the error grows with $n$ (higher states wiggle faster, so a fixed grid resolves them less well). That's the pattern to expect from any discretization.

#### Why Check Against the Box First?

Because you know the answer. Every new numerical tool should first be run on a problem with a known solution. If it fails there, nothing else it says can be trusted; if it passes, you've caught most of the indexing, sign and normalization bugs before they can fool you. The finite well of Figure 6 used exactly this function with a different `V`.

> **Try It Yourself (10 mins):** (a) Rerun with 200 and then 20 grid points. How does the error in $E_4$ change? Is it roughly proportional to $dx^2$? (b) Plot `psi[0]` through `psi[3]` with matplotlib and compare with Figure 5. (c) Use the solver for the finite well of Figure 6: grid from $-3$ to $3$, `V = np.where(abs(x) < 1, 0.0, 20.0)`. Do you get 0.92, 3.66 and 8.11?

### 30. Harmonic and Double Wells

#### Same Solver, New Potentials

The power of a general solver: change one line and you're studying a new system.

```python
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
```

```text
harmonic: [0.5 1.5 2.5 3.5 4.5]
double well: [1.3385 1.3483 3.4897 3.8192]
splitting E1 - E0 = 0.0097
```

The harmonic well gives $n + \frac{1}{2}$ on the nose (Section 16). The double well is new territory and has no simple formula.

![Double-well potential with its two lowest states nearly degenerate: an even state with energy 1.3385 and an odd state with energy 1.3483, and their difference, which sits in the left well.](figures/fig_double_well.svg)

*Figure 11. The double well. Left: the two lowest states are an even and an odd combination of "particle in the left well" and "particle in the right well," with almost the same energy. Right: subtracting them gives a state localized on the left.*

#### Tunnel Splitting

Look at the energies: the lowest two are paired, 1.3385 and 1.3483, both well below the 4.0 barrier. If the barrier were infinitely high, the particle-in-left and particle-in-right states would have exactly the same energy. Tunneling through the barrier couples them, and the true stationary states become the symmetric and antisymmetric combinations, split by a small $\Delta E = 0.0097$.

Now use Section 12. Start the particle in the left well: $\psi(0) = (\phi_0 - \phi_1)/\sqrt2$. Each part spins its phase at its own rate, and after a time $t = \pi/\Delta E$ the relative sign has flipped, giving $(\phi_0 + \phi_1)/\sqrt2$: the particle is in the right well. It **oscillates between the wells** with period $2\pi/\Delta E \approx 650$ time units. Raise the barrier and $\Delta E$ shrinks exponentially, so the hopping slows dramatically.

This is not a toy. The ammonia molecule's nitrogen atom tunnels between two positions on either side of the plane of hydrogens, and the resulting splitting gives a microwave transition near 24 GHz, which powered the first maser (1954). Double wells also describe some superconducting qubits and the charge on a floating gate leaking away.

> **Try It Yourself (10 mins):** (a) Change `V0` to 6.0 and then 8.0. How does the splitting $E_1 - E_0$ change? Plot $\ln\Delta E$ against $\sqrt{V_0}$; is it roughly a straight line? (b) Make the wells unequal by adding `0.05 * x` to `V`. What happens to the two lowest wavefunctions?

### 31. Split-Operator Time Evolution

#### The Problem

To watch a wavefunction move, we need $\psi(t + dt)$ from $\psi(t)$. Formally, $\psi(t + dt) = e^{-i\hat{H}dt}\psi(t)$, but $\hat{H} = \hat{T} + \hat{V}$ is the sum of two operators that don't commute, so you can't just exponentiate each piece.

#### The Trick

Each piece is easy on its own, in the right picture:

- $\hat{V}$ is just multiplication in position space, so $e^{-iVdt}$ multiplies each grid point by a phase.
- $\hat{T} = \hat{p}^2/2$ is just multiplication in momentum space, so $e^{-ik^2dt/2}$ multiplies each FFT bin by a phase.

The **split-operator method** alternates them symmetrically:

$$
e^{-i\hat{H}dt} \approx e^{-i\hat{V}dt/2}\, e^{-i\hat{T}dt}\, e^{-i\hat{V}dt/2}
$$

The error from ignoring the commutator is of order $dt^3$ per step. Each piece is a pure phase, so the method is **exactly unitary**: total probability stays at 1 to machine precision, forever. That's a big advantage over naive methods like forward Euler, which blow up.

```python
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
```

```text
total probability  1.000000
transmitted (x>w/2) 0.5436
reflected   (x<-w/2) 0.4564
plane-wave T at E = 0.72: 0.5452
```

Total probability is conserved to six decimal places, about 54% of the packet tunnels through a barrier taller than its mean energy, and the simulation agrees with the plane-wave formula of Section 15 to about 0.002. The small gap is real physics: the packet contains a spread of momenta, and averaging the formula over that spread closes it.

> [!TIP]
> **Three numerical health checks** for any time evolution: total probability stays 1; for a free packet, $\langle x \rangle$ moves at $k_0$ (Section 12's group velocity); and halving `dt` doesn't change your answer to the digits you care about.

> **Try It Yourself (10 mins):** (a) Set `V0 = 0` and check that the packet's center moves at speed `k0` and its width grows. (Free-packet width: $\sigma(t) = \sigma\sqrt{1 + (t/2\sigma^2)^2}$.) (b) Halve `dt` to `0.025`, then to `0.0125`, and see how the transmitted fraction settles to 4 digits. (c) Replace the `fft` sandwich with nothing (potential only). What happens, and why?

### 32. Watching a Wavepacket Tunnel

#### Film It

`wavepacket.py` saved four snapshots. Plot them:

```python
import numpy as np
import matplotlib.pyplot as plt

data = np.load("wavepacket_snapshots.npz")
x, V = data["x"], data["V"]
fig, axes = plt.subplots(4, 1, figsize=(6.5, 5), sharex=True)
for ax, key in zip(axes, ["t0", "t25", "t50", "t75"]):
    p = np.abs(data[key]) ** 2
    ax.plot(x, p, label=key)
    ax.fill_between(x, 0, V * p.max(), color="gray", alpha=0.5)
    ax.legend(loc="upper left")
axes[-1].set_xlim(-80, 80)
fig.savefig("tunneling.png", dpi=150)
print("saved tunneling.png")
```

![Four snapshots of a Gaussian wavepacket: at t = 0 it approaches the barrier, at t = 25 it piles up against the barrier with interference ripples, at t = 50 it has split into reflected and transmitted parts, and at t = 75 the two parts move apart.](figures/fig_wavepacket.svg)

*Figure 12. A wavepacket with mean energy 0.72 hits a barrier of height 1.0 and width 1.0 (units $\hbar = m = 1$). It splits into a transmitted packet and a reflected packet of roughly equal size. The ripples at $t = 25$ are the incoming and reflected waves interfering.*

#### Read the Movie

- **The packet doesn't split into particles.** It's one wavefunction for one particle, now in two places. Put a detector on each side and each run clicks on one side only, left about 46% of the time and right about 54%.
- **The ripples** at $t = 25$ are standing-wave interference between the incoming and reflected parts, spaced by half the de Broglie wavelength ($\pi/k_0 \approx 2.6$).
- **Both packets spread**, as Section 12 predicted, because their momentum components travel at different speeds.

#### Scan the Energy

```python
import numpy as np
import wavepacket as wp     # reuse the grid, barrier and evolve()

for k0 in (0.8, 1.0, 1.2, 1.4, 1.6):
    psi = np.exp(-((wp.x - wp.x0) ** 2) / (4 * wp.sigma**2) + 1j * k0 * wp.x)
    psi /= np.sqrt(np.sum(np.abs(psi) ** 2) * wp.dx)
    psi = wp.evolve(psi, wp.dt, round(110 / k0 / wp.dt))   # long enough to clear the barrier
    T = np.sum(np.abs(psi[wp.x > wp.w / 2]) ** 2) * wp.dx
    print(f"k0 = {k0}: mean energy {k0**2 / 2:.2f}, transmitted {T:.3f}")
```

```text
k0 = 0.8: mean energy 0.32, transmitted 0.294
k0 = 1.0: mean energy 0.50, transmitted 0.419
k0 = 1.2: mean energy 0.72, transmitted 0.544
k0 = 1.4: mean energy 0.98, transmitted 0.657
k0 = 1.6: mean energy 1.28, transmitted 0.753
```

Transmission rises smoothly with energy, and there's no sharp cutoff at $E = V_0 = 1$: below the barrier, packets still get through; above it, a quarter still bounce back. Classical physics would give a step from 0 to 1 at exactly $E = V_0$.

> **Try It Yourself (15 mins):** (a) Double the barrier width to 2.0 (keep it a whole number of grid points!) and rerun the scan. Which energies are hit hardest? (b) Put two barriers of width 0.5 at $x = \pm 3$ and scan $k_0$ finely from 0.6 to 1.6. Do you find energies where transmission jumps up? (That's **resonant tunneling**, the principle of the resonant tunneling diode.)

### 33. A State-Vector Qubit Simulator

#### The Design

An $n$-qubit state is an array of $2^n$ complex amplitudes. The trick that makes simulators fast: reshape that array into $n$ axes of length 2, one per qubit. A one-qubit gate on qubit $q$ is then a $2\times2$ matrix applied along axis $q$ (`np.tensordot`), and a CNOT is "flip the target axis wherever the control index is 1." No $2^n \times 2^n$ matrices are ever built, which is how real simulators handle 30-plus qubits on a laptop.

```python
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
```

```text
amplitudes: [0.707+0.j 0.   +0.j 0.   +0.j 0.707+0.j]
counts: {'00': 507, '11': 493}
```

Amplitudes $1/\sqrt2$ on $\ket{00}$ and $\ket{11}$ and nothing else: the Bell state of Section 25. The sampled counts are close to 500/500 but not exactly, as real hardware would give.

#### Test It Like You Mean It

Before trusting this code, compare it with brute force: full $2^n \times 2^n$ matrices built with `np.kron`, on random 3-qubit states, for every qubit and all six control-target pairs (done for this code). Same principle as checking the eigensolver against the box.

> **Try It Yourself (15 mins):** (a) Write `full_gate(gate, q, n)` that builds the $2^n \times 2^n$ matrix with `np.kron`, and assert that it agrees with `apply_1q` for random states. (b) Build the 3-qubit **GHZ state** $(\ket{000} + \ket{111})/\sqrt2$ with one H and two CNOTs, and sample it. (c) How much memory would `zero_state(30)` take? (Each complex number is 16 bytes.)

### 34. A Bell Test That Breaks CHSH, and Two Tiny Algorithms

#### The Bell Test

To measure along an angle $\theta$ in the x-z plane, rotate the qubit by $-\theta$ about y and then measure Z. Run the four setting combinations of Section 24, take the average product of the $\pm1$ results for each, and combine:

```python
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
```

```text
E(0, 0) = +0.711
E(0, 1) = +0.707
E(1, 0) = +0.698
E(1, 1) = -0.708
S = 2.824   (local hidden variables: |S| <= 2, quantum max 2*sqrt2 = 2.828)
S exact = 2.8284
S for the hidden-variable model = 1.996
```

The sampled $S$ is about 2.82, comfortably above the classical limit of 2 (with 20,000 shots per setting the statistical uncertainty is about 0.01). The exact value is $2\sqrt2$. The hidden-variable model, where each pair carries a shared random angle and each side answers based only on its own setting, lands right at 2, and no amount of cleverness in a local model can push it above.

> [!NOTE]
> **What this simulation does and doesn't prove.** Your laptop is a classical computer, so obviously it can produce these numbers: it computes the amplitudes for both particles in one place. The point of a real Bell test is that the two detectors are far apart and the settings are chosen too late for any signal to connect them. The simulation shows you what quantum mechanics predicts; the 2015 experiments show that nature agrees.

#### Deutsch-Jozsa and Grover

```python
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
```

```text
DJ constant: P(000) = 1.0
DJ balanced: P(000) = 0.0
after 0 iterations: P(find 101) = 0.125
after 1 iterations: P(find 101) = 0.781
after 2 iterations: P(find 101) = 0.945
after 3 iterations: P(find 101) = 0.330
after 4 iterations: P(find 101) = 0.012
best number of iterations ~ (pi/4)*sqrt(8) = 2.22
```

Deutsch-Jozsa separates constant from balanced with a single oracle call: probability exactly 1 or exactly 0 for the all-zeros result. Grover's search on 8 items climbs from 0.125 to 0.781 to 0.945 after two iterations, exactly the hand calculation in Section 26, and then **overshoots** and falls if you keep going. The diffusion step is one line, `2 * psi.mean() - psi`: reflection about the average amplitude.

#### What You've Built

In about 200 lines you have the core of a quantum chemistry code and a circuit simulator: discretize, diagonalize, evolve unitarily, sample with the Born rule. Professional tools (Qiskit, Cirq, QuTiP) add speed, noise models and hardware backends, but none of it should feel like magic now.

> **Try It Yourself (15 mins):** (a) In `bell_test.py`, change Bob's angles to $b = 0$ and $b' = \pi/2$ (the same as Alice's). What is $S$ now? Why? (b) Run Grover for $n = 6$ (64 items). Find the best iteration count and its success probability, and compare with $\frac{\pi}{4}\sqrt{64}$. (c) Add depolarizing-style noise: after each Grover iteration, with probability 0.05 replace `psi` by a random normalized state. Average 1000 runs. How much does the success probability drop?

## Part 6: Quantum in the Real World

Quantum mechanics isn't a lab curiosity waiting for a killer app. It's already inside most of the technology you touch. This part tours the biggest examples, busts the common myths, and ends with a playbook for when your calculation goes wrong.

### 35. Lasers, LEDs and Transistors

#### Bands: Many Atoms, Many Levels

One atom has sharp energy levels (Section 17). Bring $10^{23}$ atoms together into a crystal and each level splits into so many closely spaced levels that they form continuous **bands**, separated by forbidden **band gaps**. If the highest occupied band is only partly full, electrons can move freely: a **metal**. If it's full and the gap above it is large, nothing moves: an **insulator**. If the gap is modest (silicon's is about 1.12 eV at room temperature), heat or light can lift some electrons across, and adding impurities (**doping**) puts mobile electrons (n-type) or missing-electron **holes** (p-type) in exactly the places you want: a **semiconductor**.

**Transistors** are built from junctions of n- and p-type regions, and a gate voltage controls whether current flows. Without quantum band theory there's no explanation for why silicon behaves this way and copper doesn't. Modern transistors are so small that quantum tunneling through their thinnest layers is a design constraint (Section 15).

#### LEDs: One Electron, One Photon

In a **light-emitting diode**, electrons and holes meet at a p-n junction and recombine, and each recombination can emit a photon with energy close to the band gap. So the material's band gap sets the color: $\lambda \approx 1240/E_g$ (nm, eV). A gallium arsenide phosphide LED with a 1.9 eV gap glows red near 650 nm; indium gallium nitride with about 2.7 eV gives blue near 460 nm. White LEDs are usually blue chips coating a yellow phosphor. Efficient blue LEDs earned Akasaki, Amano and Nakamura the 2014 Nobel Prize. Silicon, with an *indirect* gap (recombination needs a crystal vibration to balance momentum), is a terrible light emitter, which is why LEDs aren't made of it.

#### Lasers: Stimulated Emission

In 1917 Einstein showed that a photon passing an excited atom can trigger it to emit a second photon that is an exact copy: same frequency, direction, phase and polarization. That's **stimulated emission**. Normally more atoms are in the lower state, so light is absorbed more than amplified. Pump the material so that more atoms are in the upper state (**population inversion**), put it between two mirrors (an optical **cavity**), and the light builds up into an intense, coherent beam. Theodore Maiman ran the first laser, using ruby, in 1960. Today the most common lasers are semiconductor diode lasers, in fiber-optic links, barcode scanners and the green-and-red pointers in your drawer.

> [!WARNING]
> **Laser safety.** Lasers are classified by hazard (IEC 60825-1: Class 1, 1M, 2, 2M, 3R, 3B, 4). Class 2 visible lasers (up to 1 mW) are protected by your blink reflex; Class 3R pointers (up to 5 mW) need care; Class 3B and 4 can cause instant eye damage, even from reflections, and need trained users and wavelength-specific safety glasses. Cheap pointers sold as "under 5 mW" often measure far higher. Never aim any laser at people, animals, vehicles or aircraft (aiming at aircraft is a federal crime in the US). *The Pro Enough Guide to Building Lasers, Sonar & Sensing Devices* covers this properly.

#### Worked Example

**What's the longest wavelength a silicon photodiode can detect?** A photon must have at least the band gap energy to lift an electron across: $\lambda_{\max} = 1240/1.12 \approx 1100$ nm. That's why silicon camera sensors see a little into the near infrared (phone cameras catch TV remote flashes near 940 nm) and why telecom detectors at 1550 nm use other materials, like InGaAs.

> **Try It Yourself (5 mins):** (a) A green LED emits at 525 nm. Estimate its band gap. (b) Roughly what minimum forward voltage would you expect across it, and why? (c) A HeNe laser emits at 632.8 nm. What's the photon energy?

### 36. MRI and Atomic Clocks

#### MRI: Listening to Proton Spins

Your body is full of hydrogen nuclei, which are spin-1/2 protons (Section 20). In a strong magnetic field $B$, the spin-up and spin-down states have different energies, and a spin that's in a superposition **precesses** at the **Larmor frequency** $f = \gamma B/2\pi$, about **42.58 MHz per tesla** for protons. An MRI scanner tips the spins with a radio pulse at that frequency and listens to the radio echo as they precess and relax. Magnetic field **gradients** make the frequency depend on position, so a Fourier transform of the signal turns into a map. How fast the signal decays depends on the tissue, which gives MRI its superb soft-tissue contrast, all without ionizing radiation.

**Worked example:** a 1.5 T clinical scanner operates at $42.58 \times 1.5 \approx 63.9$ MHz; a 3 T scanner at about 127.7 MHz. These are FM-radio-like frequencies, which is why MRI rooms are shielded against outside radio noise.

#### Atomic Clocks: Ticking at a Transition

Since 1967 the SI second has been defined by quantum mechanics: it's exactly **9,192,631,770** periods of the radiation from the hyperfine transition in the ground state of cesium-133 (the same kind of transition as hydrogen's 21 cm line, Section 17). A cesium clock steers a microwave oscillator to stay locked on that transition. Because every cesium atom is identical, every such clock agrees. **GPS** works because satellites carry atomic clocks and broadcast precise time; your receiver turns time differences into distances, and 1 ns of timing error is about 30 cm of position error. Newer **optical clocks**, using transitions at hundreds of terahertz in trapped ions or atoms in optical lattices, are far more precise still, and the international metrology community is working toward redefining the second around them.

> **Try It Yourself (5 mins):** (a) What's the proton Larmor frequency in Earth's magnetic field (about 50 μT)? (b) What's the energy difference between proton spin states in a 3 T scanner, in eV? Compare with $k_BT \approx 0.026$ eV at body temperature, and explain why MRI signals are weak.

### 37. Quantum Cryptography and QKD

#### The Idea

**Quantum key distribution (QKD)** lets two parties build a shared secret key whose secrecy rests on physics: an eavesdropper can't measure quantum states without disturbing them (Section 22) or copy them (no-cloning). The first protocol, **BB84**, came from Charles Bennett and Gilles Brassard in 1984.

```mermaid
sequenceDiagram
    participant A as Alice
    participant B as Bob
    A->>B: single photons, each a random bit in a random basis (Z or X)
    Note over B: Bob measures each in a random basis
    B->>A: public channel: which bases I used
    A->>B: public channel: which ones matched
    Note over A,B: keep matching-basis bits (the sifted key)
    A->>B: compare a random sample of bits
    Note over A,B: error rate low? correct errors, shrink key, done
```

If an eavesdropper (Eve) intercepts photons, measures them in her own random basis and resends, she picks the wrong basis half the time, and in those cases Bob's result is random. That shows up as about a **25% error rate** on the bits Alice and Bob compare. Real systems estimate the error rate, and if it's low enough they use **error correction** and **privacy amplification** to distill a shorter key that Eve knows essentially nothing about. **E91** (Artur Ekert, 1991) does the same with entangled pairs and uses a Bell test (Section 24) to certify security.

#### Reality Check

- QKD distributes keys; it doesn't encrypt data. You still need a classical cipher, and an **authenticated** classical channel (which needs a pre-shared secret to start).
- Photons get lost in fiber, so practical links run up to roughly a few hundred kilometers without trusted relay nodes. China's Micius satellite demonstrated satellite-to-ground QKD in 2017.
- Real devices have imperfections (detectors that can be blinded, sources that emit two photons), and published attacks have exploited them. "Provably secure" applies to the ideal protocol.
- For most organizations the main defense against future quantum computers is **post-quantum cryptography**: classical algorithms believed hard even for quantum computers, standardized by NIST in 2024, that run on existing hardware. *The Pro Enough Cybersecurity Primer* has more.

> **Try It Yourself (10 mins):** Simulate BB84 in NumPy: random bits and bases for Alice, random bases for Bob, and (optionally) Eve doing intercept-resend. Compute the error rate on the sifted key with and without Eve. Do you get about 0% and about 25%?

### 38. Common Myths, Busted

| Myth | Reality |
| :--- | :--- |
| "Observing" means a conscious observer | Any interaction that records information counts: a detector, an air molecule (Sections 7 and 22). |
| Entanglement allows faster-than-light communication | The no-signaling theorem forbids it; each side alone sees random noise (Section 23). |
| The uncertainty principle is about clumsy instruments | It's a property of the state itself, a Fourier fact about waves (Section 19). |
| Quantum computers try every answer at once | They manipulate amplitudes so wrong answers cancel; only problems with the right structure speed up, and you get one measurement result per run (Section 26). |
| Quantum computers will make all classical computers obsolete | They're special-purpose accelerators for specific problems; your laptop isn't going anywhere. |
| Quantum mechanics says anything is possible | It makes extremely precise, testable predictions, and forbids a great deal. |
| Schrödinger's cat shows cats can be half dead | It was a deliberate reductio about the measurement problem; decoherence makes such superpositions practically unobservable. |
| "Quantum" healing, water, or energy products | Marketing. If a product claims quantum effects at body temperature in wet, warm tissue with no measurable mechanism, keep your wallet closed. |
| Quantum mechanics only matters for tiny things | It explains why solids are solid, why metals conduct and why the Sun shines. |

> **Try It Yourself (5 mins):** Find a "quantum" headline from this month. Apply the checklist from Section 27: what exactly was demonstrated, on what hardware, and is it published? Rewrite the headline accurately in under 15 words.

### 39. My Answer Is Wrong, Now What?

Every quantum calculation goes wrong sometimes. The skill is noticing fast and knowing where to look. Work through this list in order; the cheap checks come first.

```mermaid
flowchart TD
    A["Suspicious answer"] --> B{"Units and size sensible?"}
    B -->|no| B1["Check h vs hbar, eV vs J, nm vs m"]
    B -->|yes| C{"Probabilities sum to 1?"}
    C -->|no| C1["Check normalization, missing conjugate, dx"]
    C -->|yes| D{"Limiting cases right?"}
    D -->|no| D1["Check signs, factors of 2 and i"]
    D -->|yes| E{"Converged in grid and time step?"}
    E -->|no| E1["Refine dx and dt, enlarge the box"]
    E -->|yes| F["Compare with a known solution or a second method"]
```

**1. Dimensions and size.** Check every formula's units. Energy is $\hbar^2k^2/m$ or $hf$, never $\hbar k/m$. The classic slip is mixing $h$ and $\hbar$ (a factor of $2\pi$, about 6.3) or eV and joules (a factor of $1.6 \times 10^{-19}$). Then sanity-check the size: atomic energies are a few eV, atomic sizes are about 0.1 nm, nuclear energies are MeV. An electron in an atom with 1000 eV of kinetic energy, or a box state with $10^{-40}$ eV, means a slipped exponent.

**2. Probabilities.** They must be between 0 and 1 and sum to 1. A probability above 1 almost always means a missing normalization, a missing $dx$ in a discretized integral, or a missing complex conjugate (`np.dot` instead of `np.vdot`). A negative "probability" means you squared an amplitude instead of taking $|\psi|^2$.

**3. Limiting cases.** Turn the potential off: do you get free motion? Make the barrier very thick: does $T$ go to 0? Let $\hbar \to 0$ or the mass grow: does it look classical? Set an angle to 0 in a Bell calculation: perfect correlation? Each limit tests a different part of your formula.

**4. Signs, factors of 2, and $i$.** The time-dependent phase is $e^{-iEt/\hbar}$ (minus sign). Spin is $\frac{\hbar}{2}$ times the Pauli matrices. A rotation by $\theta$ on the Bloch sphere uses $\theta/2$ in the matrix. Eigenvectors from software may differ from yours by a sign or phase, which is fine (Section 10).

**5. Numerical convergence.** Halve `dx` and `dt` and rerun. If the answer moves in a digit you care about, it wasn't converged. A real example from writing this guide: the tunneling simulation first used a coarser grid on which the barrier was drawn about 7% too wide, and the transmitted fraction came out 0.500 instead of the correct 0.544. Nothing crashed; the answer just quietly disagreed with the formula of Section 15. Grid features must line up with grid points, or you're simulating a different potential.

**6. Boundaries.** FFT methods are periodic: a packet leaving the right edge reappears on the left. Make the box big enough that nothing reaches the edges, or check that it doesn't. Eigensolvers with walls at the grid ends will report box states if your well isn't comfortably inside the grid.

**7. Statistics.** Sampled results fluctuate by about $1/\sqrt{\text{shots}}$. While writing Section 34, one random seed gave a sampled CHSH value of 2.87, above the Tsirelson bound of 2.83, which is impossible for the exact value but perfectly possible for a noisy estimate. Compare sampled numbers with exact ones, and quote error bars.

**8. Conventions.** Qubit ordering (is qubit 0 the leftmost or rightmost bit?), basis order, and sign conventions for gates differ between textbooks and libraries. When a result looks mirrored or permuted, suspect a convention mismatch before suspecting physics.

**9. Ask a second method.** Solve analytically and numerically, or with two numerical methods (finite differences and FFT), or with SymPy and NumPy. Agreement between independent methods is the strongest evidence you'll get short of an experiment.

> **Try It Yourself (10 mins):** Each statement below contains a bug. Find it. (a) "An electron in a 1 nm box has $E_1 = \hbar^2/(8mL^2)$." (b) "The probability of finding the particle in $[0, 1]$ is `np.sum(np.abs(psi)**2)`." (c) "My wavepacket's total probability rose to 1.3 after 1000 steps with forward Euler, so I'll renormalize after each step." (d) "With 100 shots my Bell test gave $S = 2.6$, so the local hidden-variable bound is violated by a lot."

## Appendix A: The "Pro Enough" Quantum Cheat Sheet

Grouped by job. The section number tells you where the full story lives.

### Constants
| Constant | Value | Note |
| :--- | :--- | :--- |
| Planck constant $h$ | $6.62607015 \times 10^{-34}$ J·s | exact (SI 2019) |
| Reduced Planck $\hbar = h/2\pi$ | $1.054571817 \times 10^{-34}$ J·s | |
| Speed of light $c$ | 299,792,458 m/s | exact |
| Elementary charge $e$ | $1.602176634 \times 10^{-19}$ C | exact; 1 eV = $e$ joules |
| Boltzmann $k_B$ | $1.380649 \times 10^{-23}$ J/K | exact; $k_BT \approx 0.026$ eV at 300 K |
| Electron mass $m_e$ | about $9.109 \times 10^{-31}$ kg | 511 keV rest energy |
| Proton mass $m_p$ | about $1.673 \times 10^{-27}$ kg | about $1836\,m_e$ |
| $hc$ | about 1239.84 eV·nm | photon: $E \approx 1240/\lambda$ |
| Bohr radius $a_0$ | about 0.0529 nm | |
| Hydrogen ground state | $-13.6$ eV | |

### Light and Matter (Part 1)
| You want | Formula | Section |
| :--- | :--- | :--- |
| Photon energy, momentum | $E = hf = \hbar\omega$, $p = h/\lambda = \hbar k$ | 4 |
| Photoelectric effect | $K_{\max} = hf - W$ | 4 |
| Wien peak | $\lambda_{\max} T \approx 2.898 \times 10^{-3}$ m·K | 3 |
| Hydrogen levels | $E_n = -13.6\ \text{eV}/n^2$ | 5, 17 |
| de Broglie wavelength | $\lambda = h/p$; electron: $\approx 1.226/\sqrt{V}$ nm | 6 |
| Double-slit fringes | $d\sin\theta = m\lambda$; spacing $\lambda L/d$ | 7 |

### Core Rules (Parts 2 and 3)
| You want | Formula | Section |
| :--- | :--- | :--- |
| Born rule | $P = \int_a^b \lvert\psi\rvert^2 dx$; discrete: $\lvert c_n \rvert^2$ | 11 |
| Expectation value | $\langle A \rangle = \bra{\psi}\hat{A}\ket{\psi}$ | 11, 21 |
| Time-dependent equation | $i\hbar\,\partial_t\psi = \hat{H}\psi$ | 12 |
| Time-independent equation | $\hat{H}\phi = E\phi$ | 12 |
| Stationary state | $\phi(x)e^{-iEt/\hbar}$ | 12 |
| Momentum operator | $\hat{p} = -i\hbar\, d/dx$ | 18 |
| Canonical commutator | $[\hat{x}, \hat{p}] = i\hbar$ | 18 |
| Uncertainty | $\sigma_x\sigma_p \ge \hbar/2$ | 19 |

### Standard Problems (Part 3)
| System | Energies | Note |
| :--- | :--- | :--- |
| Infinite box, width $L$ | $E_n = n^2h^2/(8mL^2)$, $n \ge 1$ | $\phi_n = \sqrt{2/L}\sin(n\pi x/L)$ |
| Finite well | below $V_0$, finitely many | tails $e^{-\kappa x}$, $\kappa = \sqrt{2m(V_0 - E)}/\hbar$ |
| Barrier, thick | $T \approx 16\frac{E}{V_0}(1 - \frac{E}{V_0})e^{-2\kappa d}$ | exponential in $d$ |
| Harmonic oscillator | $E_n = (n + \frac{1}{2})\hbar\omega$ | equal steps |
| Hydrogen | $E_n = -13.6\ \text{eV}/n^2$, $2n^2$ states | $\ell < n$, $\lvert m_\ell \rvert \le \ell$ |

### Qubits and Gates (Part 4)
| Object | Definition | Section |
| :--- | :--- | :--- |
| Qubit | $\alpha\ket{0} + \beta\ket{1}$, $\lvert\alpha\rvert^2 + \lvert\beta\rvert^2 = 1$ | 21 |
| $\ket{\pm}$ | $(\ket{0} \pm \ket{1})/\sqrt2$ | 21 |
| Bloch form | $\cos\frac{\theta}{2}\ket{0} + e^{i\varphi}\sin\frac{\theta}{2}\ket{1}$ | 21 |
| Pauli matrices | $X, Y, Z$; eigenvalues $\pm1$; spin $= \frac{\hbar}{2}\sigma$ | 20 |
| Hadamard | $H = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ | 25 |
| Bell state | $\ket{\Phi^+} = (\ket{00} + \ket{11})/\sqrt2$: H then CNOT | 23, 25 |
| CHSH | local: $\lvert S \rvert \le 2$; quantum max $2\sqrt2$ | 24 |
| Grover | about $\frac{\pi}{4}\sqrt{N}$ iterations; $P = \sin^2((2k+1)\theta)$ | 26 |

### Python Snippets
| Job | Code | Section |
| :--- | :--- | :--- |
| Inner product | `np.vdot(u, v)` (conjugates `u`) | 9 |
| Hermitian eigenproblem | `np.linalg.eigh(A)` | 10 |
| Tridiagonal eigenproblem | `scipy.linalg.eigh_tridiagonal(d, e)` | 29 |
| Two-qubit state | `np.kron(a, b)` | 21 |
| Momentum grid | `2*np.pi*np.fft.fftfreq(N, d=dx)` | 31 |
| Born-rule sampling | `rng.choice(2**n, size=shots, p=np.abs(psi)**2)` | 33 |

### Greek Letters Used in This Guide
| Letter | Name | Usually means |
| :--- | :--- | :--- |
| $\psi, \phi$ | psi, phi | wavefunction, state |
| $\lambda$ | lambda | wavelength; eigenvalue |
| $\hbar$ | h-bar | $h/2\pi$ |
| $\omega$ | omega | angular frequency |
| $\kappa$ | kappa | decay constant in a barrier |
| $\sigma$ | sigma | standard deviation; Pauli matrix |
| $\theta, \varphi$ | theta, phi | angles (Bloch sphere, settings) |
| $\alpha, \beta, \gamma, \delta$ | alpha to delta | amplitudes |
| $\Delta$ | delta (capital) | a difference or spread |
| $\varepsilon_0$ | epsilon-nought | vacuum permittivity |

## Appendix B: The "Pro Enough" Glossary

### A
- **Amplitude (probability amplitude):** The complex number whose squared modulus gives a probability.
- **Anharmonic:** An oscillator whose levels aren't equally spaced; transmon qubits need this.
- **Atomic clock:** A clock locked to an atomic transition; cesium-133 defines the second.

### B
- **Band, band gap:** Ranges of allowed electron energies in a solid, and the forbidden range between them.
- **BB84:** The first QKD protocol (Bennett and Brassard, 1984).
- **Bell state:** One of four maximally entangled two-qubit states, e.g. $(\ket{00} + \ket{11})/\sqrt2$.
- **Bell's theorem / inequality:** No local hidden-variable theory reproduces quantum predictions; experiments confirm the violation.
- **Blackbody:** An ideal absorber whose thermal glow depends only on temperature.
- **Bloch sphere:** The sphere on which every single-qubit state is a point.
- **Bohr model:** Bohr's 1913 hydrogen model with quantized orbits; right energies, wrong picture.
- **Bohr radius ($a_0$):** About 0.0529 nm, the natural size of hydrogen.
- **Born rule:** Probability equals squared modulus of the amplitude.
- **Bound state:** A state confined by a potential, with discrete energy.
- **Bra, ket, bracket:** Dirac notation for row vectors, column vectors and inner products.

### C
- **CHSH (Clauser-Horne-Shimony-Holt):** The form of Bell's inequality, $\lvert S \rvert \le 2$.
- **CNOT (controlled-NOT):** Two-qubit gate that flips the target when the control is 1.
- **Code distance ($d$):** The smallest number of physical errors that can cause an undetected logical error; a distance-$d$ code detects up to $d - 1$ errors and corrects up to $\lfloor(d - 1)/2\rfloor$ (bigger is better).
- **Collapse:** The update of the state to the observed eigenvector after a measurement.
- **Commutator:** $[A, B] = AB - BA$; zero means compatible observables.
- **Complex conjugate:** $a - bi$ for $a + bi$; written $z^*$.
- **Computational basis:** $\ket{0}, \ket{1}$ (and their products).
- **Copenhagen interpretation:** The textbook view: the wavefunction predicts measurement results.

### D
- **Davisson-Germer experiment:** The 1927 electron-diffraction experiment that confirmed matter waves.
- **de Broglie wavelength:** $\lambda = h/p$, the wavelength of a matter wave.
- **Decoherence:** Loss of interference as a system entangles with its environment.
- **Desmos, GeoGebra, Wolfram Alpha:** Free web tools for graphing and checking math.
- **Deutsch-Jozsa algorithm:** Decides constant vs balanced with one oracle query.
- **Diffusion operator:** Grover's reflection about the average amplitude.
- **Dirac notation:** Bra-ket notation for quantum states.
- **Dispersion relation:** How frequency depends on wavenumber; $\omega = \hbar k^2/2m$ for matter waves.
- **Doping:** Adding impurities to a semiconductor to supply electrons (n-type) or holes (p-type).
- **Double well:** A potential with two minima; shows tunnel splitting.

### E
- **E91:** Ekert's 1991 entanglement-based QKD protocol.
- **Effective mass:** The mass an electron appears to have inside a crystal.
- **Eigenvalue, eigenvector:** $A\mathbf{v} = \lambda\mathbf{v}$; possible results and definite-result states.
- **Electronvolt (eV):** Energy gained by one electron charge crossing 1 V; $1.602 \times 10^{-19}$ J.
- **Entanglement:** A multi-particle state that isn't a product of single-particle states.
- **Evanescent wave:** The exponentially decaying wavefunction inside a classically forbidden region.
- **Expectation value:** The average of many measurement results on identical states.

### F
- **FFT (Fast Fourier Transform):** Fast algorithm to move between position and momentum pictures.
- **Fine structure, hyperfine structure:** Small splittings of spectral lines from relativity and spin, and from nuclear magnetism.
- **Finite differences:** Approximating derivatives with neighboring grid values.
- **Flash memory:** Storage that writes and erases bits by tunneling charge through an oxide.
- **Fourier transform:** Rewrites a function as a sum of waves; links position and momentum pictures.
- **Fowler-Nordheim tunneling:** Field-assisted tunneling through a triangular barrier.

### G
- **Gate (quantum):** A unitary operation on one or more qubits.
- **GHZ state:** $(\ket{000} + \ket{111})/\sqrt2$, a three-qubit entangled state.
- **Global vs relative phase:** An overall phase is unobservable; phase differences between parts are observable.
- **GPS (Global Positioning System):** Satellite navigation that relies on atomic clocks.
- **Group velocity:** The speed of a wavepacket, $d\omega/dk$.
- **Grover's algorithm:** Quantum search in about $\sqrt{N}$ steps.

### H
- **Hadamard gate (H):** Maps $\ket{0}$ to $\ket{+}$ and $\ket{1}$ to $\ket{-}$.
- **Hamiltonian ($\hat{H}$):** The energy operator.
- **Harmonic oscillator:** A particle in a parabolic potential; equally spaced levels.
- **Hermite polynomials:** The polynomials in harmonic-oscillator wavefunctions.
- **Hermitian:** Equal to its conjugate transpose; observables are Hermitian.
- **Hidden variables (local):** Hypothetical predetermined outcomes; ruled out by Bell tests.
- **Hole:** A missing electron in a band, acting like a positive charge.

### I–L
- **Indirect band gap:** A gap where light emission needs help from a lattice vibration; why silicon makes poor LEDs.
- **Inner product:** $\langle u, v \rangle = \sum u_i^* v_i$ or $\int f^* g\,dx$.
- **Interference:** Adding amplitudes so they reinforce or cancel.
- **Interpretation:** A view of what the quantum formalism describes (Copenhagen, many-worlds, pilot wave, collapse, QBism, relational).
- **Ionization:** Removing an electron completely from an atom.
- **Josephson junction:** A thin insulator between superconductors that pairs of electrons tunnel through; the heart of superconducting qubits.
- **Jupyter (JupyterLab):** A browser notebook for running Python interactively.
- **Larmor frequency:** Precession frequency of a spin in a magnetic field; 42.58 MHz/T for protons.
- **Laser class:** IEC 60825-1 hazard rating from Class 1 to 4.
- **Laser (Light Amplification by Stimulated Emission of Radiation):** Coherent light from stimulated emission in an inverted medium.
- **LED (Light-Emitting Diode):** Emits photons near the band-gap energy when electrons and holes recombine.
- **Logical vs physical qubit:** An error-corrected qubit encoded in many physical qubits.
- **Loophole:** An experimental gap that could let a local model mimic a Bell violation.

### M–N
- **Many-worlds:** Interpretation in which all outcomes occur in branching worlds.
- **Maser:** The microwave ancestor of the laser (first built with ammonia in 1954).
- **Measurement problem:** Why and when a single outcome occurs.
- **MRI (Magnetic Resonance Imaging):** Imaging using proton spin precession in a magnetic field.
- **No-cloning theorem:** Unknown quantum states can't be copied.
- **Node:** A point where a wavefunction is zero.
- **Normalization:** Scaling a state so total probability is 1.
- **No-signaling theorem:** Entanglement can't transmit information.
- **NumPy, SciPy, SymPy, matplotlib:** Python libraries for arrays, scientific algorithms, symbolic math and plotting.

### O–P
- **Observable:** A measurable quantity, represented by a Hermitian operator.
- **Operator:** A rule that turns one wavefunction into another.
- **Optical clock:** An atomic clock using optical-frequency transitions.
- **Oracle:** A black-box function queried by a quantum algorithm; often a phase flip.
- **Orbital:** A hydrogen-like wavefunction, labeled 1s, 2p, and so on.
- **Pauli exclusion principle:** No two electrons share all quantum numbers.
- **Pauli matrices:** $X, Y, Z$, the spin-1/2 operators (over $\hbar/2$).
- **Penetration depth:** $1/\kappa$, how far a wavefunction leaks into a barrier.
- **Phonon:** A quantum of vibration in a crystal.
- **Photoelectric effect:** Light ejecting electrons from a surface, one photon each.
- **Photon:** A quantum of light, energy $hf$.
- **Pilot-wave theory (Bohmian mechanics):** Particles with definite positions guided by the wavefunction.
- **Planck's law:** The blackbody spectrum derived by assuming energy comes in lumps $hf$.
- **Population inversion:** More atoms excited than not; needed for lasing.
- **Post-quantum cryptography:** Classical algorithms believed secure against quantum computers.
- **Precession:** The circling of a spin's direction around a magnetic field.

### Q
- **QBism (Quantum Bayesianism):** Interpretation treating the wavefunction as an agent's beliefs.
- **QKD (Quantum Key Distribution):** Sharing secret keys secured by quantum measurement disturbance.
- **Quantization:** Restriction of a quantity to discrete values.
- **Quantum dot:** A nanocrystal acting as a box for electrons; size sets its color.
- **Quantum error correction:** Protecting logical qubits by measuring error syndromes.
- **Quantum numbers ($n, \ell, m_\ell, m_s$):** Labels of an atomic state.
- **Qubit:** A two-level quantum system; the quantum bit.
- **Quirk, Qiskit, Cirq, QuTiP:** A browser circuit simulator; IBM's and Google's Python frameworks; a Python toolbox for open quantum systems.

### R–S
- **Radial probability:** $r^2\lvert R\rvert^2$, the chance of finding the electron at distance $r$.
- **Rayleigh-Jeans law:** The classical blackbody prediction that fails at short wavelengths.
- **Resonant tunneling:** Enhanced transmission through two barriers at special energies.
- **Robertson relation:** $\sigma_A\sigma_B \ge \frac{1}{2}\lvert\langle[A, B]\rangle\rvert$.
- **Schrödinger equation:** The equation of motion for the wavefunction.
- **Selection rule:** Which transitions are allowed, e.g. $\Delta\ell = \pm1$.
- **Semiconductor:** A material with a modest band gap.
- **Shor's algorithm:** Quantum factoring, exponentially faster than known classical methods.
- **Spectral line:** A sharp wavelength emitted or absorbed by an atom in a transition.
- **Spin:** Intrinsic angular momentum; $\pm\hbar/2$ along any axis for spin-1/2.
- **Split-operator method:** Unitary time stepping alternating potential and kinetic phases.
- **Standard deviation ($\sigma$):** The typical spread of results around their average.
- **Stationary state:** An energy eigenstate; its probability density doesn't change.
- **Stefan-Boltzmann law:** Blackbody power per area is $\sigma T^4$.
- **Stern-Gerlach experiment:** Beam splitting that revealed spin quantization.
- **Stimulated emission:** A photon triggering an identical photon from an excited atom.
- **STM (Scanning Tunneling Microscope):** Images atoms using tunneling current.
- **Stopping voltage:** The reverse voltage that just stops the fastest photoelectrons.
- **Superposition:** A sum of states, which is again a state.
- **Surface code:** The leading quantum error-correcting code on a 2D grid.
- **Syndrome:** Parity-check results that locate errors without revealing data.

### T–Z
- **$T_1$, $T_2$:** Qubit relaxation and dephasing times.
- **Tensor (Kronecker) product:** How states of separate systems combine.
- **Threshold frequency:** The lowest light frequency that ejects photoelectrons from a metal.
- **Threshold theorem:** Below a physical error rate, larger codes give exponentially better logical qubits.
- **TISE (Time-Independent Schrödinger Equation):** $\hat{H}\phi = E\phi$.
- **Transistor:** A semiconductor switch; the basis of all digital chips.
- **Transmon:** A superconducting qubit made from an anharmonic circuit.
- **Tsirelson bound:** $2\sqrt2$, the largest quantum CHSH value.
- **Tunnel diode:** A diode whose current flows by tunneling through a very thin junction.
- **Tunneling:** Passing through a barrier higher than the particle's energy.
- **Ultraviolet catastrophe:** The classical prediction of infinite short-wavelength blackbody radiation.
- **Uncertainty principle:** $\sigma_x\sigma_p \ge \hbar/2$; a property of states.
- **Unitary:** $U^\dagger U = I$; preserves probability. Gates and time evolution are unitary.
- **uv:** A fast Python package and environment manager.
- **Wavefunction ($\psi$):** The complex function describing a quantum state.
- **Wavepacket:** A localized superposition of waves.
- **Wien's law:** $\lambda_{\max}T \approx 2.898 \times 10^{-3}$ m·K.
- **Work function ($W$):** Energy needed to remove an electron from a surface.
- **Zero-point energy:** The nonzero minimum energy of a confined system.

## Appendix C: Where to Learn More

### Books
- **David J. Griffiths and Darrell F. Schroeter, *Introduction to Quantum Mechanics* (3rd ed., Cambridge).** The standard undergraduate text, clear and friendly; the natural next step after this guide.
- **John S. Townsend, *A Modern Approach to Quantum Mechanics* (University Science Books).** Starts from spin and Stern-Gerlach, like Part 4 here.
- **Leonard Susskind and Art Friedman, *Quantum Mechanics: The Theoretical Minimum* (Basic Books).** Light on prerequisites, heavy on the linear-algebra viewpoint.
- **R. Shankar, *Principles of Quantum Mechanics* (Springer).** Thorough, with a good math introduction; for when you want the full story.
- **Richard Feynman, *The Feynman Lectures on Physics*, Volume III.** Free to read online at feynmanlectures.caltech.edu; brilliant physical intuition.
- **Michael Nielsen and Isaac Chuang, *Quantum Computation and Quantum Information* (Cambridge).** The quantum computing reference.
- **N. David Mermin, *Quantum Computer Science: An Introduction* (Cambridge).** A short, crisp intro to quantum computing for people who know a little linear algebra.
- **J. S. Bell, *Speakable and Unspeakable in Quantum Mechanics* (Cambridge).** Bell's own papers, surprisingly readable.
- **Sean Carroll, *Something Deeply Hidden* (Dutton).** A popular-level case for many-worlds; read it alongside a critic for balance.

### Courses, Videos and Sites
- **MIT OpenCourseWare 8.04 Quantum Physics I.** Full lectures, notes and problem sets, free.
- **3Blue1Brown (YouTube).** Visual explanations of linear algebra, Fourier transforms and Grover's algorithm.
- **PhET Interactive Simulations (University of Colorado Boulder).** Free browser sims of the photoelectric effect, tunneling, and Stern-Gerlach.
- **IBM Quantum Learning and the Qiskit documentation.** Tutorials, and free access to run small circuits on real quantum hardware.
- **Quirk (algassert.com/quirk).** Drag-and-drop circuit simulator, perfect for Part 4 exercises.
- **QuTiP (qutip.org).** Python toolbox for simulating open quantum systems with noise.
- **Scott Aaronson's blog, *Shtetl-Optimized*.** A computer scientist's reality checks on quantum computing claims.
- **Physics Stack Exchange and Quantum Computing Stack Exchange.** Good places to ask precise questions.
- **NIST's Physical Measurement Laboratory (physics.nist.gov/constants).** The official CODATA constants.

### In This Series
*The "Pro Enough" Guide to Calculus* and *The "Pro Enough" Guide to Physics* for prerequisites, *The "Pro Enough" Guide to Differential Equations* for more on solving equations like Schrödinger's, *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices* for hands-on optics, and *The "Pro Enough" Cybersecurity Primer* for post-quantum cryptography.

## Appendix D: Answers to the Try It Yourself Problems

1. $E = hc/\lambda = 3.73 \times 10^{-19}$ J = 2.33 eV; 1 mW gives about $2.7 \times 10^{15}$ photons per second.
2. The script prints 3.061, 2.331 and 1.907 eV, matching $1240/\lambda$.
3. $\lambda_{\max} \approx 1035$ nm; most of the output is infrared, which is why incandescent bulbs are inefficient.
4. (a) $W = 1240/270 \approx 4.59$ eV. (b) $6.20 - 4.59 \approx 1.61$ V.
5. (a) 486 nm. (b) With the 13.6 eV model: 656, 486, 434, 410, 397, 389 and 384 nm, so seven lines from upper levels up to 10 (only the first four are easy to see). (c) About 91.2 nm.
6. (a) About 0.18 nm, right at atomic spacings, which is why thermal neutrons are used for diffraction. (b) About 60 kV; the kinetic energy is about 12% of 511 keV, so relativistic corrections matter at the few-percent level.
7. (a) $\Delta y = \lambda L/d = 7.8$ mm. (b) The interference term $2\cos(kd\sin\theta)$ averages to zero over many fringes.
8. (a) $-1 = e^{i\pi}$, $-i = e^{-i\pi/2}$. (b) $\cos^2 + \sin^2 = 1$. (c) $2 + 2\cos\phi$: 0 at $\phi = \pi$, 4 at $\phi = 0$.
9. (a) $(3, 4i)/5$. (b) Components $(3 + 4)/(5\sqrt2) = 7/(5\sqrt2)$ and $(3 - 4)/(5\sqrt2) = -1/(5\sqrt2)$; squared moduli are 0.98 and 0.02, summing to 1.
10. (a) $\pm1$ with eigenvectors $(1, \pm i)/\sqrt2$; yes, Hermitian. (b) $H^\dagger H = I$.
11. (a) $\lvert c \rvert = 1/\sqrt2$. (b) $\frac{1}{4}(1) + \frac{1}{4}(2) + \frac{1}{2}(3) = 2.25$ eV. (c) $1 - 2 \times 53/512 = 203/256 \approx 0.793$.
12. (a) Both sides are linear in $\psi$. (b) The cross term gives $\phi_1\phi_2\cos((E_2 - E_1)t/\hbar)$; period $2\pi\hbar/(E_2 - E_1) = h/(E_2 - E_1)$.
13. (a) $\lvert\phi_n\rvert^2$ is symmetric about $L/2$. (b) About 0.0065; there's a node at the center. (c) About 2 MeV.
14. (a) Smaller by $\sqrt2$. (b) $\ln(100)/(2\kappa) \approx 2.3/\kappa \approx 0.82$ nm.
15. (a) About 1.17 nm. (b) $T \approx 2.7 \times 10^{-3}$, about 30 times more. (c) $2\kappa d \approx 440$, so $T \sim 10^{-190}$: heavy particles barely tunnel, because $\kappa \propto \sqrt{m}$.
16. (a) 0.266 eV, 4.67 μm. (b) About 0.133 eV. (c) $0.266/0.026 \approx 10$, so almost all are in the ground state.
17. (a) $\ell = 0$ (1 state), $\ell = 1$ (3), $\ell = 2$ (5): 9. (b) 3.4 eV; wavelengths shorter than about 365 nm. (c) $13e^{-4} \approx 0.238$.
18. (a) Apply to $f$: $x^2(-i\hbar f') + i\hbar(2xf + x^2f') = 2i\hbar x f$. (b) $XZ - ZX = -2iY$. (c) $\langle p \rangle = -i\hbar\int ff'\,dx = -\frac{i\hbar}{2}[f^2]_{-\infty}^{\infty} = 0$.
19. (a) About 0.21 MeV. (b) About $4 \times 10^{-8}$ eV, or about 10 MHz. (c) The product comes out near 0.568.
20. (a) $(1, \pm i)/\sqrt2$. (b) 50/50 for both. (c) $\langle Z \rangle = \cos^2\frac{\theta}{2} - \sin^2\frac{\theta}{2} = \cos\theta$; $\langle X \rangle = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2} = \sin\theta$.
21. (a) $\ket{-}$ on the equator along $-x$; $\ket{1}$ at the south pole. (b) $\ket{0} = (\ket{+} + \ket{-})/\sqrt2$. (c) $(0, 0, 1, 1)/\sqrt2$.
22. (a) 50/50: the state is now $\ket{1}$. (b) Make many copies and measure them in different bases to reconstruct it. (c) No interpretation besides objective collapse predicts a different result for any experiment done so far.
23. (a) Expand $\ket{\pm}$ and the cross terms cancel. (b) Not entangled: it's $\ket{+}\ket{+}$. (c) 0 if Alice got 1; Bob's overall $P(0) = \frac{1}{2}$ either way.
24. (a) $S = 1 + \sqrt3 \approx 2.73$, still a violation. (b) $\frac{1}{2} + \frac{1}{2} + \frac{1}{2} - (-\frac{1}{2}) = 2$. (c) Each side's results alone are random and independent of the other side's choice.
25. (a) Multiply out. (b) $\ket{10} \to (\ket{00} - \ket{11})/\sqrt2$; $\ket{01} \to (\ket{01} + \ket{10})/\sqrt2$.
26. (a) About 25 iterations versus about 512 classical queries. (b) $\frac{1}{4}(1 - 1 - 1 + 1) = 0$. (c) The rotation passes the target and moves away.
27. (a) None: agree/agree; qubit 1: disagree/agree; qubit 2: disagree/disagree; qubit 3: agree/disagree. (b) $3p^2 \approx 3 \times 10^{-4}$, much better than 0.01. (c) A Z error changes the relative sign between $\ket{000}$ and $\ket{111}$ without changing any parity the code checks.
28. $(\pi^2/2) \times 76.2$ meV $\approx 0.376$ eV, matching Section 13.
29. (a) The error falls roughly 100-fold for 10-fold more points, consistent with $dx^2$. (c) Yes, to about 3 digits.
30. (a) The splitting shrinks rapidly (roughly exponentially in $\sqrt{V_0}$). (b) The states localize, each in one well: a small tilt beats the tiny tunnel coupling.
31. (a) $\langle x \rangle$ moves at 1.2; the width grows as stated. (b) Halving `dt` from 0.05 to 0.025 shifts the transmitted fraction from 0.5436 to 0.5445 (a small time-step error from the sharp barrier edges); halving again to 0.0125 holds steady at 0.5445 to 4 digits. (c) The packet doesn't move; kinetic energy is what makes it travel.
32. (a) Low energies drop most (thicker barriers punish small $E$). (b) Yes, sharp transmission peaks appear at resonances.
33. (b) Counts split between 000 and 111 only. (c) $16 \times 2^{30}$ bytes = 16 GiB.
34. (a) $S = 1 + 0 + 0 - 1 = 0$; these settings aren't the ones that reveal the quantum advantage. (b) 6 iterations give about 0.997; $\frac{\pi}{4}\sqrt{64} \approx 6.3$. (c) It drops noticeably; noise steadily erases the amplification.
35. (a) About 2.36 eV. (b) At least about 2.4 V, since each electron must supply roughly the photon energy. (c) 1.96 eV.
36. (a) About 2.1 kHz. (b) $hf$ at 127.7 MHz $\approx 5.3 \times 10^{-7}$ eV, far below $k_BT$, so the spin populations differ by only a few parts per million.
37. Expect 0% without Eve and close to 25% with intercept-resend.
38. Answers vary; the point is the method.
39. (a) It should be $h^2/(8mL^2)$ or $\hbar^2\pi^2/(2mL^2)$. (b) Missing the factor `dx` (and a mask for $[0, 1]$). (c) Forward Euler isn't unitary; renormalizing hides the error instead of fixing it. Use split-operator or Crank-Nicolson. (d) With 100 shots per setting the statistical error is roughly 0.2, so treat 2.6 as suggestive at best and take more data.
