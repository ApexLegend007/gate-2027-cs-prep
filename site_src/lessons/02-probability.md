<!-- short: Probability -->
<!-- subject: Engineering Mathematics -->
<!-- subjectslug: maths -->
<!-- weight: about 2.8 marks per paper, in 7 of 8 past papers -->
# Probability: conditional probability, Bayes and expectation

**Why it matters:** probability and statistics questions appeared in 7 of the 8 papers from 2022 to 2026. The syllabus names random variables, the uniform, normal, exponential, Poisson and binomial distributions, mean, median, mode, standard deviation, conditional probability and Bayes' theorem.

## 1. Counting outcomes
For equally likely outcomes: P(event) = (favourable outcomes) / (all outcomes). Always write the sample space first. Two dice have 36 outcomes, not 21.

## 2. Conditional probability
P(A | B) = P(A and B) / P(B). Shrink the sample space to B, then count.

**Example.** Roll two dice. Given that the first die is even, what is P(sum = 8)?
The first die is even in 18 outcomes. Among these, the sum is 8 for (2,6), (4,4), (6,2): 3 outcomes. So P = 3/18 = **1/6**.

## 3. Bayes' theorem
P(A | B) = P(B | A) × P(A) / P(B), where P(B) = Σ P(B | Aᵢ) P(Aᵢ) over a partition Aᵢ.

**Example.** 1% of items are defective. A test flags 90% of defective items and wrongly flags 5% of good items. An item is flagged. P(defective)?
- P(flag and defective) = 0.01 × 0.90 = 0.009
- P(flag and good) = 0.99 × 0.05 = 0.0495
- P(defective | flag) = 0.009 / (0.009 + 0.0495) = 2/13 ≈ **0.154**

Most people expect a number near 0.9; the small base rate pulls it down. This pattern is very common.

## 4. Expectation and variance
- E[X] = Σ x · P(X = x). Expectation is linear: E[X + Y] = E[X] + E[Y] even when X and Y are dependent.
- Var(X) = E[X²] − (E[X])². Var(aX + b) = a² Var(X).
- Fair die: E = 3.5, Var = 35/12. Sum of two dice: E = 7.

## 5. Binomial in one line
n independent trials, success probability p: P(X = k) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ, with mean np and variance np(1 − p).
**Example.** Exactly 2 heads in 5 fair tosses: C(5,2)/2⁵ = 10/32 = **5/16**.

## 6. Traps
- Mixing up P(A | B) and P(B | A).
- Treating dependent events as independent (without replacement changes the probabilities).
- For a continuous density, probabilities are **areas**; check the density integrates to 1 first.
- Forgetting that "at least one" is usually 1 − P(none).

## 7. Practice
1. A bag has 3 red and 2 blue balls. Two are drawn without replacement. P(both red)?
2. Two fair dice are rolled. Expected value of the sum?
3. A fair coin is tossed 5 times. P(exactly 2 heads)?

<details markdown="1"><summary>Answers</summary>

1. 3/5 × 2/4 = **3/10**.
2. 3.5 + 3.5 = **7** (linearity).
3. C(5,2)/32 = **5/16**.
</details>
