# Notes: Algorithms

The syllabus: searching, sorting, hashing; asymptotic worst-case time and space complexity; design techniques (greedy, dynamic programming, divide and conquer); graph traversals, minimum spanning trees, shortest paths.

## Asymptotic complexity and recurrences
{{stat Algorithms|Asymptotics & recurrences}} {{lesson algorithms}}
### Foundation
- **Notation:** O (upper bound), Ω (lower bound), Θ (tight). Drop constants and lower-order terms.
- **Growth order:** 1 ≪ log n ≪ √n ≪ n ≪ n log n ≪ n² ≪ n³ ≪ 2ⁿ ≪ n!.
- **Loop analysis:** nested loops multiply; a loop that halves or doubles its counter runs log n times.
- **Recurrences by expansion or the master theorem:** T(n) = aT(n/b) + f(n) compares f(n) with n^(log_b a).
### Advancing
- **Master theorem cases:** f smaller by a polynomial factor gives Θ(n^(log_b a)); equal order gives Θ(n^(log_b a) log n); larger (with regularity) gives Θ(f).
- **Other recurrences:** T(n) = T(n − 1) + n is Θ(n²); T(n) = 2T(n − 1) + 1 is Θ(2ⁿ); T(n) = T(√n) + 1 is Θ(log log n); T(n) = T(n/2) + n is Θ(n); a recurrence with unequal splits (T(n/3) + T(2n/3) + n) is Θ(n log n) by the recursion tree.
- **Comparing functions:** take logarithms; n^(log n) grows faster than any polynomial but slower than 2ⁿ.
- **Space complexity:** count extra memory including the recursion stack.
- **Amortised analysis:** the average cost per operation over a sequence (dynamic arrays double their size and have O(1) amortised append).

## Searching and sorting
{{stat Algorithms|Sorting, searching & data-structure ops}} {{lesson sorting-searching}}
### Foundation
- **Searching:** linear O(n); binary search on a sorted array needs at most ⌊log₂ n⌋ + 1 comparisons.
- **Sorting:** insertion, selection, bubble (O(n²)); merge sort, heap sort (O(n log n) worst case); quicksort (O(n log n) average, O(n²) worst).
- **Properties:** a sort is **stable** if equal keys keep their order (insertion, merge, counting are stable; selection, quick, heap are not); **in place** if it uses O(1) extra space.
### Advancing
- **Lower bound:** any comparison sort needs ⌈log₂ n!⌉ = Ω(n log n) comparisons; counting, radix and bucket sort beat this by not comparing keys.
- **Quicksort:** the partition step and the choice of pivot; a sorted array with the last element as pivot is the worst case. Randomised pivots give expected O(n log n).
- **Selection problems:** min and max together need ⌈3n/2⌉ − 2 comparisons; the second smallest needs n + ⌈log₂ n⌉ − 2; the k-th smallest is O(n) with quickselect on average.
- **Counting inversions** with merge sort in O(n log n); bubble sort swaps equal the number of inversions.
- **Merging** two sorted arrays of sizes m and n needs at most m + n − 1 comparisons.

## Hashing
{{stat Algorithms|Hashing}} {{lesson hashing}}
### Foundation
- **Hash table:** a hash function maps a key to a slot; collisions are resolved by chaining or open addressing.
- **Open addressing:** linear probing (h + i), quadratic probing (h + i²), double hashing (h₁ + i·h₂). Load factor α = n/m.
- **Search cost:** with chaining about 1 + α/2 comparisons on average for a successful search.
### Advancing
- **Open addressing expected probes:** about 1/(1 − α) for an unsuccessful search (uniform hashing assumption); linear probing suffers **primary clustering**, quadratic probing secondary clustering.
- **Deletion in open addressing** needs a "deleted" marker (tombstone), otherwise later searches stop too early.
- **Choosing m:** a prime table size spreads keys better for h(k) = k mod m; for double hashing h₂ must never be 0 and should be coprime to m.
- **Questions:** the slot where a key lands, the number of collisions, the contents after a sequence of insertions: always apply the probe formula step by step.

## Greedy algorithms and minimum spanning trees
{{stat Algorithms|Greedy & MST}} {{lesson algorithms}}
### Foundation
- **Greedy idea:** make the locally best choice at each step; it works when the problem has the greedy-choice property and optimal substructure.
- **Minimum spanning tree:** a spanning tree of least total weight. **Kruskal:** sort edges, add an edge if it joins two different components (union–find). **Prim:** grow one tree by adding the cheapest edge leaving it.
- **Other greedy algorithms:** Huffman coding, activity selection, fractional knapsack.
### Advancing
- **Cut and cycle properties:** the lightest edge crossing a cut belongs to some MST; the heaviest edge on a cycle (if unique) belongs to no MST. If all weights are distinct, the MST is unique.
- **Complexity:** Kruskal O(E log E); Prim O(E log V) with a heap.
- **Counting MSTs** when weights repeat: group edges of equal weight and count the ways to complete a spanning tree.
- **Huffman:** repeatedly merge the two smallest weights; the cost is the sum of the merge costs.
- **Greedy fails** for 0/1 knapsack and for shortest paths with negative edges.

