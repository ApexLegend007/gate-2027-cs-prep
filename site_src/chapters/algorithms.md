## Asymptotic complexity and recurrences
### Notation and growth order
- **O(g):** f grows no faster than g. **Ω(g):** at least as fast. **Θ(g):** both.
- Order, slowest to fastest growth: 1 < log log n < log n < √n < n < n log n < n² < n³ < 2ⁿ < n! < nⁿ.
- **Log bases are constants apart:** log₂ n = Θ(log₁₀ n). But 2^(log₂ n) = n, and 2^(2n) ≠ Θ(2ⁿ).
- Compare by taking the limit f/g: 0 means f = o(g), a constant means Θ, infinity means f = ω(g).
- **log n! = Θ(n log n)** (Stirling). n! = ω(2ⁿ) and n! = o(nⁿ).

### Loop analysis
- A single loop `for (i=1; i<=n; i++)` costs n.
- **Doubling or halving** (`i *= 2`, `i /= 2`) costs ⌊log₂ n⌋ + 1.
- **Nested dependent loops:** `for i in 1..n: for j in 1..i` costs n(n+1)/2 = Θ(n²).
- `for i in 1..n: for (j=1; j<=n; j*=2)` costs n log n.
- `for (i=n; i>=1; i/=2) for j in 1..i` costs n + n/2 + … = 2n = Θ(n).
- `for (i = 2; i < n; i = i*i)` runs log log n times.

### Solving recurrences
**Master theorem** for T(n) = a·T(n/b) + f(n), with n^(log_b a) as the "critical" function:
1. f(n) = O(n^(log_b a − ε)): T = Θ(n^(log_b a)).
2. f(n) = Θ(n^(log_b a)): T = Θ(n^(log_b a) · log n).
3. f(n) = Ω(n^(log_b a + ε)) and the regularity condition: T = Θ(f(n)).

**Worked examples.** T = 2T(n/2) + n: critical n, case 2, so Θ(n log n). T = 4T(n/2) + n: critical n², f smaller, case 1, so Θ(n²). T = T(n/2) + n: critical n⁰ = 1, f bigger, case 3, so Θ(n). T = 2T(n/2) + n log n: f is only a log factor above the critical function, so the master theorem as stated does not apply; the answer is Θ(n log² n).

**Other recurrences by expansion.** T(n) = T(n−1) + n gives n(n+1)/2 = Θ(n²). T(n) = T(n−1) + 1 gives Θ(n). T(n) = 2T(n−1) + 1 gives 2ⁿ − 1. T(n) = T(√n) + 1 gives Θ(log log n). T(n) = T(n/3) + T(2n/3) + n gives Θ(n log n) (tree of depth log n, each level costs ≤ n).

### Space and amortised analysis
Space counts extra memory, including the recursion stack. **Amortised cost** averages over a sequence. A dynamic array that doubles when full has O(1) amortised append: total copying 1 + 2 + 4 + … + n < 2n over n appends. A binary counter has O(1) amortised increment (about 2 bit flips per increment).

## Searching and sorting
### Properties of the sorts
| Algorithm | Best | Average | Worst | Stable | In place |
|---|---|---|---|---|---|
| Bubble (with early exit) | n | n² | n² | yes | yes |
| Insertion | n | n² | n² | yes | yes |
| Selection | n² | n² | n² | no | yes |
| Merge | n log n | n log n | n log n | yes | no (O(n) extra) |
| Quick | n log n | n log n | n² | no | yes (O(log n) stack) |
| Heap | n log n | n log n | n log n | no | yes |
| Counting | n + k | n + k | n + k | yes | no |

- **Comparison-sort lower bound:** Ω(n log n), because a decision tree with n! leaves has height ≥ log₂ n!.
- **Insertion sort** costs n + (number of inversions); good for nearly sorted data.
- **Selection sort** does exactly n(n−1)/2 comparisons and at most n − 1 swaps.

