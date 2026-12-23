# One use, two uses and the long-block rate

[Science route](README.md) · [Cyclic dephasing](02-phase-quantization.md#4-the-rounded-channel-is-exactly-solvable) · [Learning route](../learning/README.md)

Suppose an oscillator either keeps its phase or receives a uniformly random phase, each with probability one half. The receiver gets no indication of which happened. With eight accessible levels, one use can transmit **one qubit** at entanglement fidelity $`3/4`$. Two uses together can transmit **at least two qubits** at that fidelity. Yet the capacity for increasingly long blocks with error tending to zero is only **0.78308 qubits per use**. The difference lies in which error each task tolerates.

## The same physical channel

Here $`N`$ counts the available levels $`0,\ldots,N-1`$ of **each** oscillator. The [general model](01-model.md) uses that letter for the number operator. Write $`\Delta`$ for complete dephasing in the number basis. The phase law and channel are

```math
\begin{aligned}
\mu&=\tfrac12\delta_0+\tfrac12\frac{d\theta}{2\pi},\\
\mathcal M_N&=\tfrac12(\mathrm{id}+\Delta).
\end{aligned}
```

A uniform phase kills every off-diagonal number coherence upon averaging. The mixture therefore preserves each number probability and halves each off-diagonal entry. Each use draws its own phase independently. A phase shared by all oscillators would preserve coherence inside a fixed total-number subspace.

For a block of $`b`$ uses, send half of a maximally entangled state of Schmidt rank $`d`$ through an encoder, the $`b`$ channels and a recovery. Call this composite channel $`\Lambda`$. The reference $`R`$ is untouched. We use the overlap convention

```math
\begin{aligned}
|\Phi_d\rangle&=\frac1{\sqrt d}\sum_{k=0}^{d-1}|k,k\rangle,\\
F_e&=\langle\Phi_d|(\mathrm{id}_R\otimes\Lambda)
(\Phi_d)|\Phi_d\rangle,
\end{aligned}
```

where $`\Phi_d`$ inside the channel denotes the projector. Encoding and recovery are deterministic quantum channels. There is no bypass, pre-shared entanglement, auxiliary communication or postselection.

| Block length | Criterion | Answer for $`N\ge2`$ |
|---|---|---|
| One | $`F_e\ge3/4`$ | Largest $`d`$ is 2 |
| Two | $`F_e\ge3/4`$ | Largest dimension $`d_N=\sqrt{2N}+O(1)`$ as $`N\to\infty`$ |
| Growing at fixed $`N`$ | $`F_e\to1`$ | Capacity $`Q_N=\frac{N+1}{2N}\log_2(N+1)-1`$ qubits per use |

## One use

Complete dephasing measures number and retains only the classical result. It breaks entanglement with the reference. Any product state has overlap at most $`1/d`$ with $`\Phi_d`$ by Cauchy–Schwarz, and convexity extends the bound to separable states. The identity branch contributes at most one. Encoding the logical basis directly into $`d\le N`$ number levels attains both bounds, since dephasing preserves each label. Thus

```math
F^\star_{\mathrm{one}}(N,d)
=\tfrac12(1+1/d),\qquad d\le N.
```

The upper bound holds for every $`d`$, so larger cutoffs cannot lift the one-use threshold above two.

## Two uses and one recovery

Write $`d_N`$ for the largest logical dimension meeting the two-use threshold. Call the first oscillator's number the row and the second's the column. Let $`F_0,F_R,F_C,F_{RC}`$ denote the scores when neither, the row, the column or both dephase. These are conditional scores for **one fixed code**. Averaging the branches is valid because the overlap is linear in the output state. With $`\delta=(1-F_R)+(1-F_C)`$,

```math
\begin{aligned}
4F_e &= F_0+F_R+F_C+F_{RC}\\
     &\le 3+1/d-\delta.
\end{aligned}
```

Both dephasings together break entanglement, just as complete dephasing did for one use. The two single errors are harder to analyze. A row and a column intersect at one cell. For an isometric encoding $`W`$, their projectors $`P_i,Q_j`$ satisfy

```math
W^\dagger P_i Q_j W
=W^\dagger|i,j\rangle\langle i,j|W.
```

This operator has rank at most one. To see why this matters, represent the common decoder by an isometry $`V`$ followed by discarding an auxiliary system. Perfect correction of each branch would force $`VP_iW`$ and $`VQ_jW`$ to send every logical vector to itself tensored with a fixed auxiliary vector for that error. Indeed, the corrected vector must remain pure, and preserving its superpositions forces the same auxiliary vector for every input. Taking the inner product of these maps makes each overlap above a scalar multiple of the logical identity. For $`d\gt1`$ that forces all of them to vanish, though their sum is the identity. The quantitative issue is how closely a code can approach simultaneous correction.

The [two-oscillator theorem in Bosonic Phase Memory](https://github.com/GoGoKo699/Bosonic-Phase-Memory/blob/475b214711744ed5882ef77a2d7cbfb66dc93312/science/08-two-oscillators.md) gives the construction and the converse for arbitrary deterministic encoders and recoveries. Uniformly when $`d/\sqrt N`$ stays in a compact subinterval of $`(0,\infty)`$, the optimal fidelity obeys

```math
F^\star_{N,d}
=\frac34+\frac1{4d}-\frac{d}{8N}+O(N^{-1}).
```

A balanced construction attains $`F_0=1`$ and $`F_{RC}=1/d`$. The leading loss across its two single-error branches is $`d/(2N)`$, and the converse shows why a common recovery cannot improve the leading tradeoff. Balancing that loss against $`1/d`$ explains the scale $`d^2\simeq2N`$. The theorem establishes the full-sequence threshold $`d_N=\sqrt{2N}+O(1)`$. It also constructs codes with $`d=2t`$ at $`N=2t^2`$ for all sufficiently large integers $`t`$, where the displayed leading corrections cancel.

### What an announced branch would change

Suppose the receiver learns which coordinates dephased. Encode $`d=N`$ labels by

```math
|k\rangle\longmapsto
\frac1{\sqrt N}\sum_{i=0}^{N-1}
|i,k-i\bmod N\rangle.
```

After row dephasing, keep $`i`$ as a syndrome and coherently add it to the second number modulo $`N`$. The recovered number is $`k`$ and the syndrome distribution is independent of $`k`$. After column dephasing interchange the roles. Either decoder works with no error, and both dephasings preserve the classical label. This assisted code reaches $`(3+1/N)/4`$. The branch announcement permits a choice of decoder that the unflagged problem excludes.

### Eight levels per oscillator

For $`N=8`$ and $`d=4`$, encode $`k`$ uniformly on the 16 cells with $`i+j\bmod8`$ equal to $`2k`$ or $`2k+1`$. Color these cells by $`k`$. For each color, collect the normalized row and column restrictions into one list. The columns of the positive square root of its Gram matrix have the same inner products. Mapping each restriction to its logical label tensored with the corresponding column therefore gives an isometry on the span. Extend within each color and discard the auxiliary system. This is one decoder covering all four branches.

The companion proof evaluates this code by Fourier modes. Its scores are $`F_0=1`$, $`F_{RC}=1/4`$ and

```math
F_R=F_C=\frac12+\frac{1+\cot(\pi/16)}{16}.
```

Their mean is $`0.750854359129\ldots`$. This certifies $`d_8\ge4`$. The exact integer optimum at general finite cutoff remains open.

## Many uses at a fixed cutoff

Fix $`N`$ first. Let $`Q_N`$ be the supremum of achievable rates $`\liminf_{b\to\infty}b^{-1}\log_2 M_b`$ for codes of dimension $`M_b`$ with $`F_e\to1`$. Here $`b`$ indexes block length. The following calculation specializes the established [cyclic capacity formula](02-phase-quantization.md#4-the-rounded-channel-is-exactly-solvable).

**Exact phase representation.** Define $`Z|n\rangle=e^{-2\pi i n/N}|n\rangle`$. Averaging the $`N`$ powers of $`Z`$ kills exactly the off-diagonal entries because distinct levels have distinct residues. Thus

```math
\mathcal M_N(\rho)=\sum_{m=0}^{N-1}q_m Z^m\rho Z^{-m},
```

```math
q_0=\frac{N+1}{2N},\qquad
q_m=\frac{1}{2N}\quad(1\le m\lt N).
```

The identity receives weight from both parts of the law. This representation is exact without a rounding estimate.

**Optimization.** An isometry takes $`|n\rangle`$ to $`|n\rangle|e_n\rangle`$, with

```math
|e_n\rangle=\sum_{m=0}^{N-1}
\sqrt{q_m}\,e^{-2\pi i mn/N}|m\rangle.
```

Measuring the output number and preparing $`|e_n\rangle`$ reproduces the complementary output. Hence the channel is degradable. The [quantum coding theorem and degradability](../learning/anchor.md#operational-quantum-capacity) reduce its capacity to the maximum of the coherent information $`I_c=S(B)-S(F)`$, with receiver $`B`$ and environment $`F`$.

For an ensemble of inputs with classical label $`X`$, the coherent information of the mixture exceeds the ensemble average by the mutual information difference $`I(X;B)-I(X;F)\ge0`$. This proves concavity by data processing. For two uses, the sum of the marginal coherent informations exceeds the joint value by $`I(B_1;B_2)-I(F_1;F_2)\ge0`$ by the same argument. Iteration rules out an advantage from entangled block inputs in the regularized formula.

Dephasing the input preserves the complement and can only increase the receiver entropy. Cyclic shifts of the diagonal probabilities then leave both entropies unchanged, since shifting $`n`$ applies a common diagonal unitary to the environment vectors. Averaging over these shifts makes the input $`I_N/N`$, optimal by concavity.

**Evaluation.** The receiver has entropy $`\log_2N`$. The uniform mixture of environment states is diagonal with entries $`q_m`$ by character orthogonality. Its entropy is $`H(q)`$. Substituting the weights gives

```math
\begin{aligned}
Q_N&=\log_2N-H(q)\\
   &=\frac{N+1}{2N}\log_2(N+1)-1.
\end{aligned}
```

At $`N=8`$, this is $`0.7830828\ldots`$ qubits per use. The two-use code above carries one qubit per use with a fixed error allowance. Repeating that code on independent blocks multiplies their entanglement fidelities, so simple repetition drives the total fidelity toward zero.

## Comparing rates and resources

Now increase the cutoff. Taking logarithms of the two-use threshold and expanding the capacity give

```math
\begin{aligned}
\log_2 d_N&=\tfrac12\log_2N+\tfrac12+O(N^{-1/2}),\\
Q_N&=\tfrac12\log_2N-1+O((\log N)/N).
\end{aligned}
```

The two-use **total** is $`Q_N+3/2+O(N^{-1/2})`$ qubits. For a per-use comparison, divide that total by two. The ratio $`(\log_2 d_N)/(2Q_N)`$ tends to $`1/2`$. The capacity limit takes the block length to infinity at fixed cutoff before comparing different cutoffs.

A hard cutoff also differs from the [mean photon budget](01-model.md#the-charged-resource). For this law the $`m`$ phase-bin probabilities equal the cyclic weights above with $`N=m`$. Consequently $`D_m(\mu)=Q_m`$. The [mean-energy theorem](03-capacity.md#main-theorem) with $`m=\lceil E\rceil`$ then gives

```math
Q_\mu(E)=\tfrac12\log_2 E+O(1).
```

A mean budget allows rare occupations above the first $`m`$ levels. The identical leading coefficient follows from the theorem's control of those tails. The exact cutoff formula alone cannot determine the constant term under a mean constraint or the fidelity of a short block.
