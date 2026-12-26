---
title: "Entropy convergence for unregularized kinetic adaptive biasing potentials"
author: "Xinglang Zhang and Zhiqing Cui"
date: "26 December 2026"
geometry: margin=26mm
fontsize: 11pt
---

# Theorem

We consider the kinetic adaptive biasing **potential** (ABP) in equations (22) and (23) of Lelièvre, Lin and Monmarché [1], as specified in PC-90953 and its revised proposal #8110. Write $x=(y,z)\in\mathbb T^m\times\mathbb T^{d-m}$ and $v=(u,w)\in\mathbb R^m\times\mathbb R^{d-m}$. Use normalized torus measure. For the phase-space density $p=p_t$ let
$$
 r(t,y)=\int p(t,y,z,u,w)\,dz\,dv,\qquad
 B(t,y)=\frac{\alpha}{\beta}\log r(t,y).
$$
For $1\le m<d$, $\alpha,\beta>0$ finite and $U$ smooth on the position torus, consider
$$
 \partial_t p=L_t^*p,\quad
 L_t=v\cdot\nabla_x-(v+\nabla_x(U+B))\cdot\nabla_v
                +\beta^{-1}\Delta_v.                                  \tag{1}
$$

**Claim.** For every admissible global solution, $H(p_t\mid p_*)\to0$. Here $H$ denotes relative entropy and
$$
 A(y)=-\beta^{-1}\log\int e^{-\beta U(y,z)}dz,\quad
 r_*(y)\propto e^{-\beta A(y)/(1+\alpha)},\quad
 p_*(x,v)=r_*(y)\,\gamma_y(z,v),
$$
where $\gamma_y$ is the normalized density proportional to $e^{-\beta(U(y,z)+|v|^2/2)}$ in $(z,v)$. The additive constant in $A$ is immaterial.

We use exactly the stipulated solution class. The laws are weakly continuous with finite second moments and finite relative entropy, the density is smooth and solves (1) classically at positive times, and $r$ is smooth and strictly positive there. The argument starts at an arbitrary positive time. It is conditional on existence and makes no assertion of well-posedness, uniqueness or a rate.

The main difficulty is to prevent the spatial marginal from retaining entropy after the velocity dissipation has become small. We first control derivatives in $z$ by commuting a time-dependent derivative with (1). The commutator produces no derivatives of the bias force and requires no uniform bounds on this force at late times. For $r$ itself, the logarithmic bias produces a positive pressure in the momentum equation. Compensated integrability of the resulting space-time tensor gives a uniform integrability bound stronger than entropy. A weak-type estimate then rules out oscillations of $r$.

# Free energy and dissipation

Write $\mu\propto e^{-\beta(U+|v|^2/2)}$ for the unbiased probability density on the full space and put
$$
 \mathcal E(t)=H(p_t\mid p_*)+\alpha H(r_t\mid r_*).
$$
Since $p_*/\mu$ is proportional to $r_*^{-\alpha}$, this equals $H(p_t\mid\mu)+\alpha\int r_t\log r_t$ minus its value at equilibrium. Define vector densities
$$
 G=\nabla_v p+\beta v p,\qquad H_z=\nabla_z p+\beta p\nabla_z U,
 \qquad I_v(t)=\int |G|^2/p,\qquad I_z(t)=\int |H_z|^2/p .
$$
Use zero for $0/0$. At zeros of the smooth nonnegative density its first derivatives vanish. We will use
$$
 \mathcal E(t)+\beta^{-1}\int_s^t I_v(a)da=\mathcal E(s)
                    \quad(0<s<t).                                    \tag{2}
$$

## Localization on finite intervals

On any compact positive time interval the given $B$ is smooth with bounded derivatives. Regard it as a fixed coefficient. The diffusion with generator $L_t$ has globally Lipschitz drift there. For a smooth compactly supported terminal test $\varphi$, the backward solution $P_{a,t}\varphi$ is bounded with bounded spatial and velocity derivatives of all orders on the interval. Indeed the additive-noise flow can be differentiated in the initial data, and its variational equations have bounded coefficients and bounded higher drift derivatives. The backward equation follows from the Markov property and Itô's formula.

