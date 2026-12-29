# Learning the capacity argument

[Project overview](../README.md) · [Scientific account](../science/README.md)

An oscillator can carry quantum information in superpositions of photon-number states. Phase noise changes their relative phases without changing the number probabilities. The question is how much quantum information can still be transmitted when only the mean photon number is limited. The answer depends on how much phase uncertainty is visible at the resolution supplied by that budget.

The route uses **Mark M. Wilde, *Quantum Information Theory*, second edition (2017)** as its single educational anchor. Its states, channels, entropy and coding framework leads to the project's energy-constrained optimization. The [source bridge](anchor.md) supplies the additional oscillator and proof steps, with research-level ingredients attributed to their primary papers.

## Two ways to start

[Two phases, two encodings](two-phase-example.md) follows an oscillator that receives either no rotation or a half-turn. An encoding in neighboring number states loses its coherence; an encoding using two even number states preserves it. The same example gives an exact four-level coherent-information calculation and makes the photon cost explicit. It provides a concrete entry to milestones M01–M09 and the cutoff comparison in M15–M18.

[One use, two uses and the long-block rate](../science/07-two-uses.md) changes the noise. The oscillator either keeps its phase or receives a uniformly random phase. At eight levels a two-use code can send two qubits at entanglement fidelity just above $`3/4`$. The long-block capacity at vanishing error is only $`0.78308`$ qubits per use. The [bridge from fidelity to rate](anchor.md#from-fidelity-to-rate) explains the difference. M08, M11 and M18 supply the coding and cyclic-channel ingredients.

The [nearby-phase crossover](../science/06-two-phase-crossover.md) asks what changes when the phase shift itself shrinks with the photon budget. After M21, compare binning a continuous photon-scale input with spreading each discrete weight over one bin. This gives two sides of the capacity estimate using the same mean constraint.

## What energy does a fixed accuracy cost?

Consider two density laws. One rises and falls smoothly around the circle. The other jumps between a high and low value on opposite semicircles. Both have finite capacity at unlimited energy. To halve an already small shortfall, how does the photon budget scale in each example?

Start with the [three-level calculation](anchor.md#from-an-entropy-difference-to-a-shift). Use M26 to follow the [shortfall theorem](../science/08-capacity-shortfall.md) and M28 to check the [numerical examples](../verification/README.md#capacity-shortfall). Compare the two laws at increasing energy. The powers of energy in the theorem describe the order of the required budget. They leave the exact prefactors open.

## Follow the project map

The [30-milestone map](milestones.md) has two phases. **M01–M14** connect the carrier, phase law, subsystem states, entropy, coding and energy into the complete capacity optimization. **M15–M30** connect the rounding mechanism, cyclic comparison and photon-shell converse to the theorem, physical examples, numerical evidence and final interpretation. The short-block example uses the cyclic comparison within this same map. The allocation follows the scientific argument and is common to every reader.

| Reading goal | Route |
|---|---|
| Understand the physical question and the relevant entropy difference | [Worked example](two-phase-example.md), then M01–M09 |
| See exactly how Wilde's framework reaches the oscillator problem | [Anchor and source bridge](anchor.md), then M10–M14 |
| Follow the two decisive proof mechanisms | M15–M21, with [phase quantization](../science/02-phase-quantization.md) and the [mean-energy converse](../science/03-capacity.md) |
| Compare two-use fidelity with long-block capacity at the same cutoff | M04, M08, M11 and M18, then M29–M30 with the [eight-level example](../science/07-two-uses.md#eight-levels-per-oscillator) |
| Compare smooth and discontinuous phase densities | M08, M14, M26 and M28–M30, with the [entropy comparison](../science/09-entropy-gap.md) |
| Interpret finite baths, continuous noise and numerical curves | M22–M30, with [bath and smoothing](../science/04-bath-and-smoothing.md) and [verification](../verification/README.md) |

Each milestone states a central question, an understanding target, earlier dependencies, its role in the argument and source pointers. M14 assembles the background into the optimization problem; M30 assembles the full scientific conclusion. The map gives a connected understanding of the work while leaving specialist calculations in their authoritative science pages.

## Keep the central distinctions in view

A mean-energy budget permits photon-number tails; a hard cutoff removes them. A coherent-information value for one input supplies an achievable rate; an optimized converse bounds every admissible input. The finite phase histogram is a classical probability distribution; the complementary state is a quantum mixture whose component states may overlap. These distinctions explain why both the uniform phase comparison and the full-tail argument are needed.

The [source bridge](anchor.md#the-missing-bridges) marks which steps come from the textbook, which use imported research theorems and which are proved in this project. Specialists can proceed directly to the [canonical model and proofs](../science/README.md).
