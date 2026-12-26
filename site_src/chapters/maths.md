## Propositional and first-order logic
### Connectives, equivalences and satisfiability
- **Implication:** p → q is false only when p is true and q is false. It equals ¬p ∨ q. Its contrapositive ¬q → ¬p is equivalent; its converse q → p and inverse ¬p → ¬q are not.
- **Biconditional:** p ↔ q is true when both have the same value.
- **De Morgan:** ¬(p ∧ q) = ¬p ∨ ¬q, ¬(p ∨ q) = ¬p ∧ ¬q.
- **Tautology** (always true), **contradiction** (always false), **satisfiable** (true for some assignment). With n variables, a truth table has 2ⁿ rows. A formula is valid if and only if its negation is unsatisfiable.
- **Counting:** the number of distinct Boolean functions of n variables is 2^(2ⁿ).

**Worked example.** Is (p → q) ∧ (q → r) → (p → r) a tautology? Yes (hypothetical syllogism). To check by refutation: make it false, so p → r is false, so p = T, r = F. Then p → q forces q = T, and q → r then fails (T → F = F), so the premise is false. The whole implication cannot be false.

### Quantifiers
- ∀x P(x) means every x; ∃x P(x) means some x.
- **Negation:** ¬∀x P = ∃x ¬P and ¬∃x P = ∀x ¬P.
- **Order matters for mixed quantifiers.** ∀x ∃y (y > x) is true over the integers (take y = x + 1). ∃y ∀x (y > x) is false (no largest integer).
- **Translating English:** "All students like maths" is ∀x (Student(x) → Likes(x)). Using ∧ here instead of → is the classic mistake. "Some student likes maths" is ∃x (Student(x) ∧ Likes(x)). Using → there is the opposite mistake.

### Validity and normal forms
An argument is **valid** if whenever the premises are all true, the conclusion is true. Test by seeking a counter-model. **CNF** is an AND of ORs; **DNF** is an OR of ANDs. Satisfiability of CNF is NP-complete (SAT); of DNF it is easy.

## Sets, relations, functions, partial orders and lattices
### Counting on an n-element set
| Object | Count |
|---|---|
| Subsets | 2ⁿ |
| Relations on A | 2^(n²) |
| Reflexive relations | 2^(n² − n) |
| Symmetric relations | 2^(n(n+1)/2) |
| Antisymmetric relations | 2ⁿ · 3^(n(n−1)/2) |
| Reflexive and symmetric | 2^(n(n−1)/2) |
| Functions A → B (|A| = n, |B| = m) | mⁿ |
| One-to-one (m ≥ n) | m!/(m − n)! |
| Bijections of A | n! |
| Equivalence relations | Bell number (n = 3 gives 5, n = 4 gives 15) |
| Onto functions n → m | Σ (−1)ᵏ C(m, k)(m − k)ⁿ |

