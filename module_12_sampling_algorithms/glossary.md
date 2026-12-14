# Module 12 glossary

| Term | Definition | Lesson |
|---|---|---|
| Inverse-transform sampling | Generating a draw from a distribution by applying the inverse of its CDF to a uniform random number. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Probability integral transform | The fact that F(X) is uniform on (0, 1) when X has the continuous CDF F. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Box-Muller transform | A method that turns two independent uniforms into two independent standard normals using polar coordinates: R = sqrt(-2 ln U1), angle = 2 pi U2. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Marsaglia polar method | A rejection variant of Box-Muller that avoids sine and cosine by sampling a point in the unit disk; it accepts a share pi/4 of candidates. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Truncated sampling by inverse transform | Sampling X conditional on a range (a, b) by restricting the uniform to the interval from F(a) to F(b) before inverting. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Discrete inverse transform | Sampling a category by finding the first cumulative probability that exceeds a uniform number, usually with a binary search. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Rejection sampling | Drawing from a target density by proposing from an easier density and accepting each proposal with probability f(x) / (M g(x)). | [12_02](html/12_02_rejection_sampling.html) |
| Envelope constant M | A constant such that the target density never exceeds M times the proposal density; the acceptance rate is 1/M. | [12_02](html/12_02_rejection_sampling.html) |
| Acceptance rate | The share of proposals that are kept; the number of proposals per accepted draw is geometric with mean 1/acceptance. | [12_02](html/12_02_rejection_sampling.html) |
| Unnormalised density | A function proportional to a density whose normalising constant is unknown; rejection sampling works with it, and the acceptance rate estimates the constant. | [12_02](html/12_02_rejection_sampling.html) |
| Marsaglia tail method | Sampling a normal conditional on exceeding a cut-off a by proposing a plus an exponential and accepting with probability exp(-(x - lambda)^2 / 2). | [12_02](html/12_02_rejection_sampling.html) |
| Curse of dimensionality (rejection) | The collapse of the acceptance rate as dimension grows because a box envelope is almost all corners. | [12_02](html/12_02_rejection_sampling.html) |
| Importance sampling | Estimating an expectation under a target density f by averaging h times the weight f/g over draws from an easier proposal density g. | [12_03](html/12_03_importance_sampling.html) |
| Importance weight | The ratio f(x)/g(x) of the target to the proposal density at a draw; it corrects for sampling from the wrong distribution. | [12_03](html/12_03_importance_sampling.html) |
| Self-normalised importance sampling | The weighted average of h divided by the sum of the weights; it needs the target only up to a constant and is biased by order 1/n. | [12_03](html/12_03_importance_sampling.html) |
| Effective sample size (ESS) | (sum of weights)^2 divided by the sum of squared weights: the number of equally weighted draws that would give the same variance. | [12_03](html/12_03_importance_sampling.html) |
| Optimal proposal (importance sampling) | The density proportional to \\\\\\\\|h\\\\\\\\| f, which minimises the variance of the importance-sampling estimator. | [12_03](html/12_03_importance_sampling.html) |
| Weight degeneracy | The collapse of importance sampling when a few draws carry almost all of the weight, typical in high dimensions or with thin-tailed proposals. | [12_03](html/12_03_importance_sampling.html) |
| Monte Carlo integration | Estimating an integral, written as an expectation E[h(X)], by the average of h over independent random draws. | [12_04](html/12_04_monte_carlo_integration.html) |
| Monte Carlo standard error | The standard deviation of the estimate, sigma / sqrt(n), estimated by the sample standard deviation divided by sqrt(n); it shrinks like n^(-1/2). | [12_04](html/12_04_monte_carlo_integration.html) |
| Hit-or-miss estimator | An area estimator that counts the fraction of random points falling inside the region; it has larger variance than a sample mean of the height. | [12_04](html/12_04_monte_carlo_integration.html) |
| Quasi-Monte Carlo | Integration with low-discrepancy points (Sobol, Halton) that fill the space evenly, with error about (log n)^d / n for smooth integrands. | [12_04](html/12_04_monte_carlo_integration.html) |
| Scrambled Sobol sequence | A randomised low-discrepancy sequence that gives unbiased estimates and allows the error to be estimated from independent scramblings. | [12_04](html/12_04_monte_carlo_integration.html) |
| Required sample size | The number of draws n = (1.96 sigma / epsilon)^2 needed for a 95 percent confidence half-width epsilon. | [12_04](html/12_04_monte_carlo_integration.html) |
| Variance reduction | Methods that estimate the same expectation with a smaller variance than plain Monte Carlo at the same cost. | [12_05](html/12_05_variance_reduction.html) |
| Antithetic variates | Pairing each draw U with its mirror 1 - U (or Z with -Z); for a monotone function the pair is negatively correlated and the average has lower variance. | [12_05](html/12_05_variance_reduction.html) |
| Control variate | A correlated quantity with known mean subtracted (with coefficient beta) from the estimator; the variance is multiplied by 1 - rho^2 at the optimal beta. | [12_05](html/12_05_variance_reduction.html) |
| Stratified sampling | Sampling each part of a partition in a fixed number of draws so that the between-strata variance disappears. | [12_05](html/12_05_variance_reduction.html) |
| Neyman allocation | Allocating the sample to strata in proportion to the stratum weight times its standard deviation, which minimises the variance. | [12_05](html/12_05_variance_reduction.html) |
| Common random numbers | Driving two simulated systems with the same random inputs so that their difference has lower variance. | [12_05](html/12_05_variance_reduction.html) |
| Alias method | A categorical sampler (Walker, Vose) that rearranges the probabilities into K equal columns of at most two outcomes, so each draw costs one uniform integer and one comparison. | [12_06](html/12_06_sampling_discrete_alias.html) |
| Inverse-CDF search (categorical) | Sampling a category by finding the first cumulative probability above a uniform number, costing a binary search per draw. | [12_06](html/12_06_sampling_discrete_alias.html) |
| Knuth's Poisson generator | Counting how many successive products of uniform numbers stay above exp(-lambda); it uses lambda + 1 uniforms on average and underflows for large lambda. | [12_06](html/12_06_sampling_discrete_alias.html) |
| Gumbel-max trick | Sampling from a softmax by adding independent Gumbel noise to the logits and taking the argmax. | [12_06](html/12_06_sampling_discrete_alias.html) |
| Gumbel top-k | Taking the k largest noisy logits to draw k distinct items with probabilities proportional to the weights of the items not yet chosen. | [12_06](html/12_06_sampling_discrete_alias.html) |
| Temperature sampling | Sampling from softmax(z / T): low T concentrates the mass on the largest logit, high T tends to uniform. | [12_06](html/12_06_sampling_discrete_alias.html) |
| Multinomial by conditional binomials | Generating category counts by drawing the first count as Binomial(n, p1) and splitting the remaining trials among the other categories. | [12_06](html/12_06_sampling_discrete_alias.html) |
| Metropolis-Hastings algorithm | A Markov-chain sampler that proposes a move and accepts it with probability min(1, pi(y) q(x\\\\|y) / (pi(x) q(y\\\\|x))); it needs the target only up to a constant. | [12_07](html/12_07_metropolis_hastings_diagnostics.html) |
| Random-walk Metropolis | Metropolis-Hastings with a symmetric proposal y = x + noise, so the acceptance probability is min(1, pi(y) / pi(x)). | [12_07](html/12_07_metropolis_hastings_diagnostics.html) |
| Detailed balance | The condition pi(x) P(x, y) = pi(y) P(y, x), which makes pi stationary for the chain. | [12_07](html/12_07_metropolis_hastings_diagnostics.html) |
| Hastings correction | The factor q(x\\\\|y) / q(y\\\\|x) in the acceptance ratio that compensates for an asymmetric proposal. | [12_07](html/12_07_metropolis_hastings_diagnostics.html) |
| Burn-in | The initial part of a Markov chain discarded because it still depends on the starting value. | [12_07](html/12_07_metropolis_hastings_diagnostics.html) |
| Autocorrelation time | tau = 1 + 2 sum of the autocorrelations: the number of correlated draws worth one independent draw. | [12_07](html/12_07_metropolis_hastings_diagnostics.html) |
| Effective sample size (MCMC) | n / tau: the number of independent draws with the same variance of the mean as the correlated chain. | [12_07](html/12_07_metropolis_hastings_diagnostics.html) |
| Gelman-Rubin R-hat | A diagnostic comparing between-chain and within-chain variance across chains from dispersed starts; values above about 1.01 signal non-convergence. | [12_07](html/12_07_metropolis_hastings_diagnostics.html) |
| Gibbs sampler | A Markov-chain sampler that redraws one variable (or block) at a time from its full conditional distribution given all the others; every update is accepted. | [12_08](html/12_08_gibbs_sampling.html) |
| Full conditional distribution | The distribution of one variable given the current values of all the others, proportional to the joint density as a function of that variable. | [12_08](html/12_08_gibbs_sampling.html) |
| Block Gibbs sampling | Gibbs sampling that redraws a group of variables jointly from their joint conditional; it cures slow mixing from strong correlation inside the block. | [12_08](html/12_08_gibbs_sampling.html) |
| Data augmentation | Adding latent variables (such as mixture labels or missing values) so that all full conditionals become easy to sample. | [12_08](html/12_08_gibbs_sampling.html) |
| Metropolis-within-Gibbs | A Gibbs sweep in which a conditional that cannot be sampled directly is replaced by a single Metropolis-Hastings step; stationarity is preserved. | [12_08](html/12_08_gibbs_sampling.html) |
| Ising model | A lattice of plus or minus one spins with probability proportional to exp(beta times the sum of neighbouring products); it has a phase transition at beta = 0.4407 in two dimensions. | [12_08](html/12_08_gibbs_sampling.html) |
| Hamiltonian Monte Carlo | An MCMC method that adds a momentum variable and simulates Hamiltonian dynamics with the gradient of the log density to propose distant moves that are accepted with high probability. | [12_09](html/12_09_hamiltonian_monte_carlo.html) |
| Leapfrog integrator | The reversible, volume-preserving scheme used by HMC: half step of momentum, full step of position, half step of momentum; its energy error is O(epsilon^2). | [12_09](html/12_09_hamiltonian_monte_carlo.html) |
| Momentum variable | An auxiliary Gaussian variable paired with each parameter so that the joint density exp(-H(q, p)) has the target as its marginal. | [12_09](html/12_09_hamiltonian_monte_carlo.html) |
| Hamiltonian | The total energy H(q, p) = U(q) + K(p), with potential U equal to minus the log target and kinetic energy K(p) = p'p / 2. | [12_09](html/12_09_hamiltonian_monte_carlo.html) |
| No-U-Turn sampler | An adaptive form of HMC (NUTS) that grows each trajectory until it starts to turn back, so the trajectory length need not be tuned. | [12_09](html/12_09_hamiltonian_monte_carlo.html) |
| Mass matrix | The covariance of the momentum in HMC; setting it to the inverse posterior covariance rescales the problem and removes the damage of correlation and unequal scales. | [12_09](html/12_09_hamiltonian_monte_carlo.html) |
| Sequential Monte Carlo | A family of methods that move a population of weighted particles through a sequence of distributions (time steps or temperatures), using importance weights, resampling and moves. | [12_10](html/12_10_sequential_monte_carlo.html) |
| Particle filter | SMC for state-space models: particles are propagated through the model, weighted by the new observation and resampled, giving samples from the filtering distribution and a likelihood estimate. | [12_10](html/12_10_sequential_monte_carlo.html) |
| Bootstrap particle filter | The simplest particle filter, which proposes particles from the transition density so the weight is just the observation density. | [12_10](html/12_10_sequential_monte_carlo.html) |
| Resampling | Drawing a new equally weighted particle set from the weighted one so that particles with small weights are dropped and those with large weights are copied. | [12_10](html/12_10_sequential_monte_carlo.html) |
| Systematic resampling | A low-variance resampling scheme that uses one uniform draw and N evenly spaced points against the cumulative weights. | [12_10](html/12_10_sequential_monte_carlo.html) |
| Particle weight degeneracy | The collapse of the importance weights onto a few particles, shown by a small effective sample size. | [12_10](html/12_10_sequential_monte_carlo.html) |
| Tempered SMC sampler | An SMC sampler that moves particles through densities proportional to pi0^(1-b) f^b for b from 0 to 1, with reweighting, resampling and MCMC moves; it also estimates the normalising constant. | [12_10](html/12_10_sequential_monte_carlo.html) |
