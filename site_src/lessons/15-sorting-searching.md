<!-- short: Sorting and searching -->
<!-- subject: Algorithms -->
<!-- subjectslug: algorithms -->
<!-- weight: sorting, searching and data-structure operations about 1.2 marks per paper, in 3 of 8 past papers -->
# Sorting and searching: comparison counts and bounds

**Why it matters:** the syllabus starts with "searching, sorting, hashing", and the numerical questions on it are about counting comparisons or swaps.

## 1. Searching
- **Linear search:** n comparisons in the worst case.
- **Binary search** on a sorted array of n elements: at most ⌊log₂ n⌋ + 1 comparisons in the worst case. For n = 1000 that is **10**.

## 2. Sorting algorithms at a glance
| Algorithm | Best | Average | Worst | Stable? | In place? |
|---|---|---|---|---|---|
| Insertion sort | n − 1 comparisons | n² | n² | yes | yes |
| Selection sort | n² | n² | n² | no | yes |
| Merge sort | n log n | n log n | n log n | yes | no (O(n) extra) |
| Quicksort | n log n | n log n | n² | no | yes |
| Heap sort | n log n | n log n | n log n | no | yes |
| Counting sort | n + k | n + k | n + k | yes | no |

- **Insertion sort** on an already sorted array makes n − 1 comparisons; on a reverse-sorted array it makes n(n − 1)/2.
- **Merge sort**, worst case on n = 2ᵏ elements: n·k − n + 1 comparisons; for n = 8 that is **17**.
- The number of swaps in **bubble sort** equals the number of **inversions** (pairs out of order).

## 3. Quicksort partition, step by step
Lomuto partition with the **last element** as pivot, on [4, 2, 7, 1, 9, 3] (pivot 3): scan from the left and swap each element ≤ pivot into the growing "small" region, then put the pivot after it. The result is **[2, 1, 3, 4, 9, 7]**, the pivot ends at index 2 (0-based) and 3 swaps are made (computed). Both halves are then sorted recursively. If the pivot is always the smallest or largest element (for example sorted input with a last-element pivot) the recursion is unbalanced and quicksort takes O(n²).

## 4. Lower bounds and selection
- Any comparison sort needs at least ⌈log₂ n!⌉ comparisons. For n = 5: log₂ 120 ≈ 6.9, so **7**.
- Finding the **maximum and minimum** together takes ⌈3n/2⌉ − 2 comparisons; for n = 8 that is **10**.
- Finding the **second smallest** takes n + ⌈log₂ n⌉ − 2 comparisons with a tournament; for n = 8 that is **9**.
- Finding the k-th smallest is O(n) on average with quickselect (and worst-case O(n) with median of medians).

## 5. Traps
- Using n log n for insertion sort's best case.
- Counting comparisons for merge sort with n not a power of 2 using the formula for powers of 2.
- Forgetting that quicksort is not stable.
- Mixing up swaps and comparisons.

## 6. Practice
1. Worst-case comparisons of binary search on 1,000,000 elements?
2. Minimum comparisons needed to sort 4 elements in the worst case?
3. How many comparisons does insertion sort make on an already sorted array of 50 elements?

<details markdown="1"><summary>Answers</summary>

1. ⌊log₂ 1,000,000⌋ + 1 = 19 + 1 = **20**.
2. ⌈log₂ 24⌉ = ⌈4.58⌉ = **5**.
3. n − 1 = **49**.
</details>
