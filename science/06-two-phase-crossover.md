# The capacity crossover for two nearby phases

[Science route](README.md) · [General mean-energy theorem](03-capacity.md)

The angular histogram determines capacity to a bounded additive error, comparable to the entire penalty from two equally likely phases. When the separation shrinks as the available mean photon number grows, the sharp constant below the logarithmic rate comes from an entropy optimization over the scaled photon number.

## Channel and limit

Use the two-point law $`\mu_{E,c}=(\delta_0+\delta_{c/E})/2`$, with $`c\ge0`$ in radians and mean photon constraint $`E\ge1`$. As in the [channel model](01-model.md), the phase is independent across uses and hidden. The capacity is for unassisted quantum communication. Take the coding limit at each $`E`$ before sending $`E`$ to infinity.

This page uses natural logarithms. Let $`s(t)=-t\log t-(1-t)\log(1-t)`$, with endpoints defined continuously. For a probability density $`f`$ on $`[0,\infty)`$, let $`h(f)`$ be its differential entropy and $`z_f(c)=\int_0^\infty e^{icx}f(x)\,dx`$. Define

```math
G(c)=\sup_{\int x f(x)\,dx\le1}
\left[h(f)-s\!\left(\frac{1-|z_f(c)|}{2}\right)\right].
```

Densities with negatively infinite entropy have objective $`-\infty`$. Relative entropy to the unit-mean exponential gives $`h(f)\le1`$.

**Theorem.** Set $`b(t)=s(\min\{t,1/2\})`$. Then

```math
-b\!\left(\frac{c}{2E}\right)
\le (\log 2) Q_{\mu_{E,c}}(E)-\log E-G(c)
\le \log\!\left(1+\frac{1}{2E}\right)
+b\!\left(\frac{c}{2E}\right).
```

Thus the capacity is $`\log_2 E+G(c)/\log 2+o(1)`$, with error uniform for $`c`$ in any bounded interval. The noiseless value is $`G(0)=1`$.

For an admissible photon-number distribution $`p`$, the complementary state is

```math
\sigma(z)=\frac12
\begin{pmatrix}1 & z\\ \overline z & 1\end{pmatrix},
\qquad z=\sum_{n\ge0}p_ne^{icn/E}.
```

Its entropy is $`s((1-|z|)/2)`$. A change $`|z-z'|\le\eta`$ changes the entropy by at most $`b(\eta/2)`$, by binary entropy continuity.

For the lower bound draw $`X`$ from any admissible $`f`$ and use $`N=\lfloor EX\rfloor`$. This has mean at most $`E`$. Replacing the density within each bin by a constant keeps its bin weight and raises entropy, so $`H(N)-\log E\ge h(f)`$. The characteristic moment changes by at most $`c/E`$.

For the upper bound start with any admissible $`N`$, including unbounded support. Draw independent $`U`$ uniformly in $`[0,1)`$ and put $`Y=(N+U)/E`$. Its density has $`h(Y)=H(N)-\log E`$ and mean at most $`1+1/(2E)`$. Set $`X=Y/(1+1/(2E))`$ to restore feasibility. Its entropy falls by $`\log(1+1/(2E))`$. The moment changes by at most $`c/(2E)`$ from $`N/E`$ to $`Y`$, and by at most $`c/(2E)`$ from $`Y`$ to $`X`$. The two inequalities then follow by taking the respective suprema. Both arguments use only the mean.

## Optimizing the input

Write $`v_c(x)=(\cos(cx),\sin(cx))`$ and $`w_f=\int f v_c`$. For a trial density

```math
g(x)=\frac{\exp[-\lambda x+u\cdot v_c(x)]}{Z},
\qquad
Z=\int_0^\infty \exp[-\lambda x+u\cdot v_c(x)]\,dx,
\qquad \lambda>0,
```

define $`a(w)=\operatorname{atanh}(|w|)w/|w|`$ with $`a(0)=0`$. Let $`J(f)`$ denote the objective. If $`g`$ has mean one, then

```math
0\le G(c)-J(g)\le (1+|w_g|)\,|a(w_g)-u|.
```

Indeed, preparing the equatorial pure environment state from each classical $`x`$ contracts relative entropy. This makes the difference of the relative-entropy remainders in the entropy expansions nonpositive. The terms that remain give

```math
J(f)-J(g)
\le \lambda\!\left(\int x f(x)\,dx-1\right)
+[a(w_g)-u]\cdot(w_f-w_g).
```

The energy term is nonpositive, and $`|w_f|\le1`$. This gives optimality at zero residual and a quantitative upper bound otherwise. For $`c>0`$, the normalizer and trigonometric expectations are integrals over one period multiplied by a geometric factor. The mean adds the expected period index times the period. This procedure integrates the entire tail.