### Quicksort in detail
- Partition around a pivot; elements ≤ pivot go left and the rest go right.
- **Worst case:** the pivot is always the smallest or largest (sorted input with first/last pivot). T(n) = T(n−1) + n gives n²/2.
- **Best case:** an even split, n log n.
- **Balanced-ish splits** (even 1 : 9) still give O(n log n).
- Randomised pivot gives expected O(n log n) for every input.

### Selection, inversions and merging
- **Min and max together** need ⌈3n/2⌉ − 2 comparisons.
- **Second smallest** needs n + ⌈log₂ n⌉ − 2 comparisons.
- **k-th smallest** with median-of-medians takes O(n) worst case; quickselect takes O(n) expected, O(n²) worst.
- **Inversions:** pairs i < j with a[i] > a[j]. A reversed array has n(n−1)/2. Count them in O(n log n) with merge sort.
- **Merging two sorted lists** of sizes m and n takes at most m + n − 1 comparisons.

## Hashing
### Collision handling
A hash function maps a key into 0..m−1. Two methods:
- **Chaining:** each slot holds a list. Load factor α = n/m. Expected unsuccessful search about 1 + α; successful about 1 + α/2.
- **Open addressing:** every key lives in the table itself, so n ≤ m. Probe sequences: **linear** (h + i), **quadratic** (h + c₁i + c₂i²), **double hashing** (h₁ + i·h₂).

**Worked example (linear probing, h(k) = k mod 7).** Insert 15, 22, 8, 1: 15 → 1; 22 → 1 is full, 2; 8 → 1, 2 full, 3; 1 → 1, 2, 3 full, 4. Table: slots 1..4 hold 15, 22, 8, 1.

### Costs, deletion and table size
- Open addressing with a uniform probe: expected probes for an unsuccessful search ≤ 1/(1 − α); for a successful search ≤ (1/α) ln(1/(1 − α)).
- **Deleting** in open addressing needs a "deleted" marker (tombstone). Emptying the slot would break the probe chain for later keys.
- **Choosing m:** a prime not close to a power of 2 spreads keys better for the division method.
- **Clustering:** linear probing suffers primary clustering; quadratic suffers secondary clustering; double hashing suffers least.

## Greedy algorithms and minimum spanning trees
### The greedy idea and MST
A greedy algorithm makes the best local choice and never reconsiders. It works only when the problem has the **greedy-choice property** and **optimal substructure**.

- **Cut property:** the lightest edge crossing any cut belongs to some MST (to every MST if it is unique).
- **Cycle property:** the heaviest edge on a cycle (unique heaviest) is not in any MST.
- **Kruskal:** sort edges, add each one that does not form a cycle (union–find). O(E log E).
- **Prim:** grow a tree from a vertex by adding the cheapest edge leaving it. O(E log V) with a heap, O(V²) with an array.
- If all edge weights are **distinct**, the MST is unique. The MST also minimises the **maximum** edge on the path between any two vertices (bottleneck property).
- A connected graph with V vertices has an MST of V − 1 edges.

**Worked example.** Edges: AB 1, BC 2, AC 3, CD 4, BD 5. Kruskal takes AB (1), BC (2), skips AC (cycle), takes CD (4). Total 7.

### Other greedy algorithms
- **Huffman coding:** repeatedly merge the two least frequent symbols. Optimal prefix code; O(n log n). Frequencies 5, 9, 12, 13, 16, 45 give total cost 224 bits.
- **Fractional knapsack:** sort by value/weight. Optimal. (0/1 knapsack is **not** solved by greedy.)
- **Interval scheduling:** pick the job finishing earliest. **Job sequencing with deadlines:** sort by profit.
- **Greedy fails** for 0/1 knapsack, coin change with arbitrary denominations (coins 1, 3, 4 and amount 6: greedy gives 4 + 1 + 1 = 3 coins, optimal is 3 + 3 = 2).

