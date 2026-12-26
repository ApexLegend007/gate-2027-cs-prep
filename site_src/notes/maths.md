# Notes: Engineering Mathematics

The official pattern gives Engineering Mathematics 13 nominal marks; counting discrete maths with it, my tagging of the real papers gives more (see the syllabus page). Follow the official order: discrete mathematics, linear algebra, calculus, probability and statistics.

## Propositional and first-order logic
{{stat Maths|Logic}} {{lesson discrete-math}}
### Foundation
- **Connectives:** ¬, ∧, ∨, →, ↔. p → q is false only when p is true and q is false; it equals ¬p ∨ q.
- **Equivalences:** De Morgan (¬(p ∧ q) = ¬p ∨ ¬q), contrapositive (p → q ≡ ¬q → ¬p), distribution. The converse q → p is **not** equivalent.
- **Tautology, contradiction, satisfiable:** always true, always false, true for some assignment.
- **Quantifiers:** ∀ (for all), ∃ (there exists); ¬∀x P ≡ ∃x ¬P and ¬∃x P ≡ ∀x ¬P.
### Advancing
- **Order of mixed quantifiers matters:** ∀x ∃y (y > x) differs from ∃y ∀x (y > x).
- **Translating English:** "every student who studies passes" is ∀x (Student(x) ∧ Studies(x) → Passes(x)); an ∧ directly under ∀ (instead of →) is the classic mistake.
- **Normal forms and satisfiability:** every formula has a CNF and a DNF; checking satisfiability of CNF is NP-complete (3-SAT), checking a DNF for satisfiability is easy.
- **Validity and entailment:** a formula is valid iff its negation is unsatisfiable; use truth tables for few variables and equivalences for many.