### Relations: properties and closures
- **Reflexive, symmetric, antisymmetric, transitive.** An **equivalence** relation is reflexive, symmetric and transitive; it partitions the set. A **partial order** is reflexive, antisymmetric, transitive.
- **Reflexive closure** adds the diagonal. **Symmetric closure** adds the reverses. **Transitive closure** adds all paths (Warshall's algorithm, O(n³)).
- A relation can be both symmetric and antisymmetric (the identity or a subset of it).
- **Empty relation on a non-empty set** is symmetric and transitive but not reflexive.

### Functions, Hasse diagrams and the pigeonhole principle
- **One-to-one (injective):** distinct inputs give distinct outputs. **Onto (surjective):** every element of the codomain is hit. A function between finite sets of equal size is injective exactly when it is surjective.
- **Hasse diagram:** draw only the covering relations, with the larger element higher. **Maximal** element: nothing above it. **Maximum (greatest):** above all the others. A poset can have several maximal elements but at most one maximum.
- **Pigeonhole:** n + 1 items in n boxes forces a box with at least 2. Generalised: N items in k boxes forces a box with at least ⌈N/k⌉.

**Worked example.** Among any 13 people, at least two share a birth month (⌈13/12⌉ = 2).

## Lattices, monoids and groups
### Lattices
A **lattice** is a poset in which every two elements have a **least upper bound (join)** and a **greatest lower bound (meet)**. It is **bounded** if it has a least element 0 and greatest element 1. It is **distributive** if a ∧ (b ∨ c) = (a ∧ b) ∨ (a ∧ c). It is **complemented** if every element has a complement. A **Boolean algebra** is a complemented distributive lattice. The divisors of n under divisibility form a lattice; it is Boolean exactly when n is square-free.

**Worked example.** Divisors of 12 (1, 2, 3, 4, 6, 12) under divisibility: join = lcm, meet = gcd. It is a lattice but not Boolean: 12 is not square-free, and 2 has no complement. A complement x would need gcd(2, x) = 1 and lcm(2, x) = 12, but the only odd divisors are 1 and 3, giving lcm 2 and 6.

### Groups and monoids
- A **semigroup** has closure and associativity. A **monoid** also has an identity. A **group** also has inverses. An **abelian** group is commutative.
- **Order of a group** is the number of elements. **Lagrange:** the order of a subgroup divides the order of the group.
- **Cyclic group** of order n has φ(n) generators. A group of prime order is cyclic, and its only subgroups are the trivial one and itself.
- **The order of an element** divides the order of the group.
- (Z_n, +) is a group; (Z_n \ {0}, ×) is a group if and only if n is prime.

**Worked example.** In Z₁₂ under addition, the element 8 has order 12/gcd(8,12) = 3.

## Graphs: connectivity, matching, colouring
### Basics and special graphs
- Handshaking: sum of degrees = 2|E|. The number of odd-degree vertices is even.
- A **tree** on n vertices has n − 1 edges, is connected and acyclic. Any two of these (with n vertices) imply the tree.
- **Complete graph** Kₙ: n(n−1)/2 edges. **Complete bipartite** K_{m,n}: mn edges. **Cycle** Cₙ: n edges. **Hypercube** Qₖ: 2ᵏ vertices, k·2^(k−1) edges.
- A connected graph with n vertices needs at least n − 1 edges; a simple graph has at most n(n−1)/2 edges.

### Euler and Hamilton
- **Euler circuit** (every edge once, returning to start): connected and every degree even. **Euler path:** exactly 0 or 2 vertices of odd degree.
- **Hamilton cycle** visits every vertex once. No simple criterion. Dirac: n ≥ 3 and every degree ≥ n/2 means a Hamilton cycle exists.

### Planarity
- **Euler's formula:** V − E + F = 2 for a connected planar graph.
- Simple planar graph with V ≥ 3: **E ≤ 3V − 6**. If it has no triangles: **E ≤ 2V − 4**.
- **Kuratowski:** nonplanar iff it contains a subdivision of K₅ or K₃,₃. K₅ has 10 edges and 3·5 − 6 = 9 < 10, so it is not planar.

### Colouring and matching
- **Chromatic number** χ is the least number of colours with adjacent vertices different. χ(Kₙ) = n. Bipartite graphs (no odd cycle) have χ ≤ 2. Even cycle 2, odd cycle 3. Four-colour theorem: planar graphs need at most 4. χ ≤ Δ + 1 (Δ = max degree).
- **Matching:** a set of edges with no shared vertex. **Perfect matching** covers every vertex. **Hall's condition** for a bipartite graph to have a matching saturating X: every subset S ⊆ X has |N(S)| ≥ |S|. A bipartite regular graph (degree k ≥ 1) has a perfect matching.
- In a bipartite graph, maximum matching = minimum vertex cover (König).

## Combinatorics: counting, recurrences, generating functions
### Basic counting
- **Permutations** of n distinct items: n!. **Choose r in order:** n!/(n − r)!. **Choose r unordered:** C(n, r).
- **Repeated letters:** the arrangements of "MISSISSIPPI" = 11!/(4! 4! 2!) = 34,650.
- **Circular arrangements** of n distinct items: (n − 1)!.
- **Distributing r identical objects into n distinct boxes:** C(r + n − 1, n − 1). With each box non-empty: C(r − 1, n − 1).
- **Binomial theorem:** (x + y)ⁿ = Σ C(n, k) x^(n−k) yᵏ. Σ C(n, k) = 2ⁿ. Pascal: C(n, k) = C(n−1, k−1) + C(n−1, k).

### Inclusion–exclusion
|A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|.

**Worked example.** Numbers from 1 to 100 divisible by 2, 3 or 5: 50 + 33 + 20 − 16 − 10 − 6 + 3 = 74. **Derangements** of n items: Dₙ = n! Σ (−1)ᵏ/k!. D₄ = 9.

### Recurrence relations
- **First-order:** aₙ = c·aₙ₋₁ gives a₀cⁿ.
- **Linear homogeneous with constant coefficients:** write the characteristic equation. aₙ = 5aₙ₋₁ − 6aₙ₋₂ has roots 2 and 3, so aₙ = A·2ⁿ + B·3ⁿ. A repeated root r gives (A + Bn)rⁿ.
- **Fibonacci:** Fₙ = Fₙ₋₁ + Fₙ₋₂, characteristic roots (1 ± √5)/2.
- **Tower of Hanoi:** Tₙ = 2Tₙ₋₁ + 1 = 2ⁿ − 1.
- **Catalan:** Cₙ = C(2n, n)/(n + 1): 1, 1, 2, 5, 14, 42.
- **Generating function** of the sequence aₙ is Σ aₙxⁿ. 1/(1 − x) generates 1, 1, 1, … and 1/(1 − x)² generates 1, 2, 3, ….

## Linear algebra
### Matrices, determinant and rank
- det(AB) = det A · det B. det(Aᵀ) = det A. det(kA) = kⁿ det A (n × n). A matrix is invertible if and only if det ≠ 0. Swapping two rows flips the sign of the determinant.
- det of a triangular matrix is the product of the diagonal.
- **Rank:** the number of non-zero rows after row reduction. Rank ≤ min(rows, columns).
- **Rank–nullity:** rank + nullity = number of columns.

### Systems Ax = b
For an m × n system with augmented matrix [A | b]:
- rank(A) < rank([A | b]): **no solution.**
- rank(A) = rank([A | b]) = n: a **unique** solution.
- rank(A) = rank([A | b]) < n: **infinitely many** solutions (n − rank free variables).
- A homogeneous system Ax = 0 always has the trivial solution; non-trivial solutions exist iff rank < n (for square A, iff det = 0).

### Eigenvalues and eigenvectors
Ax = λx with x ≠ 0. Solve det(A − λI) = 0.

- **Sum of eigenvalues = trace. Product of eigenvalues = det.**
- Eigenvalues of a triangular matrix are its diagonal entries.
- Aᵏ has eigenvalues λᵏ; A⁻¹ has 1/λ; A + cI has λ + c.
- A is singular if and only if 0 is an eigenvalue.
- **Cayley–Hamilton:** A satisfies its own characteristic equation. For a 2 × 2 matrix, A² − (trace)A + (det)I = 0.
- A real symmetric matrix has real eigenvalues, and eigenvectors for different eigenvalues are orthogonal.

**Worked example.** A = [[2, 1], [1, 2]]: trace 4, det 3, so λ² − 4λ + 3 = 0 and λ = 1, 3.

## Calculus
### Limits and continuity
- sin x / x → 1 as x → 0. (1 + 1/n)ⁿ → e. (eˣ − 1)/x → 1.
- **L'Hôpital:** for 0/0 or ∞/∞, differentiate top and bottom.
- Continuous at a if the limit equals the value. **Differentiable implies continuous**, not the other way round (|x| at 0).

### Derivatives, maxima and minima
At a stationary point f′ = 0. If f″ > 0 it is a local minimum; f″ < 0, a local maximum; f″ = 0 is inconclusive. On a closed interval, compare the stationary points with the endpoints.

**Worked example.** f(x) = x³ − 3x: f′ = 3x² − 3 = 0 gives x = ±1. f″ = 6x, so x = 1 is a minimum (value −2) and x = −1 a maximum (value 2).

### Mean value theorems and integration
- **Rolle:** f continuous on [a, b], differentiable inside, f(a) = f(b) ⇒ f′(c) = 0 for some c.
- **Mean value theorem:** some c has f′(c) = (f(b) − f(a))/(b − a).
- **Symmetry shortcuts:** if f is odd, ∫ from −a to a is 0. If f is even, it is 2 × ∫ from 0 to a. ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a − x)dx.
- **Improper integral** ∫₁^∞ 1/xᵖ dx converges iff p > 1.
- **Taylor:** eˣ = 1 + x + x²/2! + …, sin x = x − x³/3! + …, 1/(1 − x) = 1 + x + x² + … for |x| < 1.