## Dynamic programming
### The recipe
1. Define the subproblem (what does `dp[i][j]` mean?).
2. Write the recurrence.
3. Set base cases.
4. Choose the fill order so dependencies are ready.
5. Read off the answer.

Use DP when subproblems **overlap** and the problem has **optimal substructure**.

### Classic problems
| Problem | Recurrence | Time |
|---|---|---|
| LCS of X, Y | match: 1 + c[i−1][j−1]; else max(c[i−1][j], c[i][j−1]) | O(mn) |
| 0/1 knapsack | max(skip, value + best with the remaining capacity) | O(nW) |
| Matrix-chain | min over k of m[i][k] + m[k+1][j] + p(i−1)·p(k)·p(j) | O(n³) |
| Edit distance | min(insert, delete, replace) | O(mn) |
| Floyd–Warshall | d[i][j] = min(d[i][j], d[i][k] + d[k][j]) | O(V³) |
| Longest increasing subsequence | L[i] = 1 + max L[j], j < i, a[j] < a[i] | O(n²) |

**Worked example (LCS).** X = ABCB, Y = BDCAB. The LCS length is 3 (for example BCB).

**Space reduction:** if row i needs only row i − 1, keep two rows (LCS length in O(min(m, n)) space). **Memoisation** is top-down with a cache; **tabulation** is bottom-up. Both have the same asymptotic time.

## Divide and conquer
### Pattern, cost and examples
Divide into subproblems, conquer them recursively, combine. Cost comes from the recurrence T(n) = aT(n/b) + f(n).

- **Merge sort:** a = 2, b = 2, f = n: Θ(n log n).
- **Binary search:** a = 1, b = 2, f = 1: Θ(log n).
- **Strassen:** 7 multiplications of half-size matrices, so T = 7T(n/2) + n², giving Θ(n^(log₂ 7)) ≈ n^2.81.
- **Closest pair of points:** sort by x, solve both halves, check a strip of width 2δ with at most 7 comparisons per point. O(n log n).
- **Finding max and min** with n/2 pairs: 3n/2 − 2 comparisons.
- **Choosing the split** matters: unbalanced splits push the cost toward n² (quicksort).

## Graph traversal and shortest paths
### BFS, DFS and edge types
- **BFS** uses a queue, finds shortest paths in an **unweighted** graph, O(V + E).
- **DFS** uses recursion or a stack, O(V + E). Edge types in a directed graph: **tree, back, forward, cross**. A **back edge** exists if and only if the graph has a cycle. An undirected DFS has only tree and back edges.
- **Topological order** exists only for a DAG: sort by decreasing DFS finish time, or repeatedly remove a vertex of in-degree 0.
- **Strongly connected components:** Kosaraju (two DFS passes) or Tarjan, O(V + E).

### Shortest paths
| Algorithm | Negative edges | Time |
|---|---|---|
| BFS | n/a (unweighted) | O(V + E) |
| Dijkstra | **no** | O((V + E) log V) with a heap, O(V²) with an array |
| Bellman–Ford | yes (detects negative cycles) | O(VE) |
| DAG relaxation | yes | O(V + E) |
| Floyd–Warshall | yes (no negative cycles) | O(V³) |

**Worked example (Dijkstra).** Edges A–B 4, A–C 1, C–B 2, B–D 5. From A: C = 1, B = min(4, 1 + 2) = 3, D = 3 + 5 = 8.

**Why Dijkstra fails with negative edges:** it finalises a vertex when popped and never reconsiders it. A later negative edge could have given a shorter path.

**Bellman–Ford** relaxes all edges V − 1 times; one more pass that still improves something shows a negative cycle.

## Asymptotic complexity and recurrences
### Comparing functions
Take logs or limits. n^(log n) vs 2ⁿ: log of the first is log² n, of the second n, so 2ⁿ grows faster. (log n)^k is slower than any positive power of n. n^k is slower than cⁿ for c > 1. Substituting n = 2^m turns messy comparisons into simple ones. Example: 2^(√(log n)) vs n: log₂ of the first is √(log n), which is smaller than log n, so it grows slower.

