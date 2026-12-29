# How fast does capacity approach its ceiling?

[Science route](README.md) · [Comparison proof](09-entropy-gap.md) · [Numerical checks](../verification/README.md#capacity-shortfall)

The [histogram theorem](03-capacity.md) estimates the capacity to a constant number of qubits per use. For a smooth phase density, the whole distance to the infinite-energy limit can be much smaller. Two photon distributions can both recover the limit yet require very different energies to get within a prescribed distance of it.

## A bound at every energy

Use the [independent-use channel and mean constraint](01-model.md). Write $`du=d\theta/(2\pi)`$ for uniform probability on the circle. Here the phase law has density $`f=d\mu/du`$, with fixed bounds $`0\lt a\le f\le b\lt\infty`$ almost everywhere. The signal has no access to the realized phase. The [unconstrained capacity](../references/related-work.md#exact-unconstrained-capacity-for-phase-densities) in qubits per use is

```math
Q_\infty=\int f\log_2 f\,du.
```

Let $`\widehat f_\ell=\int e^{-i\ell\theta}f(\theta)\,du`$ and define

```math
B_f(E)=\sum_{\ell\in\mathbb Z}|\widehat f_\ell|^2
\min\left\{1,\frac{\ell^2}{(E+1)^2}\right\}.
```

**Theorem.** For every $`E\ge0`$, one Fock-diagonal distribution $`p^{\rm sin}`$ depending only on the energy obeys

```math
\begin{aligned}
\frac{a\, B_f(E)}{300 b^4\ln 2}
&\le Q_\infty-Q_\mu(E)\\
&\le Q_\infty-I_c(p^{\rm sin},\mathcal N_\mu)\\
&\le \frac{\pi^2 b\,B_f(E)}{a^4\ln 2}.
\end{aligned}
```

Take $`L=\lfloor 2E\rfloor+1`$. On $`0\le n\lt L`$ use

```math
p_n^{\rm sin}=\frac{2}{L+1}
\sin^2\!\left(\frac{(n+1)\pi}{L+1}\right)
```

and put zero elsewhere. These are probabilities in a diagonal density matrix. A single pure superposition with those amplitudes would have zero coherent information. The achieved rate uses the [coding theorem](01-model.md#why-the-single-letter-formula-is-valid-here) across many channel uses.

The constants are uniform at fixed $`a,b`$. They need not stay controlled when a density develops zeros, sharp unbounded peaks or an atomic component. The bounds determine the optimal order of the shortfall, leaving the best leading coefficient open.

## Why a rare high photon number cannot evade the bound

For any distribution let $`q_n=\sqrt{p_n}`$, extended by zero to all integers. Define $`H_\ell=\|q-T_\ell q\|_2`$, using the shift $`(T_\ell q)_n=q_{n-\ell}`$. The [entropy comparison](09-entropy-gap.md) proves that the shortfall for this input, in nats, is between $`a/(12 b^4)`$ and $`b/a^4`$ times

```math
\sum_\ell |\widehat f_\ell|^2 H_\ell^2.
```

A frequency matters only to the extent that shifting the square roots of the photon probabilities by that frequency changes them.

For $`\ell\ne0`$ choose $`m=\lceil 4(E+1)/|\ell|\rceil`$. At distance $`d=m|\ell|`$, Cauchy–Schwarz and the mean constraint give

```math
\langle q,T_dq\rangle
=\sum_{n\ge d}\sqrt{p_n p_{n-d}}
\le\sqrt{\sum_{n\ge d}p_n}
\le\sqrt{E/d}\le1/2 .
```

Hence $`H_d\ge1`$. Repeating the short shift and applying the triangle inequality gives $`m H_\ell\ge H_d`$. Since $`m\le1+4(E+1)/|\ell|`$,

```math
H_\ell^2\ge\frac1{25}
\min\left\{1,\frac{\ell^2}{(E+1)^2}\right\}.
```

This holds for every admissible distribution, including infinitely supported ones.

## Why one distribution suffices

The sine probabilities sum to one by the finite cosine sum. Reflection about the midpoint gives mean $`(L-1)/2\le E`$. Their square roots obey the three-term sine recurrence with zeros at $`-1,L`$. Multiplying by $`q_n`$ and summing yields $`\langle q,T_1q\rangle=\cos(\pi/(L+1))`$. Consequently

```math
H_1^2=2-2\cos\frac{\pi}{L+1}\le\frac{\pi^2}{(L+1)^2},
\qquad H_\ell^2\le\min\{2,\ell^2 H_1^2\}.
```

The cap two follows from nonnegative square roots and the other bound from telescoping. As $`L+1\ge E+1`$, the same source matches every shift bound up to a constant. Apply the entropy comparison and divide by $`\ln2`$ to obtain the theorem. Parseval and dominated convergence also give $`B_f(E)\to0`$, recovering the ceiling in this class.

## Smoothness and jumps

The weighted sum is comparable to a directly observable property of the density. Average the squared difference $`\|f(\cdot+h)-f\|_2^2`$ for $`0\le h\le 1/(E+1)`$. Parseval gives weights $`2(1-\sin z/z)`$ at $`z=\ell/(E+1)`$, with value zero at zero. These weights are comparable to $`\min(1,z^2)`$ by Taylor expansion at zero, strict positivity away from zero and convergence to two at infinity.

- **Smooth density.** For any nonconstant periodic $`H^1`$ density, meaning it has a square-integrable weak derivative, $`(E+1)^2 B_f(E)`$ increases to $`\sum_\ell \ell^2|\widehat f_\ell|^2=\|f'\|_2^2`$. Thus the gap is $`\Theta(E^{-2})`$. Conversely, gap $`O(E^{-2})`$ forces this derivative to exist in $`L^2`$ by the same monotone limit. For the uniform density every rate here is zero.
- **Finitely many jumps.** Suppose $`f`$ is Lipschitz on each of finitely many arcs up to the one-sided endpoints and has jumps $`\Delta_j`$, at least one nonzero. At small positive $`h`$ each jump contributes an interval of length $`h`$ with difference $`\Delta_j+O(h)`$. Elsewhere the difference is uniformly $`O(h)`$. Thus the translation square is $`h\sum_j|\Delta_j|^2/(2\pi)+O(h^2)`$. Averaging gives a gap of order $`E^{-1}`$. A jump alone places no smoothness restriction on the rest of the density.

For example, $`1+\tfrac12\cos\theta`$ and $`1+\tfrac12\,\mathrm{sign}(\cos\theta)`$ have the same upper and lower bounds. To reach within $`\epsilon`$ qubits per use of their respective ceilings, the first requires order $`\epsilon^{-1/2}`$ photons on average and the second order $`\epsilon^{-1}`$. The [finite check](../verification/README.md#capacity-shortfall) uses these two laws.

## What flat and thermal inputs miss

With the same support length $`L`$, flat probabilities have $`H_\ell^2=2\min(1,|\ell|/L)`$. A thermal distribution with mean $`E`$ is geometric. For $`E\gt0`$ its overlap gives $`H_\ell^2=2[1-(E/(E+1))^{|\ell|/2}]`$. Both weights are comparable to $`\min(1,|\ell|/(E+1))`$ at high energy. For the thermal case use $`\ln(1+1/E)\sim1/E`$.

| Phase density | Optimal and sine shortfall | Flat or thermal shortfall |
| --- | --- | --- |
| Nonconstant periodic H¹ | Θ(1/E²) | Θ(1/E) |
| Piecewise Lipschitz with nonzero jumps | Θ(1/E) | Θ(log E / E) |

For the first row a nonzero fixed Fourier coefficient supplies the lower bound and the sum weighted by $`|\ell|`$ is finite. For the second, integrate by parts on the arcs. The piecewise derivative is integrable, so its Fourier coefficients vanish at infinity. With jump locations $`\theta_j`$ distinct on the circle,

```math
i\ell\widehat f_\ell=
\frac1{2\pi}\sum_j\Delta_j e^{-i\ell\theta_j}+o(1).
```

In the sum of $`\ell|\widehat f_\ell|^2`$ up to $`E`$ over positive integers, the diagonal jump terms contribute a positive multiple of $`\ln E`$. The cross terms stay bounded because the partial sums of each nonconstant geometric progression are bounded and $`1/\ell`$ decreases to zero. The remainder is $`o(\ln E)`$ by harmonic averaging. Above $`E`$, the squared Fourier tail is $`O(1/E)`$. This proves the second row using the same entropy comparison.

## No common rate for all continuous densities

For any proposed positive rate $`r(E)\downarrow0`$, take energies $`E_j\uparrow\infty`$ such that $`r(E_j)\le16^{-j}`$ and strictly increasing integers $`K_j\gt E_j+1`$. For fixed $`0\lt c\lt1`$ use

```math
f(\theta)=1+c\sum_{j\ge1}2^{-j}\cos(K_j\theta).
```

Uniform convergence makes this a continuous density between $`1-c`$ and $`1+c`$. The Fourier pair at $`K_j`$ contributes $`c^2 4^{-j}/2`$ to $`B_f(E_j)`$. The capacity gap therefore fails to be $`O(r(E))`$ even for this one fixed density. Regularity matters in addition to positivity.
