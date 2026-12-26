# Proof development and audits

26 December 2026 UTC. The action file contains selected timestamped operations for this problem.

The public listing was open. We checked the problem against the revisions in #8110 and equations (22) and (23) in Lelièvre, Lin and Monmarché. The finite positive tempering parameter, smooth positive collective marginal and conditional nature of the claim matter. The regularized result in Theorem 4 of that paper has constants depending on regularization. We do not take a limit of that bound.

The entropy dissipation gives a velocity estimate. To use it without estimates on spatial derivatives of the bias, we considered only the coordinates complementary to the collective variable. A time-dependent linear combination of a spatial score and a velocity score satisfies a forward equation with controlled source. Duality then avoids assuming integrability of the spatial score in advance. For the remaining marginal the momentum balance includes the bias through a positive scalar pressure. We checked the compact-support form of Serre's Theorem 2.2 and used a spatial periodic lift with a smooth space-time cutoff.

## Checks

1. Checked the bias sign by differentiating the collective entropy from the continuity equation. The term from the velocity drift has the opposite sign. The truncations are affine at both ends, so the cutoff errors use only mass and moments on a compact positive time interval.
2. Rechecked the commutators in the backward formulation. The diagnostic uses a mixed polynomial potential on a local coordinate chart, a bias depending only on the collective variable, and rational inverse temperatures. It tests 198 polynomial cases and 594 time-dependent combinations. It detects a reversed Hessian sign, an omitted damping term, an illegal dependence of the bias on the other coordinate and an omitted derivative of the time weight.
3. The commutator multiplier in the backward cutoff argument and its needed derivatives remain bounded for each fixed finite time window. This step uses the smooth positive marginal on that window. The bound that survives removal of the cutoff involves only the fixed potential, times and velocity dissipation.
4. Checked the pressure coefficient separately from the thermal part. The diagnostic evaluates determinants by rational elimination on 216 moment tensors in collective dimensions 1 through 8. All 72 single-atom cases attain equality. Omitting pressure fails on every one of them. This illustrates why the proof uses strictly positive tempering.
5. Rechecked the entropy normalization and the sign of dissipation on the separable example with a stationary collective Gibbs factor, uniform complementary position and a shifted Gaussian complementary velocity with exponentially decaying mean. There are 45 rational parameter choices.
6. A bounded sequence of entropies alone does not give uniform integrability of the entropy density. Equation (11) supplies an exponent greater than one. In (13) the weak estimate is applied after mollification, then passed to the actual difference of two locally integrable functions. This avoids a pointwise principal-value assumption for merely integrable tensors. Time-boundary layers are removed by uniform integrability. Finally it is the sum of the two entropies that is monotone.

The exact calculations exercise identities and boundary cases. The proof of convergence for all solutions uses the analytic arguments in the paper.
