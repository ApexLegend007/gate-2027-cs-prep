<!-- short: Calculus -->
<!-- subject: Engineering Mathematics (Calculus) -->
<!-- subjectslug: maths -->
<!-- weight: about 1.6 marks per paper, in all 8 past papers -->
# Calculus: limits, continuity, maxima and minima, integration

**Why it matters:** calculus appeared in all 8 papers (2022–2026). The syllabus lists "limits, continuity and differentiability, maxima and minima, mean value theorem, integration".

## 1. Limits
- Standard limits: lim (x→0) sin x / x = 1, lim (x→0) (eˣ − 1)/x = 1, lim (n→∞) (1 + 1/n)ⁿ = e.
- For a 0/0 form, factor or use **L'Hôpital's rule** (differentiate top and bottom).
- **Example.** lim (x→2) (x³ − 8)/(x² − 4). Factor: (x − 2)(x² + 2x + 4) / ((x − 2)(x + 2)) = (x² + 2x + 4)/(x + 2) → 12/4 = **3**. (Numerically the quotient is 3.00075 at x = 2.001 and 2.99925 at x = 1.999.)
- If the left and right limits differ, the limit does not exist.

## 2. Continuity and differentiability
- f is continuous at a if lim f(x) = f(a). **Differentiable ⇒ continuous**, but not the other way round: |x| is continuous at 0 and not differentiable there (a sharp corner).
- A polynomial is differentiable everywhere. A function defined in pieces must match in value (continuity) and in slope (differentiability) at the join.

## 3. Maxima and minima
Find the critical points (f′(x) = 0), then use f″: f″ < 0 is a local maximum, f″ > 0 a local minimum.
**Example.** f(x) = x³ − 3x. f′ = 3x² − 3 = 0 gives x = ±1. f″ = 6x: at x = −1 it is negative (local **max**, f(−1) = **2**); at x = 1 it is positive (local **min**, f(1) = **−2**). A cubic has no global max or min on all of ℝ. On a closed interval, also check the end points.

## 4. Mean value theorem
If f is continuous on [a, b] and differentiable on (a, b), there is a c with f′(c) = (f(b) − f(a)) / (b − a). For f(x) = x² on [1, 3] the slope is (9 − 1)/2 = 4, and f′(c) = 2c = 4 gives **c = 2**.

## 5. Integration
- **By parts:** ∫u dv = uv − ∫v du. **Example:** ∫₀¹ x eˣ dx = [x eˣ − eˣ]₀¹ = (e − e) − (0 − 1) = **1**. (A numerical integration agrees.)
- ∫₀^π sin x dx = [−cos x]₀^π = **2**.
- **Symmetry:** ∫ from −a to a of an **odd** function is 0, and of an **even** function is twice the integral from 0 to a.
- Differentiating an integral: d/dx ∫ₐˣ f(t) dt = f(x).
- Useful series: eˣ = 1 + x + x²/2 + x³/6 + …; ln(1 + x) = x − x²/2 + x³/3 − … for |x| < 1.

## 6. Traps
- Cancelling a factor that is zero at the limit point before simplifying correctly.
- Forgetting to check end points when the question asks for the maximum on a closed interval.
- Using the second-derivative test when f″ = 0 (it is inconclusive).
- Forgetting the limits of integration when substituting.

## 7. Practice
1. lim (x→0) (sin 3x)/x?
2. Find the minimum value of f(x) = x² − 4x + 7.
3. ∫₀² x dx?

<details markdown="1"><summary>Answers</summary>

1. sin 3x / x = 3 · (sin 3x)/(3x) → **3**.
2. f′ = 2x − 4 = 0 gives x = 2, and f(2) = 4 − 8 + 7 = **3**.
3. [x²/2]₀² = **2**.
</details>
