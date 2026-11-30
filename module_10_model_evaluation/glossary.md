# Module 10 glossary

| Term | Definition | Lesson |
|---|---|---|
| Confusion matrix | The 2 x 2 table of true positives, false positives, true negatives and false negatives that results from applying a threshold to a classifier's scores. | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| Decision threshold | The score above which a case is predicted positive; moving it trades false alarms against misses. | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| Sensitivity (recall, true positive rate) | The share of actual positives that are flagged, TP / (TP + FN) = P(S > t \\\\\\\\| positive). | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| Specificity | The share of actual negatives that are correctly passed, TN / (TN + FP) = 1 - false positive rate. | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| False positive rate | The share of actual negatives that are flagged, FP / (FP + TN) = P(S > t \\\\\\\\| negative). | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| Precision (positive predictive value) | The share of flagged cases that are truly positive, TP / (TP + FP); it depends on the prevalence. | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| Prevalence (base rate) | The share of positive cases in the population being scored; it changes precision and accuracy but not recall or the false positive rate. | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| Separability d-prime | The distance between the mean scores of positives and negatives in units of their standard deviation; larger values mean less overlap. | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| Wilson interval | A confidence interval for a proportion that keeps good coverage near 0 and 1 and for small samples, preferred to the Wald interval. | [10_01](html/10_01_confusion_matrix_from_distributions.html) |
| F1 score | The harmonic mean of precision and recall, 2TP / (2TP + FP + FN); it ignores true negatives. | [10_02](html/10_02_classification_metrics.html) |
| F-beta score | A generalisation of F1 in which recall is weighted beta times as much as precision. | [10_02](html/10_02_classification_metrics.html) |
| Matthews correlation coefficient (MCC) | The correlation between predicted and true binary labels; it uses all four cells and is zero for any constant or random classifier. | [10_02](html/10_02_classification_metrics.html) |
| Cohen's kappa | Agreement between prediction and truth beyond what chance would give, (p_o - p_e) / (1 - p_e). | [10_02](html/10_02_classification_metrics.html) |
| Balanced accuracy | The average of recall and specificity; unaffected by the prevalence. | [10_02](html/10_02_classification_metrics.html) |
| Youden's J (informedness) | Recall plus specificity minus one, equal to TPR - FPR; zero for a random classifier. | [10_02](html/10_02_classification_metrics.html) |
| Markedness | Precision plus negative predictive value minus one; MCC is the geometric mean of markedness and Youden's J. | [10_02](html/10_02_classification_metrics.html) |
| ROC curve | The plot of true positive rate against false positive rate over all decision thresholds of a scorer. | [10_03](html/10_03_roc_auc_pr_curves.html) |
| AUC (area under the ROC curve) | The probability that a randomly chosen positive scores higher than a randomly chosen negative; 0.5 is chance, 1 is perfect ranking. | [10_03](html/10_03_roc_auc_pr_curves.html) |
| Gini coefficient | 2 x AUC - 1; the credit-scoring name for the same ranking quality. | [10_03](html/10_03_roc_auc_pr_curves.html) |
| KS statistic | The maximum gap between the score distributions of the two classes, equal to the maximum of TPR - FPR. | [10_03](html/10_03_roc_auc_pr_curves.html) |
| Precision-recall curve | Precision plotted against recall over all thresholds; unlike the ROC curve it depends on the prevalence. | [10_03](html/10_03_roc_auc_pr_curves.html) |
| Average precision | The step-wise area under the precision-recall curve; its chance level equals the prevalence. | [10_03](html/10_03_roc_auc_pr_curves.html) |
| Partial AUC | The area under the ROC curve up to a small false positive rate, used when only strict thresholds are affordable. | [10_03](html/10_03_roc_auc_pr_curves.html) |
| Mann-Whitney U statistic | The count of (positive, negative) pairs in which the positive scores higher; U / (n1 n0) is the AUC. | [10_03](html/10_03_roc_auc_pr_curves.html) |
| Expected cost of a threshold | c_FP (1 - pi) FPR + c_FN pi (1 - TPR): the average cost per case of the decisions a threshold produces. | [10_04](html/10_04_thresholds_and_costs.html) |
| Cost ratio | The cost of a missed positive divided by the cost of a false alarm; only the ratio matters for the optimal threshold. | [10_04](html/10_04_thresholds_and_costs.html) |
| Cost-optimal threshold | Flag a case when its posterior probability exceeds c_FP / (c_FP + c_FN), or when its likelihood ratio exceeds c_FP (1 - pi) / (c_FN pi). | [10_04](html/10_04_thresholds_and_costs.html) |
| Iso-cost line | A line of slope c_FP (1 - pi) / (c_FN pi) in ROC space; the best operating point is where it touches the ROC curve. | [10_04](html/10_04_thresholds_and_costs.html) |
| Capacity constraint | A limit on the number of alerts that can be handled; the rule is to flag the K highest scores. | [10_04](html/10_04_thresholds_and_costs.html) |
| Marginal precision | The probability that the last (K-th) alert is a true positive; it should equal the break-even cost ratio at the best K. | [10_04](html/10_04_thresholds_and_costs.html) |
| Neyman-Pearson rule | Choose the most sensitive threshold whose false positive rate stays below a fixed budget alpha. | [10_04](html/10_04_thresholds_and_costs.html) |
| Regret of a threshold | The extra expected cost of a threshold compared with the best one for the current prevalence and costs. | [10_04](html/10_04_thresholds_and_costs.html) |
| Base-rate fallacy | Judging how likely a hypothesis is from a test result while ignoring how common the condition is (the prior). | [10_05](html/10_05_base_rate_fallacy.html) |
| Positive likelihood ratio | TPR / FPR: the factor by which a positive result multiplies the odds of the condition. | [10_05](html/10_05_base_rate_fallacy.html) |
| Negative likelihood ratio | (1 - TPR) / (1 - FPR): the factor by which a negative result multiplies the odds of the condition. | [10_05](html/10_05_base_rate_fallacy.html) |
| Natural frequencies | Counts of people in each cell of the confusion matrix for a concrete population, used to make Bayes' rule intuitive. | [10_05](html/10_05_base_rate_fallacy.html) |
| Prosecutor's fallacy | Confusing P(evidence \\\\| innocent) with P(innocent \\\\| evidence); the second depends on the prior. | [10_05](html/10_05_base_rate_fallacy.html) |
| False discovery rate (FDR) | The share of positive findings that are false: alpha (1 - pi) / (alpha (1 - pi) + power pi). | [10_05](html/10_05_base_rate_fallacy.html) |
| Conditional independence of tests | The condition under which likelihood ratios of repeated tests multiply: given the true state, the errors of the tests are independent. | [10_05](html/10_05_base_rate_fallacy.html) |
| Number needed to screen | Positive screens that must be followed up per true case found, equal to 1 / PPV. | [10_05](html/10_05_base_rate_fallacy.html) |
| Calibration | A probabilistic forecaster is calibrated if, among cases given probability p, a share p are positive. | [10_06](html/10_06_calibration.html) |
| Reliability diagram | A plot of mean forecast against observed frequency in bins of the forecast; calibrated models lie on the diagonal. | [10_06](html/10_06_calibration.html) |
| Expected calibration error (ECE) | The bin-weighted average gap between the observed frequency and the mean forecast; noisy and biased upward on small samples. | [10_06](html/10_06_calibration.html) |
| Brier score | The mean squared difference between the forecast probability and the 0/1 outcome; a proper scoring rule. | [10_06](html/10_06_calibration.html) |
| Log loss | The negative mean log-likelihood of the outcomes under the forecast probabilities (cross-entropy); a proper scoring rule that punishes confident errors. | [10_06](html/10_06_calibration.html) |
| Proper scoring rule | A score whose expected value is optimised only by reporting the true probability. | [10_06](html/10_06_calibration.html) |
| Murphy decomposition | Brier score = reliability - resolution + uncertainty. | [10_06](html/10_06_calibration.html) |
| Temperature scaling | Recalibration of a classifier by dividing its logits by one fitted constant T; it does not change the ranking. | [10_06](html/10_06_calibration.html) |
| Platt scaling | Recalibration by logistic regression of the outcome on the model's score, sigma(a z + b). | [10_06](html/10_06_calibration.html) |
| Isotonic regression | A non-parametric monotone recalibration fitted by the pool-adjacent-violators algorithm. | [10_06](html/10_06_calibration.html) |
| Multiclass confusion matrix | The K by K table of counts of each true class (rows) predicted as each class (columns). | [10_07](html/10_07_multiclass_confusion_matrix.html) |
| Macro average | The unweighted mean of a per-class metric, giving every class the same weight. | [10_07](html/10_07_multiclass_confusion_matrix.html) |
| Weighted average | The mean of a per-class metric weighted by the number of true cases of each class. | [10_07](html/10_07_multiclass_confusion_matrix.html) |
| Micro average | A metric computed from the pooled one-vs-rest counts; for single-label classification it equals accuracy. | [10_07](html/10_07_multiclass_confusion_matrix.html) |
| Multiclass MCC | The correlation between one-hot encoded truth and prediction; 1 for perfect and about 0 for unrelated predictions. | [10_07](html/10_07_multiclass_confusion_matrix.html) |
| Cost matrix | A table giving the cost of predicting class j when the truth is class i, used to choose the label with the smallest expected cost. | [10_07](html/10_07_multiclass_confusion_matrix.html) |
| Residual | The observed value minus the value fitted by the model. | [10_08](html/10_08_regression_residual_diagnostics.html) |
| RMSE and MAE | The root mean squared and the mean absolute error; the first is sensitive to large errors and suits the mean, the second suits the median. | [10_08](html/10_08_regression_residual_diagnostics.html) |
| Heteroscedasticity | Error variance that changes with the inputs or the fitted value. | [10_08](html/10_08_regression_residual_diagnostics.html) |
| Q-Q plot | A plot of sample quantiles against reference quantiles; points off the line show a different distribution shape. | [10_08](html/10_08_regression_residual_diagnostics.html) |
| Leverage | The diagonal of the hat matrix: how strongly an observation's inputs pull the fit towards it. | [10_08](html/10_08_regression_residual_diagnostics.html) |
| Cook's distance | A measure of how much the fitted values change when one observation is removed. | [10_08](html/10_08_regression_residual_diagnostics.html) |
| Durbin-Watson statistic | A test statistic for first-order autocorrelation of residuals, about 2(1 - rho); 2 means none. | [10_08](html/10_08_regression_residual_diagnostics.html) |
| Prediction interval | A range that should contain a new observation with a stated probability. | [10_08](html/10_08_regression_residual_diagnostics.html) |
