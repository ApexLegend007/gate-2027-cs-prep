<!-- short: Discrete maths -->
<!-- subject: Engineering Mathematics (Discrete) -->
<!-- subjectslug: maths -->
<!-- weight: sets, relations, functions, groups and lattices about 2.4, logic 0.8, combinatorics 0.9 marks per paper -->
# Logic, sets, relations, functions, lattices and groups

**Why it matters:** sets/relations/functions/groups/lattices appeared in 7 of the 8 papers (2022–2026) and logic in 5. The syllabus lists "propositional and first order logic; sets, relations, functions, partial orders and lattices; monoids, groups; combinatorics".

## 1. Logic
- **Implication:** p → q is false only when p is true and q is false. It equals ¬p ∨ q. Its **contrapositive** ¬q → ¬p is equivalent; its **converse** q → p is not.
- **De Morgan:** ¬(p ∧ q) = ¬p ∨ ¬q and ¬(p ∨ q) = ¬p ∧ ¬q.
- **Quantifiers:** ¬∀x P(x) ≡ ∃x ¬P(x) and ¬∃x P(x) ≡ ∀x ¬P(x). The order of **different** quantifiers matters: ∀x ∃y (y > x) is true over the integers, but ∃y ∀x (y > x) is false.
- To translate "Every student who studies passes" use ∀x (Student(x) ∧ Studies(x) → Passes(x)); an ∧ directly under ∀ is usually a mistake for "every".

## 2. Counting objects on a set of n elements
- Number of **relations** on an n-element set: 2^(n²). For n = 3 that is **512**.
- **Reflexive** relations: 2^(n² − n) = **64** for n = 3. **Symmetric** relations: 2^(n(n+1)/2) = **64** for n = 3.
- **Equivalence relations** = set partitions (Bell numbers 1, 2, 5, 15, …): **5** for n = 3 (a brute-force count agrees).
- Boolean functions of n variables: 2^(2^n); for n = 3 that is **256**.
- **Functions** from A to B: |B|^|A|. **Injective** (one-to-one) functions from a 3-element set to a 4-element set: 4·3·2 = **24**. **Surjective** (onto) functions from 4 elements to 3: **36** (counted by program), out of 3⁴ = 81 functions.

## 3. Partial orders and lattices
- A **partial order** is reflexive, antisymmetric and transitive. A Hasse diagram draws only the covering relations.
- A **lattice** is a partial order in which every pair has a least upper bound (join) and a greatest lower bound (meet). The divisors of 12 under divisibility form a lattice with **6** elements {1, 2, 3, 4, 6, 12}; join is lcm and meet is gcd.
- A lattice is **bounded** if it has a top and a bottom element, and **complemented** if every element has a complement. A finite lattice is Boolean if it is distributive and complemented.

## 4. Groups and monoids
- A **monoid** has a closed associative operation and an identity. A **group** is a monoid in which every element has an inverse.
- **Lagrange:** the order of a subgroup divides the order of the group. So a group of order 7 has only the trivial subgroups.
- In the cyclic group Zₙ, the number of generators is φ(n). For Z₁₂: φ(12) = **4** (the generators are 1, 5, 7 and 11).
- In a group, the identity and each inverse are unique. A group in which every element satisfies x² = e is abelian.

## 5. Traps
- Counting equivalence relations as 2^(n²) (that counts all relations).
- Confusing "one-to-one" with "onto" for finite sets of different sizes.
- Reading a Hasse diagram as a lattice without checking that **every** pair has both a join and a meet.
- Treating "every element has an inverse" as true for a monoid.

## 6. Practice
1. How many relations on a 4-element set are reflexive?
2. How many surjective functions are there from a 3-element set onto a 2-element set?
3. How many generators does Z₁₀ have?

<details markdown="1"><summary>Answers</summary>

1. 2^(16 − 4) = **4096**.
2. 2³ − 2 = **6** (all functions minus the two constant ones).
3. φ(10) = **4** (1, 3, 7, 9).
</details>
