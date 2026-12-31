# Bosonic Phase-Noise Capacity

**How does a photon budget determine the quantum communication capacity of an oscillator with arbitrary phase noise?** This project gives a universal bounded-error answer in terms of the noise's angular histogram entropy.

The channel applies an independent random phase rotation on each use. Its phase distribution $`\mu`$ may be discrete, continuous, singular, or mixed. Let $`Q_\mu(E)`$ be its unassisted quantum capacity under a mean photon-number budget $`E`$, and let $`H_m(\mu)`$ be the Shannon entropy of the phase after dividing the circle into $`m`$ equal bins. For $`E\ge1`$,

```math
\boxed{
Q_\mu(E)=\log_2 E-H_{\lceil E\rceil}(\mu)+O(1).
}
```

The error is bounded independently of energy and the noise law. More explicitly, with $`m=\lceil E\rceil`$ and $`D_m=\log_2m-H_m`$,

```math
D_m-C
\le I_c(u_m,\mathcal N_\mu)
\le Q_\mu(E)
\le D_m+C+3,
\qquad C=3.0037918581\ldots.
```

Here $`u_m`$ is the input uniform on the first $`m`$ photon-number levels. It gives an achievable rate within a universal additive constant of the optimum. The constants are conservative; this is a scaling and approximation theorem, not an exact capacity formula or a practical coding construction.

## [One more branch in a Kerr revival](science/ternary-revivals.md)