## Dynamic programming
{{stat Algorithms|Dynamic programming}} {{lesson hashing}}
### Foundation
- **Recipe:** define the subproblem, write the recurrence with base cases, fill a table in dependency order, read the answer.
- **Classic problems:** longest common subsequence, 0/1 knapsack, matrix-chain multiplication, edit distance, coin change, longest increasing subsequence.
- **When to use:** overlapping subproblems and optimal substructure.
### Advancing
- **Complexities:** LCS and edit distance O(mn); 0/1 knapsack O(nW) (pseudo-polynomial); matrix-chain O(n³).
- **Space reduction:** keep only the previous row when a row depends only on the one before.
- **Memoisation vs tabulation:** the same recurrence, top-down with a cache versus bottom-up.
- **All-pairs shortest paths:** Floyd–Warshall is a DP in O(V³); Bellman–Ford is a DP on the number of edges.
- **Reading a DP question:** figure out what a table cell means from the recurrence given in the question, then compute the table by hand.

## Divide and conquer
{{stat Algorithms|Asymptotics & recurrences}} {{lesson algorithms}}
### Foundation
- **Pattern:** split into subproblems, solve recursively, combine. Examples: merge sort, quicksort, binary search, Strassen's matrix multiplication, finding the maximum subarray.
- **Cost** is analysed with the recurrence T(n) = aT(n/b) + f(n).
### Advancing
- **Merge sort** is Θ(n log n) in every case; **Strassen** multiplies matrices in about n^2.81 time (7 multiplications of half-size blocks).
- **Closest pair of points** and **median of medians** are further divide-and-conquer algorithms with O(n log n) and O(n) worst-case times.
- **Choosing the split:** unbalanced splits make the recursion deeper, which is why a bad quicksort pivot costs O(n²).

## Graph traversal and shortest paths
{{stat Algorithms|Graph traversal & shortest paths}} {{lesson algorithms}}
### Foundation
- **BFS** (queue) and **DFS** (stack or recursion) take O(V + E) with adjacency lists. BFS finds shortest paths in unweighted graphs.
- **Dijkstra:** shortest paths from one source when all weights are non-negative; O((V + E) log V) with a heap.
- **Bellman–Ford:** single source with negative edges allowed, O(VE); detects negative cycles.
- **Topological order** of a DAG from DFS finishing times.
### Advancing
- **DFS edge types** in directed graphs: tree, back (to an ancestor, means a cycle), forward, cross. A directed graph is acyclic iff DFS finds no back edge.
- **Shortest paths in a DAG** in O(V + E) by relaxing edges in topological order.
- **Strongly connected components** with two DFS passes; articulation points and bridges with DFS low-link values.
- **Floyd–Warshall** computes all pairs in O(V³).
- **Typical questions:** shortest distance after Dijkstra, the order in which vertices are discovered, the number of MSTs or shortest paths, effects of changing one edge weight.

## Practice questions with answers
**Complexity and recurrences**
1. Solve T(n) = 4T(n/2) + n.
2. Solve T(n) = T(n − 1) + n.
3. Solve T(n) = 2T(n/2) + n log n.
4. How many comparisons does binary search need, at most, on 100 sorted elements?

**Sorting and searching**
5. How many comparisons does quicksort with the last element as pivot make on an already sorted array of 10 elements?
6. What is the largest number of comparisons needed to merge sorted lists of 8 and 5 elements?

**Hashing**
7. A table of size 7 uses h(k) = k mod 7 and linear probing. After inserting 15, 22, 29, 8 in this order, where does 8 go?
8. For open addressing at load factor 0.5, roughly how many probes does an unsuccessful search need?

**Greedy, dynamic programming, divide and conquer**
9. Edges A–B 1, B–C 2, A–C 3, C–D 4, B–D 5. What is the weight of the minimum spanning tree?
10. Huffman coding for frequencies 5, 9, 12, 13, 16, 45: total weighted code length?
11. What is the length of a longest common subsequence of ABCBDAB and BDCABA?
12. 0/1 knapsack with capacity 7 and items (weight, value) = (1,1), (3,4), (4,5), (5,7). Maximum value?
13. Matrix chain: A is 10 × 20, B is 20 × 30, C is 30 × 40. Minimum scalar multiplications for ABC?

**Graphs**
14. Edges A–B 4, A–C 1, C–B 2, B–D 1, C–D 5. What is the shortest distance from A to D?
15. How many edges does a spanning tree of a connected graph with 10 vertices have, and how many rounds does Bellman–Ford need at most?

<details markdown="1"><summary>Answers</summary>

1. a = 4, b = 2, n^(log₂ 4) = n² beats f(n) = n: **Θ(n²)**.
2. **Θ(n²)**.
3. f(n) = n log n is only a log factor above n: **Θ(n log² n)**.
4. ⌊log₂ 100⌋ + 1 = 6 + 1 = **7**.
5. 9 + 8 + … + 1 = **45**.
6. 8 + 5 − 1 = **12**.
7. 15 → slot 1; 22 → slot 1 taken, slot 2; 29 → slots 1, 2 taken, slot 3; 8 → 1, 2, 3 taken: slot **4**.
8. 1/(1 − 0.5) = **2** probes.
9. Take 1, 2 and 4 (3 would form a cycle, 5 is not needed): **7**.
10. Merges: 14, 25, 30, 55, 100 sum to **224**.
11. **4** (for example BCBA).
12. Best is items of weight 3 and 4: value **9**.
13. (AB)C = 6000 + 12000 = **18,000**; A(BC) costs 32,000.
14. A–C–B–D = 1 + 2 + 1 = **4**.
15. **9** edges; at most 10 − 1 = **9** rounds.
</details>
