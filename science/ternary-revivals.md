# One more branch in a Kerr revival

For a hidden phase with independent fair ternary digits 0 and 2, raising the branch count from 3ʳ to 3ʳ + 1 gains r/2 + O(1) distillable ebits per shot at mean photon number q⁴.

## Phase resolution for a fixed optical source

A mean-energy constraint on a channel permits an optimization over photon-number distributions. Here a Kerr source fixes the distribution to Poisson of mean q⁴, and the operational quantity is distillable entanglement after a balanced split with vacuum. The phase X is in turns, is hidden and changes independently from shot to shot. The parties share a phase convention and there is no loss.

The relevant number of phase bins is q², the width of the photon-number distribution. Within one bin, displacing a coherent pulse by the bin midpoint leaves bounded mean energy. Conversely a heterodyne measurement locates the bin with bounded entropy of the error. These two estimates compare optical entropy with histogram entropy to within a constant even for singular measures.

Let Hₘ denote entropy in m equal circular bins. Randomly rotating both output arms together by a uniform multiple of 1/q produces a separable comparison. It randomizes the first base-q digit and leaves the second intact. The entropy gain is therefore log₂ q + H_q(qX) − H_{q²}(X), up to bounded error. One-way hashing recovers this expression to the same accuracy because the photon count in the discarded arm is almost uniform modulo q when computing the other arm’s entropy.

## Add two ternary blocks

Put n = 3ʳ. The first 2r independent fair digits 0 or 2 give 2r bits in n² bins. The rotation nX simply shifts away the first block, so its n-bin entropy is r.

For (n + 1)X the two blocks add. Divide each digit by two first. The sums of independent 0/1 digits have probabilities 1/4, 1/2 and 1/4 with no ternary carries, hence 3/2 bits per digit. Restoring the factor two permutes residues modulo odd n. The remaining tail shifts the bin by only boundedly many places. Changing the bin counts from n and n² to n + 1 and (n + 1)² also costs only bounded entropy. This explains how a growing arithmetic difference survives finite optical resolution.

## Proof and checks

The [full derivation in Kerr-Revival-Entanglement](https://github.com/GoGoKo699/Kerr-Revival-Entanglement/blob/675cb832a80c79d9adcb39e6d4154866c67241fb/science/ternary-revivals.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity/tree/90b1a1c8a4c5cef5940f7d7841cefaa3114196c3/science) supplies the starting model here.

Run `python3 verification/check_ternary_revivals.py` from the repository root to [check the finite example](../verification/check_ternary_revivals.py). See the [guided application](../learning/milestones.md) and [overview](../README.md).
