<!-- short: Graph theory -->
<!-- subject: Engineering Mathematics (Discrete) -->
<!-- subjectslug: maths -->
<!-- weight: about 3.5 marks per paper, in 7 of 8 past papers -->
# Graph theory: degrees, trees, planarity, colouring, matching

**Why it matters:** graph theory was the most frequent maths topic in the 2022–2026 papers. The syllabus names connectivity, matching and colouring.

## 1. Basic counting facts (simple graphs)
- **Handshake lemma:** the sum of degrees = 2 × (number of edges). So the number of odd-degree vertices is always even.
- Maximum edges on n vertices: n(n − 1)/2. Example: 6 vertices → 15.
- A **tree** on n vertices has exactly n − 1 edges and is connected with no cycles. A connected graph needs at least n − 1 edges.
- **Cayley's formula:** the complete graph Kₙ has nⁿ⁻² labelled spanning trees. K₅ has 5³ = **125**.

**Example.** 10 vertices, every vertex of degree 3: edges = 10 × 3 / 2 = **15**.

## 2. Planarity
- For a simple planar graph with n ≥ 3 vertices: **E ≤ 3n − 6**. If it has no triangles (e.g. bipartite): E ≤ 2n − 4.
- K₅: n = 5, E = 10 > 3×5−6 = 9, so K₅ is **not planar**.
- K₃,₃: n = 6, E = 9 > 2×6−4 = 8, so K₃,₃ is **not planar**.
- Euler's formula for connected planar graphs: V − E + F = 2.

## 3. Colouring
- Chromatic number χ = fewest colours so adjacent vertices differ.
- χ(Kₙ) = n. A graph is bipartite ⇔ χ ≤ 2 ⇔ no odd cycle.
- An odd cycle needs 3 colours (C₅: χ = 3). Every planar graph can be 4-coloured.

## 4. Matching
A matching is a set of edges with no shared vertex. Counting all matchings (including the empty one) in a **path** gives Fibonacci-like numbers: the path on 4 vertices has **5** matchings, the path on 5 vertices has **8** (I counted these with a script).

## 5. Connectivity and Euler/Hamilton
- **Euler circuit** exists in a connected graph iff every vertex has even degree. Euler path: exactly 0 or 2 odd-degree vertices.
- **Hamiltonian** cycles have no simple degree test; the number of distinct Hamiltonian cycles in Kₙ (n ≥ 3) is (n − 1)!/2.

## 6. Traps
- Counting labelled vs unlabelled trees.
- Using E ≤ 3n − 6 as a test for planarity: it is only a **necessary** condition.
- Forgetting that degree questions say "simple graph" (no loops, no multiple edges).

## 7. Practice
1. A simple graph has 6 vertices. What is the largest possible number of edges?
2. Is K₃,₃ planar?
3. How many matchings (including empty) does the path on 5 vertices have?

<details markdown="1"><summary>Answers</summary>

1. 6 × 5 / 2 = **15**.
2. No: it has 9 edges, but a triangle-free planar graph on 6 vertices has at most 8.
3. **8**.
</details>