At $`c=1`$, a numerical solution of the stationarity equations gives $`G(1)/\log 2\approx0.89509`$. The unit-mean exponential, corresponding to thermal input in the limit, gives $`0.84182`$. The [numerical check](../verification/README.md#two-phase-crossover) compares two quadrature orders and reports the residual.

The thermal input is strictly suboptimal for every $`c>0`$. For $`r(x)=e^{-x}`$, differential entropy has zero first variation along perturbations preserving mass and mean. But $`z_r=1/(1-ic)`$ has nonzero magnitude, so the first variation of the negative environment entropy is a nonzero sinusoid in $`x`$. On a compact interval, subtract from that sinusoid its weighted projection onto $`1,x`$ under $`r`$. The residual times $`r`$ is a bounded relative perturbation preserving mass and mean. It gives a strictly positive first variation.

## When the two phases merge or separate

The exact asymptotic penalties in the continuum optimization are

```math
1-G(c)\sim\frac{c^2}{2}\log\frac1c
\quad(c\downarrow0),
\qquad
G(c)=1-\log 2+\frac{1}{c^2}+O(c^{-3})
\quad(c\to\infty).
```

These are limits of $`G(c)`$ after the coding and large-$`E`$ limits.

### Small separation

The exponential trial has $`|z_r|=(1+c^2)^{-1/2}`$. Its environment entropy gives the upper bound on $`1-G(c)`$. For the converse, choose feasible densities $`f_c`$ within $`o(c^2\log(1/c))`$ of the supremum. Since $`D(f_c\Vert r)\le1-h(f_c)`$ and the environment entropy is nonnegative, the achievable bound forces convergence to $`r`$ in total variation. For independent $`X,Y`$ from $`f_c`$,

```math
1-|z_{f_c}|^2=\mathbb E[1-\cos(c(X-Y))].
```

Restrict the nonnegative integrand to a bounded square. Dividing it by $`c^2`$ gives uniform convergence there to $`(X-Y)^2/2`$. Pass to the exponential law on each square and then enlarge the squares without bound. This gives a lower limit of at least $`\operatorname{Var}_r(X)=1`$. The smaller environment eigenvalue therefore has lower limit at least $`1/4`$ after division by $`c^2`$. The binary entropy asymptotics give the converse.

### Large separation

Write $`C(w)=\log 2-s((1-|w|)/2)`$ and $`m=w_r`$. Then $`J(f)\le1-\log 2+C(w_f)-D(f\Vert r)`$. The power series gives $`C(w)\le(\log 2)|w|^2`$ on the unit disk, and $`C(w)=|w|^2/2+O(|w|^4)`$ near zero.

For $`X\sim r`$, the density of $`cX\bmod 2\pi`$ is $`e^{-y/c}/[c(1-e^{-2\pi/c})]`$, uniformly within $`O(1/c)`$ of the uniform density. For bounded $`t`$ the log moment generating function of $`t\cdot v_c(X)`$ differs from the uniform case by $`O(|t|/c)`$. Subtract $`1`$ from the exponential inside the difference of expectations to obtain the factor $`|t|`$. The uniform log moment generating function is at most $`|t|^2/4`$ by termwise comparison of the modified Bessel and exponential series.

The classical relative-entropy variational bound at $`t=2w_f`$ now gives $`D(f\Vert r)\ge |w_f|^2-O(|w_f|/c)`$. Any input with $`J(f)\ge1-\log 2`$ therefore has $`|w_f|=O(1/c)`$. Use $`t=2(w_f-m)`$ in this range. The log moment generating function is $`t\cdot m+|t|^2/4+O(c^{-3})`$, because the covariance is $`I/2+O(1/c)`$ and $`v_c`$ is bounded. Hence

```math
C(w_f)-D(f\Vert r)
\le \frac{|w_f|^2}{2}-|w_f-m|^2+O(c^{-3})
\le |m|^2+O(c^{-3}).
```

To attain the leading coefficient, tilt with $`u=2m`$ and adjust $`\lambda`$ to give mean one. At $`\lambda=1`$ the mean changes by $`O(c^{-2})`$: the linear term is the covariance of $`X`$ with $`u\cdot v_c`$, using $`\mathbb E_r[Xe^{icX}]=(1-ic)^{-2}`$. The variance tends to one, so changing $`\lambda`$ by $`O(c^{-2})`$ restores mean one. The moment becomes $`2m+O(c^{-2})`$, and relative entropy to $`r`$ is $`|m|^2+O(c^{-3})`$ by the same log moment expansion. Indeed, writing $`s=1-\lambda`$, the linear normalizer term $`s\mathbb E_rX=s`$ cancels the corresponding energy term, and the remaining cross term of order $`s|u|`$ is $`O(c^{-3})`$. Thus the achieved correction above $`1-\log 2`$ is $`|m|^2+O(c^{-3})`$. Since $`|m|^2=(1+c^2)^{-1}`$, this proves the coefficient.

The resolved-phase penalty approaches one bit. At large finite separation, optimizing the input doubles the leading recovery above that limit relative to thermal input. The gain comes from modulating the number weights at the separation frequency. The limit here concerns optimized unassisted capacity for two hidden rotations under a mean constraint, without loss.
