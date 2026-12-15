# Module 13 glossary

| Term | Definition | Lesson |
|---|---|---|
| Control and treatment | The control is the current version used as the baseline; the treatment is the changed version being tested. | [13_01](html/13_01_ab_test_end_to_end.html) |
| Sample size per arm (two proportions) | The number of visitors each page needs so that a two-sided test of two proportions reaches the chosen power for a given baseline and lift. | [13_01](html/13_01_ab_test_end_to_end.html) |
| Sample-ratio mismatch | A traffic split that differs from the planned ratio by more than chance allows (a chi-square check on visitor counts); it signals a broken randomisation or tracking and invalidates the result. | [13_01](html/13_01_ab_test_end_to_end.html) |
| Group-sequential design | A test with planned interim looks and stricter boundaries so that the overall false-positive rate stays at alpha while allowing early stopping. | [13_01](html/13_01_ab_test_end_to_end.html) |
| Pocock boundary | A group-sequential rule that uses the same critical z value at every look (2.413 for five looks at alpha 0.05). | [13_01](html/13_01_ab_test_end_to_end.html) |
| O'Brien-Fleming boundary | A group-sequential rule with critical value c times the square root of K over k: very strict early and close to the usual value at the final look. | [13_01](html/13_01_ab_test_end_to_end.html) |
| Novelty effect | A temporary change in behaviour caused by the newness of a change, which can fade after the test and make the measured lift too large. | [13_01](html/13_01_ab_test_end_to_end.html) |
| Experiment pipeline (design, check, analyse, decide) | The four ordered stages of a sound experiment: plan sample size and power, check the traffic split and tracking, analyse with an interval and a posterior, and decide with expected loss and cost. | [13_01](html/13_01_ab_test_end_to_end.html) |
| Naive Bayes classifier | A classifier that applies Bayes' rule with the assumption that features are independent given the class, so the score is a prior plus a sum of per-feature evidence. | [13_02](html/13_02_spam_classifier_naive_bayes.html) |
| Word evidence (log-likelihood ratio) | For a word w, log(theta_spam,w / theta_ham,w); positive values push a message toward spam and are added once per occurrence. | [13_02](html/13_02_spam_classifier_naive_bayes.html) |
| Expected calibration error | The weighted average gap between predicted probability and observed frequency across probability bins. | [13_02](html/13_02_spam_classifier_naive_bayes.html) |
| Word burstiness | The tendency of a word that appears once in a document to appear again; it breaks the independence assumption and makes naive Bayes overconfident. | [13_02](html/13_02_spam_classifier_naive_bayes.html) |
| Spam-share (prior) shift | A change in the share of spam in production relative to training; TPR and FPR stay the same but the precision of a flag changes, so the prior or threshold must be updated. | [13_02](html/13_02_spam_classifier_naive_bayes.html) |
