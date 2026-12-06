# Module 12 glossary

| Term | Definition | Lesson |
|---|---|---|
| Inverse-transform sampling | Generating a draw from a distribution by applying the inverse of its CDF to a uniform random number. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Probability integral transform | The fact that F(X) is uniform on (0, 1) when X has the continuous CDF F. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Box-Muller transform | A method that turns two independent uniforms into two independent standard normals using polar coordinates: R = sqrt(-2 ln U1), angle = 2 pi U2. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Marsaglia polar method | A rejection variant of Box-Muller that avoids sine and cosine by sampling a point in the unit disk; it accepts a share pi/4 of candidates. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Truncated sampling by inverse transform | Sampling X conditional on a range (a, b) by restricting the uniform to the interval from F(a) to F(b) before inverting. | [12_01](html/12_01_inverse_transform_box_muller.html) |
| Discrete inverse transform | Sampling a category by finding the first cumulative probability that exceeds a uniform number, usually with a binary search. | [12_01](html/12_01_inverse_transform_box_muller.html) |
