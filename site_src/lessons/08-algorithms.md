<!-- short: Algorithms -->
<!-- subject: Algorithms -->
<!-- subjectslug: algorithms -->
<!-- weight: about 7 marks per paper, rising to 9–11 in the latest papers -->
# Algorithms: recurrences, shortest paths and spanning trees

**Why it matters:** asymptotics and recurrences appeared in 7 of 8 papers; graph algorithms (MST, shortest paths, traversals) have driven the rise in Algorithms marks since 2025.

## 1. Solving recurrences (divide and conquer)
For T(n) = a·T(n/b) + f(n), compare f(n) with n^(log_b a):
- f(n) smaller (by a polynomial factor): T = Θ(n^(log_b a))
- same order: T = Θ(n^(log_b a) · log n)
- f(n) larger (with a regularity condition): T = Θ(f(n))

Quick results:
- T(n) = 2T(n/2) + n → **Θ(n log n)** (merge sort)
- T(n) = 4T(n/2) + n → **Θ(n²)**
- T(n) = T(n/2) + 1 → **Θ(log n)** (binary search)
- T(n) = 2T(n/2) + n² → **Θ(n²)**
- T(n) = T(n − 1) + n → **Θ(n²)**
- T(n) = 2T(n − 1) + 1 with T(0) = 0 → T(n) = 2ⁿ − 1, i.e. **Θ(2ⁿ)** (values 1, 3, 7, 15, 31, 63 from a script).

## 2. Growth order
log n ≪ √n ≪ n ≪ n log n ≪ n² ≪ n³ ≪ 2ⁿ ≪ n! . Constants and lower-order terms do not matter in Θ.

## 3. Dijkstra's shortest paths
Repeatedly take the unvisited vertex with the smallest known distance and relax its edges. It needs **non-negative** edge weights.

**Example.** Edges: A–B 4, A–C 1, C–B 2, B–D 5, C–D 8, D–E 3. From A: C = 1, B = 1 + 2 = 3, D = 3 + 5 = 8, E = 8 + 3 = **11**. (Checked by script.)

## 4. Minimum spanning tree
**Kruskal:** sort edges, add each edge unless it creates a cycle. **Prim:** grow a tree from one vertex by always adding the cheapest edge leaving it.
On the same graph, Kruskal picks A–C (1), C–B (2), D–E (3), skips A–B (4, cycle), then B–D (5): total **11**.

Facts: if all edge weights are **distinct**, the MST is **unique**. **Cut property:** for any cut of the graph, a minimum-weight edge crossing it belongs to some MST (to every MST if it is the only lightest edge crossing the cut).

## 5. BFS and DFS
Both take O(V + E) with adjacency lists. BFS gives shortest paths in **unweighted** graphs. A DFS on a directed graph classifies edges as tree, back, forward and cross; a back edge means a cycle.

## 6. Traps
- Using Dijkstra with negative edges (use Bellman–Ford).
- Forgetting the +1 or the base case when solving T(n − 1) recurrences.
- Confusing "worst case" with "average case" for quicksort (worst Θ(n²), average Θ(n log n)).
- Assuming the MST is unique when weights repeat.

## 7. Practice
1. Solve T(n) = 8T(n/2) + n².
2. In the graph above, what is the shortest distance from A to D?
3. How many edges does an MST of a connected graph with 12 vertices have?

<details markdown="1"><summary>Answers</summary>

1. n^(log₂8) = n³ is larger than n², so **Θ(n³)**.
2. **8** (A–C–B–D = 1 + 2 + 5).
3. **11** (n − 1).
</details>
