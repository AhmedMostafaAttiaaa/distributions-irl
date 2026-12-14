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