For a hidden phase with independent fair ternary digits 0 and 2, raising the branch count from 3ʳ to 3ʳ + 1 gains r/2 + O(1) distillable ebits per shot at mean photon number q⁴. The [joint analysis](science/ternary-revivals.md) connects this model with [Kerr-Revival-Entanglement](https://github.com/GoGoKo699/Kerr-Revival-Entanglement).

## How much energy does a small shortfall require?

Write $`du=d\theta/(2\pi)`$ for uniform probability. If the phase density $`f=d\mu/du`$ is bounded above and away from zero, the capacity approaches $`Q_\infty=\int f\log_2 f\,du`$. Its distance from this ceiling can be much smaller than the histogram error.

| Phase law | Capacity shortfall $`Q_\infty-Q_\mu(E)`$ | Mean photons needed for shortfall at most $`\epsilon`$ |
| --- | --- | --- |
| Smooth, nonconstant | $`\Theta(E^{-2})`$ | $`\Theta(\epsilon^{-1/2})`$ |
| Finitely many Lipschitz arcs with at least one jump | $`\Theta(E^{-1})`$ | $`\Theta(\epsilon^{-1})`$ |

One input distribution achieves both orders. With $`L=\lfloor2E\rfloor+1`$, assign photon number $`n=0,\ldots,L-1`$ probability

```math
p_n=\frac{2}{L+1}\sin^2\!\left(\frac{(n+1)\pi}{L+1}\right).
```

When the probabilities taper at the two ends, their square roots change little under a small shift. The [entropy comparison](science/09-entropy-gap.md) shows how much each shift costs in qubits, weighted by the corresponding Fourier power of the noise. The [shortfall theorem](science/08-capacity-shortfall.md) bounds the cost from below for **every** allowed input, including those with rare high photon numbers. It also quantifies what flat and thermal inputs miss. The taper attains the optimal order across this whole density class. The exact optimizing distribution may depend on the law.

## What the result explains

The entropy of the phase noise at resolution $`1/E`$ determines how much of the oscillator's logarithmic communication potential is lost. If the noise has information dimension $`d_I`$, then

```math
\lim_{E\to\infty}\frac{Q_\mu(E)}{\log_2 E}=1-d_I.
```

The finite-resolution theorem also applies when this dimension does not exist. A geometric spin bath illustrates why the distinction between finite and infinite noise models matters. For $`K`$ fair spins with couplings proportional to $`r^{-k}`$, where $`r\gt2`$, set $`\delta=1/\log_2r`$. With independent Gaussian phase broadening of width $`0\lt s\le1/10`$ in cycles, write $`F=\min\{E,1/s\}`$. Then

```math
Q_{\mu_K*G_s}(E)
=\log_2 F-\min\{K,\delta\log_2 F\}+O_r(1).
```

The error is uniform in energy, bath size and broadening width over that range. A finite bath eventually becomes fully resolved; continuous background broadening eventually sets a capacity ceiling. The [physical analysis](science/04-bath-and-smoothing.md) gives the precise ranges, proof and interpretation.

## What if there are only two uses?

Give each oscillator $`N`$ number levels and independently apply the identity or complete number dephasing with equal probabilities. The receiver learns neither outcome. At entanglement fidelity $`3/4`$, one use holds at most a qubit. The sister project [Bosonic Phase Memory](https://github.com/GoGoKo699/Bosonic-Phase-Memory) proves that two uses together hold a register of dimension $`d_N=\sqrt{2N}+O(1)`$.

The [one, two and many-use comparison](science/07-two-uses.md) evaluates the exact hard-cutoff capacity $`Q_N`$ of this same channel. The two-use payload obeys

```math
\log_2 d_N=Q_N+\frac32+O(N^{-1/2}).
```

The left side counts both uses. Dividing by two gives a per-use figure asymptotic to half the ordinary capacity. This comparison keeps the cutoff fixed across the three tasks. The mean-energy theorem above allows arbitrarily high number levels.

## Two phases near the energy resolution

If two equally likely phase shifts differ by $`c/E`$ radians, the [exact crossover](science/06-two-phase-crossover.md) gives $`Q(E)=\log_2 E+G(c)/\log 2+o(1)`$, with a uniform error on bounded $`c`$ intervals. The capacity offset comes from optimizing the distribution of scaled photon number. A thermal distribution is strictly suboptimal at every fixed $`c\gt0`$. At $`c=1`$ the optimized offset is about $`0.89509`$ qubits per use, compared with $`0.84182`$ for thermal input.

## Read the science

Start with the [scientific route](science/README.md), or go directly to the relevant part.

| Question | Scientific account |
|---|---|
| What exactly is the channel and mean-energy constraint? | [Model and coding problem](science/01-model.md) |
| Why does phase rounding have only a constant entropy cost? | [Phase-quantization proof](science/02-phase-quantization.md) |
| Why can no photon-number distribution beat the law by an unbounded amount? | [Capacity theorem and full-tail converse](science/03-capacity.md) |
| What changes for finite baths and added smooth noise? | [Bath and smoothing crossovers](science/04-bath-and-smoothing.md) |
| What does the result establish, and what lies outside its scope? | [Physical and information-theoretic interpretation](science/05-interpretation.md) |
| What is the sharp rate when two phases approach on the inverse-energy scale? | [Two-phase crossover](science/06-two-phase-crossover.md) |
| How does a hard cutoff change the one-, two- and many-use comparison? | [Fair dephasing](science/07-two-uses.md) |
| How quickly can a density reach its capacity ceiling? | [Capacity shortfall](science/08-capacity-shortfall.md) and [entropy comparison](science/09-entropy-gap.md) |
| Which ingredients and nearby conclusions were already known? | [Related work](references/related-work.md) and [bibliography](references/sources.bib) |

The two decisive steps for the histogram theorem are an input-uniform entropy comparison with a finite cyclic phase channel and a decomposition into photon-number shells that controls all mean-energy tails. The proof does not impose a hard cutoff on the allowed code.

## Learn the argument

The [learning route](learning/README.md) uses **Mark M. Wilde, *Quantum Information Theory*, second edition (2017)** as its single educational anchor. Start with [two phases and two encodings](learning/two-phase-example.md), then use the [source bridge](learning/anchor.md) and [30-milestone map](learning/milestones.md) to connect quantum Shannon theory to the capacity proof and its physical consequences. The map has 14 background milestones and 16 narrative milestones, each with a conceptual target, dependencies and source pointers.

## Reproduce the finite checks

From the repository root, install the documented [dependencies](verification/requirements.txt) and run:

```bash
python3 verification/run_all.py
```

The [verification guide](verification/README.md) specifies the checks, expected outputs and numerical error accounting. The [shortfall checks](verification/README.md#capacity-shortfall) compare two evaluations of the entropy loss and test the sine and flat distributions at equal mean energy. The stored bath examples evaluate coherent information of flat number inputs. They support phase, energy and entropy conventions and illustrate the crossovers; the general capacity converse is proved analytically.

![Achievable rates for flat number inputs under finite and infinite geometric spin baths, without broadening and with Gaussian phase broadening.](verification/flat-input-rates.svg)

Each point uses a uniform input on $`d`$ photon-number levels, with mean energy $`(d-1)/2`$. The curves show achievable rates, not numerical evaluations of the optimized capacity. The [plot generator](verification/make_plot.py) reads the committed numerical data.

## Attribution and scope

The energy-constrained coding theorem, cyclic dephasing capacity, product-Hamiltonian entangling-rate bound, spectral-dimension entropy mechanism and geometric spin-bath construction are established ingredients. The [source comparison](references/related-work.md) identifies them and explains the additional optimized finite-energy conclusion. The comparison includes the October 2026 finite-energy bosonic-dephasing characterization, which leaves an optimization over photon distributions.

The result concerns independent uses of a known pure-dephasing channel, without access to the realized phase or two-way classical assistance. The mean photon budget is unconditional and averaged across uses. Fresh or independently reset baths are needed for the independent-use spin model. Photon loss, one shared static bath, unknown noise parameters and efficient encoder implementation remain separate questions. The two-use result assumes the particular fair dephasing law and a hard cutoff. No strong-converse statement is made.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