## Probability and statistics
### Axioms, conditional probability and Bayes
- P(A ∪ B) = P(A) + P(B) − P(A ∩ B). P(Aᶜ) = 1 − P(A).
- **Independent:** P(A ∩ B) = P(A)P(B). **Mutually exclusive** events with positive probability are *not* independent.
- **Conditional:** P(A | B) = P(A ∩ B)/P(B).
- **Bayes:** P(A | B) = P(B | A) P(A) / P(B), where P(B) comes from the law of total probability.

**Worked example.** A disease affects 1% of people. A test is 95% sensitive and has a 5% false-positive rate. P(disease | positive) = 0.95 × 0.01/(0.95 × 0.01 + 0.05 × 0.99) = 0.0095/0.059 ≈ 0.161.

### Random variables and distributions
- **Expectation** E[X] = Σ x·P(x). **Variance** Var X = E[X²] − (E X)². E[aX + b] = aE X + b; Var(aX + b) = a² Var X.
- **Linearity of expectation** holds always, even without independence.
- **Binomial(n, p):** mean np, variance np(1 − p). **Geometric(p):** mean 1/p. **Poisson(λ):** mean = variance = λ. **Uniform(a, b):** mean (a + b)/2, variance (b − a)²/12. **Exponential(λ):** mean 1/λ, memoryless. **Normal:** about 68%, 95%, 99.7% within 1, 2, 3 standard deviations.
- **Mean, median, mode:** for a right-skewed distribution mean > median > mode.

