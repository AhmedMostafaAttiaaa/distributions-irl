# Module 11 glossary

| Term | Definition | Lesson |
|---|---|---|
| Exploratory data analysis (EDA) | Looking at data with plots and summaries to learn its shape, problems and structure before modelling. | [11_01](html/11_01_eda_distributions.html) |
| Bin width rules | Formulas such as Sturges, Scott and Freedman-Diaconis that choose the number or width of histogram bins. | [11_01](html/11_01_eda_distributions.html) |
| DKW band | A confidence band of half-width sqrt(ln(2/alpha)/(2n)) that contains the whole true CDF around the empirical CDF. | [11_01](html/11_01_eda_distributions.html) |
| Violin plot | A mirrored kernel density estimate drawn for each group, showing shape and modes. | [11_01](html/11_01_eda_distributions.html) |
| Box-plot fences | The limits 1.5 interquartile ranges beyond the quartiles; points outside are drawn individually. | [11_01](html/11_01_eda_distributions.html) |
| Robust statistic | A summary such as the median or IQR that changes little when a few observations are extreme. | [11_01](html/11_01_eda_distributions.html) |
| Akaike information criterion (AIC) | 2k minus twice the maximised log-likelihood; lower is better for prediction. | [11_02](html/11_02_fitting_distributions.html) |
| Bayesian information criterion (BIC) | k ln n minus twice the maximised log-likelihood; penalises parameters more as the sample grows. | [11_02](html/11_02_fitting_distributions.html) |
| Akaike weights | AIC differences turned into relative support that sums to one over the candidate models. | [11_02](html/11_02_fitting_distributions.html) |
| Kolmogorov-Smirnov statistic | The largest gap between the empirical CDF and a model CDF. | [11_02](html/11_02_fitting_distributions.html) |
| Parametric bootstrap goodness-of-fit test | A p-value obtained by simulating from the fitted model, refitting each sample and comparing the test statistics. | [11_02](html/11_02_fitting_distributions.html) |
| Lilliefors problem | Classical KS p-values are too large when the parameters were estimated from the same data. | [11_02](html/11_02_fitting_distributions.html) |
| Box-Cox transformation | A family of power transformations of positive data, (y^lambda - 1)/lambda, equal to ln y at lambda 0. | [11_03](html/11_03_transformations.html) |
| Yeo-Johnson transformation | A power transformation like Box-Cox that also handles zeros and negative values. | [11_03](html/11_03_transformations.html) |
| Profile likelihood | The likelihood maximised over the other parameters, viewed as a function of one parameter. | [11_03](html/11_03_transformations.html) |
| Jacobian term | The derivative factor that appears in a density or likelihood when a variable is transformed. | [11_03](html/11_03_transformations.html) |
| Back-transformation bias | The error from applying the inverse transformation to a mean on the transformed scale, which does not give the mean. | [11_03](html/11_03_transformations.html) |
| Smearing estimator | Duan's estimate of the mean on the original scale: average the back-transformed fitted value plus each residual. | [11_03](html/11_03_transformations.html) |
| Variance-stabilising transformation | A transformation that makes the variance roughly constant across different means, such as the square root for counts. | [11_03](html/11_03_transformations.html) |
| Outlier | An observation that does not belong to the process being modelled, such as a typo or a bot order. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Heavy tail | A distribution whose upper tail decays like a power, so that extreme values keep occurring and can dominate sums. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Masking | An outlier inflating the mean and SD so much that z-score rules fail to flag it. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Median absolute deviation (MAD) | The median of absolute deviations from the median; scaled by 1.4826 it estimates the standard deviation robustly. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Modified z-score | 0.6745 times the deviation from the median divided by the MAD; values above 3.5 are flagged. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Hill estimator | An estimator of the tail index of a power law from the largest k order statistics. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Winsorised mean | A mean after clamping the lowest and highest shares of the data to the quantile limits. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Huber M-estimator | A location estimator that treats small deviations like the mean and large ones like the median, with 95% efficiency at the normal. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Breakdown point | The largest share of contaminated data an estimator can tolerate before it can be moved arbitrarily; 50% for the median. | [11_04](html/11_04_outliers_heavy_tails.html) |
| Data drift | A change in the distribution of a model's inputs, outputs or labels between a reference period and the current period. | [11_05](html/11_05_data_drift.html) |
| Covariate shift | A change in the input distribution P(x) while the relationship P(y given x) stays the same. | [11_05](html/11_05_data_drift.html) |
| Concept shift | A change in the relationship between inputs and target, P(y given x). | [11_05](html/11_05_data_drift.html) |
| Population Stability Index (PSI) | The sum over bins of (current share - reference share) times the log of their ratio; a symmetrised KL divergence of binned distributions. | [11_05](html/11_05_data_drift.html) |
| Two-sample KS test | A test comparing two samples through the largest gap between their empirical CDFs. | [11_05](html/11_05_data_drift.html) |
| Domain classifier | A model trained to tell reference rows from current rows; an AUC above 0.5 signals drift and its coefficients show where. | [11_05](html/11_05_data_drift.html) |
| Importance weight | The ratio of current to reference density, used to re-weight reference data so it resembles the current population. | [11_05](html/11_05_data_drift.html) |
| Jeffreys divergence | The sum of the two KL divergences between a pair of distributions, KL(p\\\\\|\\\\\|q) + KL(q\\\\\|\\\\\|p). | [11_05](html/11_05_data_drift.html) |
| Class imbalance | A situation where one class, usually the one of interest, is much rarer than the other. | [11_06](html/11_06_class_imbalance.html) |
| Undersampling | Training on all positives and only a random share of the negatives. | [11_06](html/11_06_class_imbalance.html) |
| Oversampling | Repeating positive cases in the training set to increase their weight. | [11_06](html/11_06_class_imbalance.html) |
| SMOTE | Synthetic minority oversampling: new positive cases created by interpolating between a positive case and one of its nearest positive neighbours. | [11_06](html/11_06_class_imbalance.html) |
| Class weights | Factors in the loss that make errors on one class count more, equivalent to repeating its cases. | [11_06](html/11_06_class_imbalance.html) |
| Prior correction | Adjusting the logit of a model's output by the log ratio of true to training odds so that probabilities match the deployment prevalence. | [11_06](html/11_06_class_imbalance.html) |
| Average precision (rare events) | The area under the precision-recall curve; its chance level is the prevalence, so it is more informative than AUC for rare classes. | [11_06](html/11_06_class_imbalance.html) |
| Survival function | S(t) = P(T > t), the probability that the event has not happened by time t. | [11_07](html/11_07_survival_analysis.html) |
| Hazard function | The instantaneous event rate at time t among those still at risk, f(t)/S(t). | [11_07](html/11_07_survival_analysis.html) |
| Right censoring | An observation where the event had not yet happened when follow-up ended, so only a lower bound on the lifetime is known. | [11_07](html/11_07_survival_analysis.html) |
| Kaplan-Meier estimator | The product over event times of (1 - events/at risk): a non-parametric estimate of the survival curve that uses censored subjects correctly. | [11_07](html/11_07_survival_analysis.html) |
| Greenwood's formula | The variance estimate of the Kaplan-Meier curve: S^2 times the sum of d/(n(n-d)). | [11_07](html/11_07_survival_analysis.html) |
| Restricted mean survival time | The area under the survival curve up to a chosen horizon: the average time lived within that horizon. | [11_07](html/11_07_survival_analysis.html) |
| Log-rank test | A test comparing survival curves by summing observed minus expected events in one group over all event times. | [11_07](html/11_07_survival_analysis.html) |
| Hazard ratio | The ratio of the hazards of two groups; constant over time under proportional hazards. | [11_07](html/11_07_survival_analysis.html) |
| Utilisation | The share of time the servers are busy, arrival rate divided by total service capacity; the queue is stable only below 1. | [11_08](html/11_08_queueing.html) |
| Little's law | In a stable system the average number of customers equals the arrival rate times the average time each spends in the system, L = lambda W. | [11_08](html/11_08_queueing.html) |
| M/M/1 queue | A single server with Poisson arrivals and exponential service times; the number in the system is geometric with parameter equal to the utilisation. | [11_08](html/11_08_queueing.html) |
| Erlang C formula | The probability that an arriving customer finds all c servers busy in an M/M/c queue with offered load a. | [11_08](html/11_08_queueing.html) |
| Offered load | Arrival rate times mean service time, measured in erlangs: the average number of busy servers needed. | [11_08](html/11_08_queueing.html) |
| Pollaczek-Khinchine formula | The mean wait of an M/G/1 queue: the M/M/1 wait multiplied by (1 + cs^2)/2, where cs^2 is the squared coefficient of variation of the service time. | [11_08](html/11_08_queueing.html) |
| Pooling | Serving all customers from one shared queue instead of several separate ones, which shortens waits at the same utilisation. | [11_08](html/11_08_queueing.html) |
| Lindley recursion | The relation W(n+1) = max(0, W(n) + S(n) - A(n+1)) that gives each customer's wait from the previous one. | [11_08](html/11_08_queueing.html) |
| Synthetic data | Artificially generated data meant to stand in for real data when the real data cannot be shared or does not yet exist. | [11_09](html/11_09_synthetic_data_generation.html) |
| Inverse-CDF sampling | Generating data from a distribution by applying its inverse CDF to uniform random numbers. | [11_09](html/11_09_synthetic_data_generation.html) |
| Gaussian copula | A joint distribution built by correlating normal variables and mapping them to any chosen margins, preserving rank correlations but not tail dependence. | [11_09](html/11_09_synthetic_data_generation.html) |
| Train on synthetic, test on real (TSTR) | Measuring the usefulness of synthetic data by the performance on real data of a model trained on it. | [11_09](html/11_09_synthetic_data_generation.html) |
| Distance to closest record (DCR) | The distance from a synthetic row to the nearest real row; values near zero indicate copying. | [11_09](html/11_09_synthetic_data_generation.html) |
| Membership inference | An attack that guesses whether a record was in the training data, here from its closeness to the synthetic data. | [11_09](html/11_09_synthetic_data_generation.html) |
| Peeking | Testing repeatedly while data accumulate and stopping at the first significant result, which inflates the false-positive rate. | [11_09](html/11_09_synthetic_data_generation.html) |