## Sets, relations, functions, partial orders and lattices
{{stat Maths|Sets, relations, functions, groups, lattices}} {{lesson discrete-math}}
### Foundation
- **Sets:** union, intersection, complement, power set (size 2ⁿ), Cartesian product (size |A||B|), inclusion–exclusion |A ∪ B| = |A| + |B| − |A ∩ B|.
- **Relations:** reflexive, symmetric, antisymmetric, transitive. An **equivalence relation** is reflexive, symmetric and transitive and partitions the set. A **partial order** is reflexive, antisymmetric and transitive.
- **Functions:** one-to-one (injective), onto (surjective), bijective; composition; inverse exists iff bijective.
- **Counting on an n-element set:** relations 2^(n²), reflexive 2^(n²−n), symmetric 2^(n(n+1)/2), functions A→B |B|^|A|, injective P(|B|, |A|).
### Advancing
- **Equivalence relations on n elements = set partitions** (Bell numbers 1, 2, 5, 15, 52).
- **Onto functions** from m to n elements: inclusion–exclusion, Σ (−1)ᵏ C(n,k)(n − k)ᵐ (for 4 → 3 this gives 36).
- **Hasse diagrams:** draw only covering pairs; identify minimal/maximal and least/greatest elements. A chain is totally ordered.
- **Closures:** the transitive closure adds pairs to make the relation transitive (Warshall's algorithm); the number of relations that are both symmetric and antisymmetric is 2ⁿ (only diagonal pairs).
- **Pigeonhole principle:** n + 1 objects in n boxes means some box holds two.

## Lattices, monoids and groups
{{stat Maths|Sets, relations, functions, groups, lattices}} {{lesson discrete-math}}
### Foundation
- **Lattice:** a poset in which every pair has a least upper bound (join) and a greatest lower bound (meet). Divisors of n under divisibility (join = lcm, meet = gcd) form a lattice.
- **Monoid:** closed, associative operation with an identity. **Group:** a monoid where every element has an inverse. **Abelian:** also commutative.
- **Order of a group** is its number of elements; **Lagrange:** the order of a subgroup divides the group's order.
### Advancing
- **Bounded and complemented lattices;** a Boolean lattice is distributive and complemented, and has 2ⁿ elements.
- **Cyclic groups:** Zₙ has φ(n) generators and exactly one subgroup for each divisor of n.
- **Properties from axioms:** the identity and inverses are unique; (ab)⁻¹ = b⁻¹a⁻¹; a group where x² = e for every x is abelian.
- **Groups of prime order are cyclic;** a group of order 4 is either Z₄ or the Klein four-group.

## Graphs: connectivity, matching, colouring
{{stat Maths|Graph theory}} {{lesson graph-theory}}
### Foundation
- **Basics:** degree, handshake lemma (sum of degrees = 2E), paths, cycles, connected components, trees (n − 1 edges, connected, acyclic).
- **Special graphs:** complete graph Kₙ (n(n−1)/2 edges), bipartite graphs (no odd cycle), complete bipartite K_{m,n}.
- **Colouring:** chromatic number χ; Kₙ needs n, odd cycles need 3, bipartite graphs need 2.
- **Matching:** a set of edges with no common vertex.
### Advancing
- **Planarity:** for simple planar graphs E ≤ 3V − 6 (and E ≤ 2V − 4 if there are no triangles); K₅ and K₃,₃ are not planar; Euler: V − E + F = 2.
- **Euler and Hamilton:** an Euler circuit exists in a connected graph iff all degrees are even; there is no simple test for Hamiltonian cycles.
- **Trees:** Cayley's formula, nⁿ⁻² labelled trees on n vertices; a spanning tree of a connected graph has V − 1 edges.
- **Matchings:** a perfect matching needs an even number of vertices; Hall's theorem gives the condition in bipartite graphs; in a bipartite graph the maximum matching equals the minimum vertex cover (König).
- **Colouring bounds:** χ ≤ Δ + 1; χ ≥ clique number; the Four Colour Theorem (planar graphs need at most 4 colours).

## Combinatorics: counting, recurrences, generating functions
{{stat Maths|Combinatorics & recurrences}} {{lesson discrete-math}}
### Foundation
- **Rules:** sum rule (either/or), product rule (and). Permutations n!/(n−r)!, combinations C(n, r) = n!/(r!(n−r)!). Arrangements with repeats: n!/(p! q! ...).
- **Binomial theorem:** (x + y)ⁿ = Σ C(n, k) xᵏ yⁿ⁻ᵏ; C(n, 0) + ... + C(n, n) = 2ⁿ.
- **Recurrence relations:** a recurrence plus initial values defines a sequence, for example Fibonacci.
### Advancing
- **Inclusion–exclusion** for "none of the properties" and for derangements (n!·(1 − 1/1! + 1/2! − ...)).
- **Distributing identical objects:** n identical objects into r distinct boxes is C(n + r − 1, r − 1).
- **Linear recurrences with constant coefficients:** solve the characteristic equation; a repeated root r contributes terms (a + bn)rⁿ. Non-homogeneous ones need a particular solution.
- **Generating functions:** the sequence aₙ is encoded as Σ aₙxⁿ; 1/(1 − x) generates 1, 1, 1, ...; products of generating functions count combined choices.
- **Catalan numbers** count balanced parentheses, binary trees and stack sequences (1, 1, 2, 5, 14, 42).

## Linear algebra
{{stat Maths|Linear algebra}} {{lesson linear-algebra}}
### Foundation
- **Matrices:** addition, multiplication (rows by columns, not commutative), transpose, identity, inverse (exists iff det ≠ 0).
- **Determinant:** det(AB) = det A det B, det(kA) = kⁿ det A for n × n, swapping two rows changes the sign, a zero row or two equal rows give 0.
- **Systems Ax = b:** solve by row reduction; consistent iff rank A = rank [A | b]; unique solution iff that rank equals the number of unknowns.
- **Eigenvalues:** roots of det(A − λI) = 0; the sum is the trace and the product is the determinant.
### Advancing
- **Rank–nullity:** rank + nullity = number of columns. A homogeneous system with more unknowns than equations has non-trivial solutions.
- **Eigen facts:** eigenvalues of Aᵏ are λᵏ, of A⁻¹ are 1/λ; triangular matrices have their diagonal as eigenvalues; eigenvectors for different eigenvalues are independent; symmetric real matrices have real eigenvalues.
- **Cayley–Hamilton:** every matrix satisfies its own characteristic equation (use it to compute powers and inverses).
- **LU decomposition:** A = LU with L lower and U upper triangular; solve Ly = b then Ux = y. It needs about n³/3 operations.
- **Singular vs inconsistent:** det A = 0 means the system has either no solution or infinitely many, not "no solution".

## Calculus
{{stat Maths|Calculus}} {{lesson calculus}}
### Foundation
- **Limits:** standard limits (sin x / x → 1 as x → 0, (1 + 1/n)ⁿ → e); factor or use L'Hôpital for 0/0.
- **Continuity and differentiability:** differentiable implies continuous, not the reverse (|x| at 0).
- **Maxima and minima:** solve f′ = 0, then f″ < 0 (max) or f″ > 0 (min); check end points on closed intervals.
- **Integration:** standard antiderivatives, substitution, by parts.
### Advancing
- **Mean value theorem and Rolle's theorem:** conditions are continuity on [a, b] and differentiability on (a, b).
- **Definite integrals with symmetry:** odd functions integrate to 0 over [−a, a]; ∫₀^a f(x)dx = ∫₀^a f(a − x)dx.
- **Taylor series:** eˣ, sin x, cos x, ln(1 + x); use the first terms to evaluate limits.
- **Piecewise functions:** match value and slope at the joint to be continuous and differentiable; the parameters are solved from these equations.
- **Improper integrals** converge if the integrand decays fast enough (∫₁^∞ x⁻ᵖ dx converges iff p > 1).

## Probability and statistics
{{stat Maths|Probability & statistics}} {{lesson probability}}
### Foundation
- **Axioms and counting:** P(A) = favourable/total for equally likely outcomes; P(Aᶜ) = 1 − P(A); P(A ∪ B) = P(A) + P(B) − P(A ∩ B).
- **Conditional probability and independence:** P(A | B) = P(A ∩ B)/P(B); independent iff P(A ∩ B) = P(A)P(B).
- **Bayes' theorem:** P(A | B) = P(B | A) P(A)/P(B), with P(B) from the law of total probability.
- **Random variables:** expectation E[X] = Σ x P(x), variance Var X = E[X²] − (E X)², standard deviation. Mean, median and mode of a data set.
- **Distributions:** uniform, binomial (np, np(1 − p)), Poisson (mean = variance = λ), exponential (mean 1/λ), normal.
### Advancing
- **Linearity of expectation** holds even without independence; Var(X + Y) = Var X + Var Y only when X, Y are uncorrelated.
- **Binomial → Poisson:** for large n and small p, Binomial(n, p) ≈ Poisson(np).
- **Exponential distribution is memoryless:** P(X > s + t | X > s) = P(X > t).
- **Normal distribution:** symmetric around the mean; about 68%, 95% and 99.7% of values lie within 1, 2 and 3 standard deviations.
- **Continuous variables:** probabilities are areas under the density; the density must integrate to 1, which fixes unknown constants.
- **Common traps:** sampling with or without replacement, "at least one" as 1 − P(none), and confusing P(A | B) with P(B | A).

## Practice questions with answers
**Logic and sets**
1. Is (p → q) ∧ (q → r) → (p → r) a tautology?
2. How many reflexive relations exist on a set of 3 elements?
3. How many equivalence relations exist on a 4-element set?
4. How many functions from a 3-element set to a 4-element set are one-to-one?

**Lattices, groups, graphs**
5. How many elements does the lattice of divisors of 60 (under divisibility) have, and what is the join of 4 and 6?
6. Can a group of order 24 have a subgroup of order 9?
7. A connected simple graph has 10 vertices and 9 edges. What is it?
8. What is the maximum number of edges in a simple planar graph with 8 vertices?
9. What is the chromatic number of the cycle C₇?

**Combinatorics and linear algebra**
10. In how many ways can 10 identical sweets be given to 4 children (a child may get none)?
11. Solve aₙ = 3aₙ₋₁ − 2aₙ₋₂ with a₀ = 1, a₁ = 3.
12. Find the eigenvalues of [[2, 1], [1, 2]].
13. A 3 × 3 matrix has eigenvalues 1, 2, 3. What are its determinant and trace?
14. For the system x + y + z = 3, 2x + 2y + 2z = 6, how many free parameters does the solution have?

**Calculus and probability**
15. Evaluate lim (x→0) (e^x − 1 − x)/x².
16. Find the minimum value of f(x) = x² − 4x + 7.
17. Evaluate ∫₀^1 x e^(x²) dx.
18. Two fair coins are tossed; given at least one head, what is the probability that both are heads?
19. A Poisson variable has mean 2. What is P(X = 0)?
20. X is uniform on [0, 10]. What is its variance?

<details markdown="1"><summary>Answers</summary>

1. **Yes** (hypothetical syllogism).
2. 2^(9−3) = **64**.
3. Bell number B₄ = **15**.
4. 4 × 3 × 2 = **24**.
5. 60 = 2² · 3 · 5 has (2+1)(1+1)(1+1) = **12** divisors; join = lcm(4, 6) = **12**.
6. **No**: by Lagrange 9 does not divide 24.
7. Connected with n − 1 edges: **a tree**.
8. 3V − 6 = **18**.
9. Odd cycle: **3**.
10. C(10 + 3, 3) = C(13, 3) = **286**.
11. Characteristic roots 1 and 2: aₙ = A + B·2ⁿ; A + B = 1, A + 2B = 3 gives B = 2, A = −1: **aₙ = 2^(n+1) − 1**.
12. Trace 4, determinant 3: **1 and 3**.
13. det = **6**, trace = **6**.
14. Rank 1 with 3 unknowns: **2** free parameters.
15. Series: (x²/2 + x³/6 + …)/x² → **1/2**.
16. (x − 2)² + 3, minimum **3** at x = 2.
17. Substitute u = x²: ½(e − 1) ≈ **0.859**.
18. Outcomes HH, HT, TH; HH is one of three: **1/3**.
19. e⁻² ≈ **0.135**.
20. (b − a)²/12 = 100/12 = **8.33**.
</details>
