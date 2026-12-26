<!-- short: Hashing and DP -->
<!-- subject: Algorithms -->
<!-- subjectslug: algorithms -->
<!-- weight: hashing about 0.5 and dynamic programming about 0.2 marks per paper, but Algorithms has grown recently -->
# Hashing, dynamic programming and greedy examples

**Why it matters:** hashing appeared in 3 of the 8 papers (2022–2026) and dynamic programming in 1, so these are lower-frequency topics, but both are named in the syllabus ("searching, sorting, hashing" and "greedy, dynamic programming and divide-and-conquer") and Algorithms marks grew in the latest papers.

## 1. Open addressing
The table has m slots. A key k probes slots h(k, 0), h(k, 1), … until it finds an empty one.
- **Linear probing:** (k mod m + i) mod m.
- **Quadratic probing:** (k mod m + i²) mod m.
- **Double hashing:** (h₁(k) + i·h₂(k)) mod m, for example h₂(k) = 1 + (k mod 10).

**Example.** m = 11, insert 18, 41, 22, 44, 59, 32, 31, 73 in this order. Slots used (computed):

| Key | Linear | Quadratic | Double (h₂ = 1 + k mod 10) |
|---|---|---|---|
| 18 | 7 | 7 | 7 |
| 41 | 8 | 8 | 8 |
| 22 | 0 | 0 | 0 |
| 44 | 1 | 1 | 5 |
| 59 | 4 | 4 | 4 |
| 32 | 10 | 10 | 10 |
| 31 | 9 | 9 | 9 |
| 73 | 2 | 5 | 1 |

Key 73 hashes to slot 7, which is taken. Linear probing walks 8, 9, 10, 0, 1 (all taken) and stops at **2**; quadratic probing tries 8, 0 and then 5; double hashing steps by 4 each time and reaches slot 1.

**Load factor** α = n/m. Under the uniform-hashing assumption an unsuccessful search in open addressing takes about 1/(1 − α) probes: **2** when α = 0.5. With chaining, a search takes about 1 + α/2 comparisons on average.

## 2. Dynamic programming recipe
1. Define the subproblem (what the table cell means).
2. Write the recurrence and the base cases.
3. Fill the table in an order where dependencies are ready.
4. Read the answer from the right cell.

**Worked results (all computed by a program):**
- **Longest common subsequence** of AGGTAB and GXTXAYB has length **4** (GTAB). Recurrence: if the last symbols match, 1 + LCS of the prefixes; otherwise the larger of dropping one symbol.
- **0/1 knapsack** with weights 1, 3, 4, 5, values 1, 4, 5, 7 and capacity 7: the best value is **9** (take weights 3 and 4).
- **Matrix-chain multiplication** for matrices 10×30, 30×5, 5×60: the cheapest order is (A₁A₂)A₃ with 10·30·5 + 10·5·60 = 1500 + 3000 = **4500** scalar multiplications.
- **Edit distance** between "kitten" and "sitting" is **3** (two substitutions and one insertion).

## 3. Greedy example: Huffman coding
Repeatedly merge the two smallest frequencies. For frequencies 5, 9, 12, 13, 16, 45 the merges cost 14, 25, 30, 55, 100, and the total weighted code length is 14 + 25 + 30 + 55 + 100 = **224**.

Greedy works when the problem has the greedy-choice property (Huffman, Kruskal, Prim). When it does not (0/1 knapsack), use dynamic programming.

## 4. Traps
- Forgetting the wrap-around (mod m) while probing.
- Using the wrong probe step (the i-th probe adds i, i² or i·h₂, not a running total).
- For DP, filling the table in the wrong order or mixing 0-based and 1-based indices.
- For 0/1 knapsack, using each item more than once (loop the capacity **downwards**).

## 5. Practice
1. In the table above, in which slot would linear probing put the next key if it also hashes to 7? (Use the linear column.)
2. What is the LCS length of "ABCBDAB" and "BDCABA"?
3. Expected probes for an unsuccessful search at load factor 0.75 (use 1/(1 − α))?

<details markdown="1"><summary>Answers</summary>

1. Slots 7 to 10 and 0 to 2 are taken (and 4). Probing from 7: 8, 9, 10, 0, 1, 2 are all taken, so the next free slot is **3**.
2. **4** (for example BCBA).
3. 1 / 0.25 = **4**.
</details>
