# The entropy loss of one photon distribution

[Capacity shortfall](08-capacity-shortfall.md) · [Model](01-model.md) · [Checks](../verification/README.md#capacity-shortfall)

Let $`du=d\theta/(2\pi)`$ and $`d\mu=f\,du`$, with $`0\lt a\le f\le b\lt\infty`$. For a photon distribution $`p`$ of finite mean write $`q_n=\sqrt{p_n}`$, extended by zero to $`\mathbb Z`$. Use the convention $`\widehat f_\ell=\int f(\theta)e^{-i\ell\theta}\,du`$. Define the weighted translation cost

```math
W(f,q)=\sum_\ell |\widehat f_\ell|^2
\sum_{n\in\mathbb Z}(q_n-q_{n-\ell})^2 .
```

**Comparison.** With the rate and ceiling of the [shortfall theorem](08-capacity-shortfall.md), the loss in natural units satisfies

```math
\frac{a}{12b^4}W(f,q)
\le (\ln 2)\,[Q_\infty-I_c(p,\mathcal N_\mu)]
\le\frac{b}{a^4}W(f,q).
```

The challenge is to compare two entropies that become close. Separate constant-accuracy estimates for each entropy could hide the entire difference. We keep the difference inside one minimization.

## Two relative entropies

First take finite support and work on the space spanned by occupied number levels. Set

```math
|\phi_\theta\rangle=\sum_n q_n e^{-in\theta}|n\rangle,\qquad
P=\int |\phi_\theta\rangle\langle\phi_\theta|\,du=\mathrm{diag}(p),
```

```math
R=\int f(\theta)|\phi_\theta\rangle\langle\phi_\theta|\,du,\qquad
R_{ij}=q_iq_j\widehat f_{i-j}.
```

The matrix $`R`$ has the same nonzero spectrum as the environment in [Eq. (1.7)](01-model.md#an-arbitrary-measure-dilation). Indeed the vector $`\sum_n q_n|n\rangle|e_n\rangle`$ purifies both. This auxiliary marginal differs from the receiver output $`P`$ of the diagonal input. Since $`R`$ has diagonal $`p`$, the coherent information in nats is $`D_{\rm e}(R\|P)=\mathrm{Tr}\,R(\ln R-\ln P)`$. We must estimate

```math
\Delta=\int f\ln f\,du-D_{\rm e}(R\|P).
```

## Keep the difference inside a square

Put $`A=R-P`$. On matrices let $`\mathcal L_t(X)=(1-t)XP+tRX`$ and use the Hilbert–Schmidt inner product. On the chosen support $`R\ge aP\gt0`$. The scalar identity

```math
x\ln x-x+1=(x-1)^2\int_0^1\frac{1-t}{1-t+tx}\,dt
```

gives

```math
D_{\rm e}(R\|P)=\int_0^1(1-t)
\langle A,\mathcal L_t^{-1}(A)\rangle\,dt.
```

To verify it, take eigenvectors $`u_i,v_j`$ of $`R,P`$ with eigenvalues $`r_i,p_j`$. Each $`|u_i\rangle\langle v_j|`$ is an eigenmatrix with eigenvalue $`(1-t)p_j+tr_i`$. The corresponding entry of $`A`$ is $`(r_i-p_j)\langle u_i|v_j\rangle`$. Use the scalar identity at $`r_i/p_j`$ with weight $`p_j|\langle u_i|v_j\rangle|^2`$ and sum. The two linear trace terms cancel. No common eigenbasis for $`R,P`$ has been assumed.

Define the real function $`g_t=(f-1)/(1-t+tf)`$ and the quadratic functional

```math
\begin{aligned}
F_t(X)=\int\big[ &(1-t)\|(X-g_t I)\phi_\theta\|^2\\
 &+tf\|(X^\dagger-g_t I)\phi_\theta\|^2\big]\,du.
\end{aligned}
```

Expansion gives quadratic term $`\langle X,\mathcal L_t(X)\rangle`$, linear term $`-2\Re\langle X,A\rangle`$ and constant $`\int (f-1)^2/(1-t+tf)\,du`$. The adjoint in the second square places $`R`$ on the left of $`X`$. Minimizing over all complex matrices gives $`X=\mathcal L_t^{-1}(A)`$. Applying the scalar identity also to the classical term yields

```math
\Delta=\int_0^1 (1-t)\min_X F_t(X)\,dt .
```

This uses the [variational approach to relative entropy](../references/related-work.md#the-distance-to-the-density-ceiling). We need both squares because $`P`$ and $`R`$ generally do not commute.

## Resolve by frequency

Drop the weight $`f`$ multiplying the second square while retaining $`g_t`$ exactly. Call the resulting functional $`F_t^0`$. As $`a\le1\le b`$, one has $`a F_t^0\le F_t\le bF_t^0`$ for every $`X`$.

By Parseval the modified problem separates over indices $`i,j\in\mathbb Z`$. With $`z=\widehat{g_t}_{i-j}`$ and $`x=X_{ij}`$ the contribution is

```math
(1-t)|xq_j-zq_i|^2+t|xq_i-zq_j|^2 .
```

Indeed the first output component $`i`$ is expanded at the exponential $`e^{-ij\theta}`$. For the second square use component $`j`$, frequency $`i`$ and conjugate the coefficient, using reality of $`g_t`$. Entries outside the occupied support are fixed to zero. If one weight vanishes, zero is already a minimizer. The terms with one missing index still contribute.

For $`0\lt t\lt1`$ the minimum is $`|z|^2`$ times

```math
\frac{t(1-t)(p_i-p_j)^2}{(1-t)p_j+tp_i},
```

taken as zero when both weights vanish. Factor $`p_i-p_j=(q_i-q_j)(q_i+q_j)`$. The denominator is at most $`(q_i+q_j)^2`$ and at least $`t(1-t)(p_i+p_j)`$. It follows that

```math
t(1-t) W(g_t,q)\le\min_X F_t^0(X)\le2W(g_t,q).
```

Dropping the indices outside the support would give a false zero for a distribution on just one number level. Its true coherent information is zero and it loses the entire ceiling.

## Return to the original density

Write $`Q(h)=\sum_n q_n e^{inh}`$. Two uses of Parseval give, for any square-integrable $`g`$,

```math
W(g,q)=\int |Q(h)|^2
\int |g(\theta+h)-g(\theta)|^2\,du(\theta)\,du(h).
```

In fact the inner integral has weights $`|e^{i\ell h}-1|^2`$ on the squared Fourier coefficients. Integration against $`|Q|^2`$ turns each weight into the squared translation distance of $`q`$.

The derivative of $`x\mapsto(x-1)/(1-t+tx)`$ lies between $`b^{-2}`$ and $`a^{-2}`$ on $`[a,b]`$. Applying this fact to each difference under the integral gives

```math
b^{-4}W(f,q)\le W(g_t,q)\le a^{-4} W(f,q).
```

The comparison now follows by integrating. The lower integral is $`\int_0^1 t(1-t)^2dt=1/12`$ and the upper is $`\int_0^1 2(1-t)dt=1`$.

## Infinite photon tails

Condition $`p`$ on levels $`0,\dots,K`$ and let $`s`$ be the omitted probability. For either the number distribution or the ensemble of environment vectors in Eq. (1.7), the full entropy lies between the weighted conditional entropies and that sum plus binary entropy $`h_2(s)`$. This is the entropy-of-mixing inequality, obtained by attaching the binary flag and bounding its mutual information by its entropy.

The tail contribution is bounded by $`sH(p\mid n\gt K)`$ since the environment components are pure. It vanishes because the finite mean guarantees $`H(p)\le g(E)\lt\infty`$ by [Eq. (1.10)](01-model.md#why-the-single-letter-formula-is-valid-here). Thus the two truncated entropies converge separately. Meanwhile the conditioned square roots converge in $`\ell^2`$, all squared translation distances are bounded by two, and $`\sum_\ell|\widehat f_\ell|^2`$ is finite. Dominated convergence gives the comparison for the full distribution. This limit controls the [mean-energy optimization](08-capacity-shortfall.md#why-a-rare-high-photon-number-cannot-evade-the-bound) without a hard cutoff.