### O(g)
f(n) = O(g(n)) means f(n) ≤ c·g(n) for all n ≥ n₀ for some constants c, n₀. It is an upper bound only: n = O(n²) is true. Use Θ when you need both bounds. O(1) is constant time; O(n) + O(n²) = O(n²); a constant factor never matters.

### log n! = Θ(n log n)
log n! = log 1 + log 2 + … + log n ≤ n log n, and the top half of the terms are each at least log(n/2), so the sum is at least (n/2)·log(n/2). Both bounds are Θ(n log n). This gives the comparison-sort lower bound Ω(n log n).

## Hashing
### Questions
Typical questions: insert a key sequence with linear or quadratic probing and report a slot; count collisions; compute expected probes from a load factor; find the maximum keys for a given probe limit; say what happens after a deletion. Always write the table with slot numbers and trace each key's probe sequence.

## Greedy algorithms and minimum spanning trees
### Complexity
Kruskal: O(E log E) = O(E log V), dominated by sorting. Prim with a binary heap: O((V + E) log V); with a Fibonacci heap: O(E + V log V). Dijkstra has the same bounds as Prim. Huffman: O(n log n). Activity selection: O(n log n) to sort.

### Counting MSTs
If all weights are distinct, the MST is unique. With equal weights there may be several; Kruskal's choices among equal edges give different trees, but the total weight is always the same. To count, group edges by weight and count the ways to choose edges in each group that do not form a cycle after the cheaper groups are placed.

## Dynamic programming
### Complexities
LCS and edit distance: O(mn) time and space (O(min(m, n)) space for the length only). 0/1 knapsack: O(nW), which is pseudo-polynomial. Matrix chain: O(n³) time, O(n²) space. Floyd–Warshall: O(V³). LIS: O(n²), or O(n log n) with binary search.

### All-pairs shortest paths
Floyd–Warshall: for each intermediate vertex k, for every pair (i, j): d[i][j] = min(d[i][j], d[i][k] + d[k][j]). After processing k, d uses only paths whose intermediate vertices are among the first k. A negative cycle appears as d[i][i] < 0. Alternative: run Dijkstra from each vertex, O(V·E log V).

### Reading a DP question
Identify the state (what changes between subproblems), the choice at each state, and the base case. Ask what the table cell means, which cells it depends on, and the fill order. Count the cells for the time bound, and the work per cell.

## Graph traversal and shortest paths
### BFS
Queue-based, visits vertices in order of distance from the source (number of edges). It gives shortest paths in unweighted graphs and the BFS tree. O(V + E) with adjacency lists, O(V²) with a matrix. Checking bipartiteness: 2-colour by BFS level; an edge inside a level means an odd cycle.

### DFS
Stack or recursion, records discovery and finish times. Used for cycle detection, topological sort, SCCs and articulation points. In an undirected graph every non-tree edge is a back edge. Number of DFS trees (a forest) = number of connected components.

### Typical questions
Order of visit for a given graph and rule (alphabetical, lowest first); number of edges of each type; shortest-path distances after k relaxations of Bellman–Ford; the vertex Dijkstra extracts next; how many topological orders exist; why Dijkstra fails with a negative edge.

## Searching and sorting
### Searching
Linear search: O(n), works on any list; average (n + 1)/2 comparisons for a successful search. Binary search: O(log n), needs a sorted array; at most ⌊log₂ n⌋ + 1 comparisons. Example: 1,000 items need at most 10 comparisons. Hash-based search is O(1) on average.

### Sorting
Choose by the data: nearly sorted favours insertion sort; guaranteed O(n log n) and stability favour merge sort; in-place speed favours quicksort; small integer keys favour counting or radix sort. Check the table in "Properties of the sorts" for the best, average and worst cases and for stability.