**Worked example.** Expected number of fixed points of a random permutation of n items is 1 (n indicator variables, each with probability 1/n).

## Lattices, monoids and groups
### Properties from axioms
Proofs use only the axioms. In a group: the identity is unique; each inverse is unique; (ab)⁻¹ = b⁻¹a⁻¹; and cancellation holds (ab = ac ⇒ b = c). If every element satisfies x² = e, the group is abelian: ab = (ab)⁻¹ = b⁻¹a⁻¹ = ba. A group in which x² = e for all x has order a power of 2 (if finite).

## Graphs: connectivity, matching, colouring
### Trees
A tree with n vertices has n − 1 edges, one path between any two vertices, and at least 2 leaves (for n ≥ 2). The number of labelled trees on n vertices is nⁿ⁻² (Cayley). A rooted binary tree with height h has at most 2^(h+1) − 1 nodes. To count leaves, use the degree sum Σ degrees = 2(n − 1). Example: a tree has 3 vertices of degree 2, one of degree 3 and L leaves (degree 1). Then n = 4 + L and 6 + 3 + L = 2(n − 1) = 2(3 + L), so L = 3.

### Matchings
A matching in a graph is a set of edges with no common vertex. A **maximum matching** has the most edges; a **perfect matching** covers every vertex (needs an even number of vertices). Cₙ has a perfect matching when n is even. Kₙ has n!/(2^(n/2)(n/2)!) perfect matchings for even n; K₄ has 3.

## Combinatorics: counting, recurrences, generating functions
### Rules
**Sum rule:** if tasks are exclusive, add the counts. **Product rule:** if choices are independent and sequential, multiply. **Division rule:** if each outcome is counted d times, divide by d. Example: a 3-letter word from 5 letters with repetition: 5³ = 125; without repetition: 5 × 4 × 3 = 60.

## Linear algebra
### LU decomposition
A = LU with L lower triangular (unit diagonal) and U upper triangular, found by Gaussian elimination without row swaps; the multipliers go into L. To solve Ax = b: solve Ly = b by forward substitution, then Ux = y by back substitution. det A = product of U's diagonal. Needs every leading pivot non-zero; otherwise use row swaps (PA = LU).

## Calculus
### Piecewise functions
At the joining point check three things: the left limit, the right limit and the value. The function is continuous if all three agree; differentiable if the one-sided derivatives also agree. Example: f(x) = x² for x ≤ 1 and 2x − 1 for x > 1: left limit 1, right limit 1, so continuous; derivatives 2 and 2, so differentiable.

## Probability and statistics
### Common traps
Mutually exclusive does not mean independent. P(A | B) is not P(B | A). "At least one" is 1 − P(none). Sampling without replacement changes later probabilities. For a uniform choice among equal outcomes, count carefully (two dice: 36 outcomes, not 21). Var(X + Y) = Var X + Var Y only if X and Y are independent (or uncorrelated).