Testing (1) against this backward solution cut off at velocity radius $R$ gives $p_t=P_{s,t}^*p_s$. For a cutoff $\chi_R(v)=\chi(v/R)$ equal to one on $|v|\le R$ and zero beyond $2R$, the error is an integral against $p_a$ on the annulus, with bounded multiplier because the velocity drift grows only linearly. Dominated convergence in time suffices. The SDE representation now gives a uniform second moment on each such compact interval from the moment at its starting time.

## Entropy balance

Let $h=p/\mu$, and take convex approximations $\Phi_n$ of $h\log h-h+1$ as functions of the scalar argument. Set $\Phi_n(1)=\Phi_n'(1)=0$ and take $0\le r'\Phi_n''(r')\uparrow1$ for $r'>0$ using smooth cutoffs supported in $(0,\infty)$, equal to one on expanding compact subintervals. For each $n$, $\Phi_n$ has at most linear growth with bounded first derivative. Let $Q_n(b)=\int_0^b a\Phi_n''(a)da$, so $0\le Q_n(h)\uparrow h$.

The chain rule for $\mu\Phi_n(h)$, integrated with the velocity cutoff, gives after removal of the cutoff
$$
 \left[\int\mu\Phi_n(h)\right]_s^t
 =-\frac1\beta\int_s^t\!\int\mu\Phi_n''(h)|\nabla_v h|^2
   -\beta\int_s^t\!\int\mu Q_n(h)\, u\cdot\nabla_y B.                  \tag{3}
$$
In detail, the generator at zero bias has invariant density $\mu$, so its adjoint acting on $\mu\Phi_n(h)$ contributes only cutoff terms besides the displayed diffusion dissipation. The bias in the density equation gives $\Phi_n'(h)\nabla_yB\cdot\nabla_u p$. Integrating by parts gives $-\mu\nabla_yB\cdot\nabla_u Q_n(h)$ up to a cutoff term. Integrating by parts again uses $\nabla_u\mu=-\beta u\mu$. The cutoff errors are dominated by a constant depending on $n,s,t$ times $\mu+p$ on the annulus, since $\Phi_n'$ is bounded and $Q_n(h)\le h$. Choose radial cutoffs increasing to one and use monotone convergence for the nonnegative dissipation. This argument is valid at zeros of $p$ by the choice of $\Phi_n$.

Let $n\to\infty$, using monotone convergence and the moment bound for the last term. The dissipation becomes $I_v/\beta$. The collective flux $j=\int up\,dz\,dv$ satisfies $\partial_t r+\operatorname{div}_y j=0$ by (1). Thus $\alpha\,d\int r\log r/dt=\beta\int j\cdot\nabla_yB$ in distributions and hence upon time integration. This cancels the bias term in (3), proving (2).

In particular $\int_1^\infty I_v<\infty$. There is also a uniform second moment for $t\ge1$ by the entropy bound relative to $p_*$ and its finite exponential moment of $c|v|^2$ for $0<c<\beta/2$. These bounds have no dependence on late-time derivatives of $B$.

# Equilibration at fixed collective coordinate

Denote by $G_w$ the last $d-m$ components of $G$. Direct differentiation of (1) gives
$$
 (\partial_t-L_t^*)G_w=-H_z-G_w,\qquad
 (\partial_t-L_t^*)H_z=(\nabla_z\nabla_x U)G.                         \tag{4}
$$
For example, commuting $\nabla_w$ through $L_t^*$ yields $-\nabla_zp+\nabla_wp$. Commuting multiplication by $\beta w$ contributes $-\beta(w+\nabla_z U)p-2\nabla_wp$. In the second equation the two terms are the mixed Hessian acting on $\nabla_v p$ and on $\beta vp$. The bias is independent of $z$ and $v$.

For $s$ with $I_v(s)<\infty$ put $K_a=G_w(a)+(a-s)H_z(a)$. Its source in the forward equation is
$$
 S_a=-G_w(a)+(a-s)(\nabla_z\nabla_x U)G(a).
$$
For $s<t\le s+2$, the following estimate holds, with $C=1+2\|\nabla_z\nabla_x U\|_\infty$ using operator norm,
$$
 \left(\int |K_t|^2/p_t\right)^{1/2}
 \le\sqrt{I_v(s)}+C\int_s^t\sqrt{I_v(a)}\,da .                        \tag{5}
$$
Indeed for any smooth compact vector test $\varphi$, duality gives
$$
 \langle K_t,\varphi\rangle
 =\langle G_w(s),P_{s,t}\varphi\rangle+
   \int_s^t\langle S_a,P_{a,t}\varphi\rangle da .
$$
To justify this without preliminary global bounds on $H_z$, use $\chi_R P_{a,t}\varphi$ as the backward test. The commutator error paired with $K_a$ is supported on the velocity annulus. The error multiplier
$$
 (L_a\chi_R)P_{a,t}\varphi+
 2\beta^{-1}\nabla_v\chi_R\cdot\nabla_vP_{a,t}\varphi
$$
and its first $z,w$ derivatives are uniformly bounded there for fixed $s,t$. Transfer the derivatives in $K_a$ to this multiplier. The error is bounded by a constant times the annular integral of $(1+|v|)p_a$, which vanishes after time integration. The initial and source terms are integrable by (2) and $I_v(s)<\infty$. This proves the dual identity. Jensen's inequality gives $\|P_{a,t}\varphi\|_{L^2(p_a)}\le\|\varphi\|_{L^2(p_t)}$. Cauchy–Schwarz and duality in $L^2(p_t)$ now give (5), including finiteness of its left side.

For integers $n\to\infty$, choose $s\in[n-1,n-1/2]$ with $I_v(s)\le 2\int_{n-1}^{n-1/2}I_v$. For $n\le t\le n+1$ we have $1/2\le t-s\le2$. By (5), the triangle inequality and (2),
$$
 \int_n^{n+1}(I_z+I_v)dt\longrightarrow0 .                            \tag{6}
$$

The probability measures $\gamma_y$ satisfy a logarithmic Sobolev inequality uniformly in $y$. To see this, start with the Gaussian logarithmic Sobolev inequality and push a standard Gaussian to the product of uniform torus measure and the Maxwellian using coordinatewise normal distribution functions modulo one and velocity scaling $1/\sqrt\beta$. This map is Lipschitz. The density tilt by $e^{-\beta U}$ costs a bounded factor. Indeed entropy of a nonnegative function $F$ is the infimum over $b>0$ of the integral of $F\log(F/b)-F+b$, so an upper density bound controls entropy and a lower bound controls the Dirichlet integral. The inequality extends by truncation and Sobolev approximation to square roots of densities with finite Fisher integral. In particular the usual square-root chain rule follows by approximating $\sqrt F$ by $\sqrt{F+\delta}$ at zeros.

Apply this to the conditional law $p/r$ in $(z,v)$ at each $y$. Its relative-score numerators are precisely $H_z/r$ and $G/r$. By the chain rule for entropy and (6),
$$
 D(t):=H(p_t\mid r_t\gamma_y)
 =H(p_t\mid p_*)-H(r_t\mid r_*)\ge0,\qquad
 \int_n^{n+1}D(t)dt\longrightarrow0.                                \tag{7}
$$

# Collective pressure and compactness

Write
$$
 P=\int uu^\top p\,dz\,dv,\quad
 b=\int p\nabla_yU\,dz\,dv,\quad
 E=P-\beta^{-1} r I_m .
$$
The mass and momentum equations are
$$
 \partial_t r+\operatorname{div}_y j=0,\qquad
 \partial_t j+\operatorname{div}_y(P+(\alpha/\beta) r I_m)=-j-b .        \tag{8}
$$
Indeed $r\nabla_y B=(\alpha/\beta)\nabla_y r$. Testing (1) with velocity cutoffs times $1$ or $u$ and smooth tests in $t,y$ is justified by the local moment bound. In particular the momentum flux needs only the second moment.

Over $[n,n+1]\times\mathbb T^m$,
$$
 \|j\|_1+\|E\|_1+\|b-r\nabla A\|_1\longrightarrow0 .                   \tag{9}
$$
For the first two terms use $\beta j=\int G_u\,dz\,dv$ and $\beta E=\int G_u u^\top\,dz\,dv$, where $G_u$ denotes the first $m$ components. These integration-by-parts identities follow with cutoffs for almost every time by finiteness of $I_v$ and the second moment. Cauchy–Schwarz gives (9) for these terms by (6). For the last term use $\nabla A=\int\gamma_y\nabla_yU\,dz\,dv$, boundedness of $\nabla_yU$, Pinsker's inequality and (7).

## No entropy concentration

Consider the symmetric tensor of dimension $m+1$ in time and space
$$
 \mathcal T=
 \begin{pmatrix}
 r & j^\top\\
 j & P+(\alpha/\beta) r I_m
 \end{pmatrix}.
$$
The Schur complement is the nonnegative matrix $P-jj^\top/r$ plus $(\alpha/\beta)rI_m$. Hence
$$
 \mathcal T\succeq0,\qquad
 \det\mathcal T\ge(\alpha/\beta)^m r^{m+1},\qquad
 \operatorname{Div}\mathcal T=(0,-j-b)^\top.                          \tag{10}
$$
The row divergence assertion is (8). The tensor and its divergence have bounded $L^1$ norms uniformly on unit time intervals after time one.

We use Serre's compensated integrability theorem [2, Theorem 2.2]. In dimension $N\ge2$, a positive semidefinite symmetric $L^1$ tensor $S$ compactly supported inside a ball with row divergence a bounded measure satisfies
$$
 \int (\det S)^{1/(N-1)}
 \le C_N\|\operatorname{Div} S\|_{\mathcal M}^{N/(N-1)}.
$$
Its normal trace vanishes because the tensor vanishes near the boundary. Apply this to the periodic lift of $\mathcal T$ multiplied by a smooth nonnegative cutoff equal to one on $[n,n+1]$ times one spatial fundamental cube and supported in $(n-1,n+2)$ times a fixed enlarged cube. The cutoff has uniformly bounded derivatives, so the product-rule terms are bounded in $L^1$. Taking $N=m+1$ in (10) gives
$$
 \sup_{n\ge2}\int_n^{n+1}\!\int_{\mathbb T^m} r^{1+1/m}\,dy\,dt
 <\infty .                                                         \tag{11}
$$
The positivity of $\alpha$ is useful here. The bound may deteriorate as $\alpha\downarrow0$.

## No persistent oscillations

Translate the time intervals to $Q=(0,1)\times\mathbb T^m$ and denote translated functions by a subscript $n$. Define $c=(1+\alpha)/\beta$ and the constant diagonal matrix $D_0=\operatorname{diag}(1,cI_m)$. Equations (8) give
$$
 D_0\nabla_{t,y}r_n=
 \operatorname{Div}\begin{pmatrix}0&-j_n^\top\\-j_n&-E_n\end{pmatrix}
 +\binom{0}{-j_n-b_n}.                                             \tag{12}
$$
By (9), the matrix on the right tends to zero in $L^1$, and the vector term is bounded in $L^1$.

Here are details of the compactness step at this low regularity. In any local coordinate box take a smooth compact cutoff $\zeta$ and extend by zero. With $f_n=\zeta r_n$, (12) implies on $\mathbb R^{m+1}$
$$
 \nabla f_n=\operatorname{Div} R_n+F_n,\qquad
 \|R_n\|_1\to0,\qquad \sup_n\|F_n\|_1<\infty ,
$$
where $R_n$ is the matrix in (12) left-multiplied by $\zeta D_0^{-1}$. All cutoff derivatives go into $F_n$. The fields have common compact support. Taking the divergence gives, with $\Gamma$ the fundamental solution of $\Delta$,
$$
 f_n=\sum_{i,j}\partial_{ij}\Gamma*R_{n,ij}
            +\sum_i \partial_i\Gamma*F_{n,i}.                       \tag{13}
$$
This identity holds distributionally by convolution with compactly supported distributions. The second sum is precompact in local $L^1$ since the kernel is locally integrable. On bounded sets one can truncate it at a large radius, approximate it in $L^1$ by smooth compact kernels and use uniform boundedness and equicontinuity for the latter convolutions.

For the first sum, each second derivative of the Newtonian potential is of weak type $(1,1)$. To recall the estimate for smooth compact input $g$, the $L^2$ norm is controlled by the bounded Fourier multiplier $\xi_i\xi_j/|\xi|^2$. At level $\lambda>0$, take the maximal dyadic cubes with mean $|g|$ exceeding $\lambda$. They are disjoint with total volume at most $\|g\|_1/\lambda$. Replacing $g$ by its mean on each cube gives a function bounded by $2^N\lambda$ in dimension $N$, with $L^1$ norm at most $\|g\|_1$. The $L^2$ estimate controls the measure where its image exceeds $\lambda$ by $C_N\|g\|_1/\lambda$. The differences on the cubes have zero integral. Outside fixed dilates of the cubes the integral of the absolute image of each difference is bounded by a constant times its $L^1$ norm, by subtracting the kernel at the cube center and integrating the bound $C_N\ell |x|^{-N-1}$ at distances larger than a multiple of the cube side $\ell$ from that center. Summing and including the dilated cubes gives the weak estimate.

For $L^1$ inputs, mollify (13) first. The weak estimate on the mollified first sum is uniform with numerator $C_N\|R_n\|_1$. The mollified left side and second sum converge locally in $L^1$ for each fixed $n$, so their difference inherits this weak estimate. Thus the first sum tends to zero locally in measure. This proves local precompactness in measure of $r_n$. By (11), this upgrades to subsequential $L^1$ convergence on all of $Q$ by exhaustion and uniform integrability. The same bound gives uniform integrability of $r_n\log r_n$.

For any such limit $r_\infty$, (9) and (12) imply
$$
 \partial_t r_\infty=0,\qquad
 c\nabla_y r_\infty=-r_\infty\nabla A .
$$
Multiplying by $e^{A/c}$ shows that $e^{A/c}r_\infty$ is constant on $Q$. Normalization gives $r_\infty=r_*$. Every subsequence has this same limit. Consequently
$$
 \int_n^{n+1} H(r_t\mid r_*)\,dt\longrightarrow0 .
$$

# Conclusion

Equation (7) yields $\mathcal E(t)=D(t)+(1+\alpha)H(r_t\mid r_*)$. Its integral on each successive unit interval tends to zero. Since $\mathcal E$ is nonnegative and nonincreasing by (2), it tends to zero at all late times. In particular $H(p_t\mid p_*)\to0$ for every admissible global solution of (1).

# References

[1] T. Lelièvre, X. Lin and P. Monmarché, *Convergence rates for an Adaptive Biasing Potential scheme from a Wasserstein optimization perspective*, [arXiv:2501.17979v2](https://arxiv.org/abs/2501.17979v2). Equations (22) and (23) specify the dynamics. Their Theorem 4 uses a regularized bias.

[2] D. Serre, *Compensated integrability. Applications to the Vlasov–Poisson equation and other models in mathematical physics*, [arXiv:1803.02641v3](https://arxiv.org/abs/1803.02641v3), Theorem 2.2.
