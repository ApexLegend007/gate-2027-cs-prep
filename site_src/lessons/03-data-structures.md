<!-- short: Data structures -->
<!-- subject: Programming and Data Structures -->
<!-- subjectslug: pds -->
<!-- weight: trees and heaps about 3.2, stacks and queues 1.0, linked lists 0.5 marks per paper -->
# Stacks, queues, linked lists, trees and heaps

**Why it matters:** trees, BSTs and heaps appeared in all 8 papers from 2022 to 2026, and stacks and queues in 4. The syllabus lists "arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs".

## 1. Stacks and queues
- **Stack:** last in, first out (push and pop at the top). **Queue:** first in, first out (enqueue at the rear, dequeue at the front).
- **Possible pop orders.** Push 1, 2, 3 in this order, with pops allowed at any time. The possible output sequences are 123, 132, 213, 231 and 321: **5** of the 6 permutations (312 is impossible). In general the count is the Catalan number: 1, 2, 5, 14, … (I enumerated these by program).
- **Postfix evaluation:** scan left to right, push numbers, and on an operator pop two operands (the first popped is the right operand). `5 3 + 2 *` gives **16**; `2 3 4 * + 5 -` gives **9**.
- **Infix to postfix:** operators with higher precedence leave the stack first. a + b * c − d becomes `a b c * + d -`.
- A queue can be built from two stacks (amortised O(1) per operation), and a stack from two queues.

## 2. Linked lists
- Deleting a node given only a pointer to it takes O(1) in a doubly linked list and O(n) in a singly linked list (you must find the previous node), unless you copy the next node's data.
- Reversing a singly linked list uses three pointers (previous, current, next) and takes O(n) time with O(1) extra space.
- A cycle can be detected with a slow and a fast pointer.
- Inserting at the head is O(1); at the tail it is O(1) only if you keep a tail pointer.

## 3. Binary trees and BSTs
Insert 50, 30, 70, 20, 40, 60, 80 into an empty BST. The traversals are (computed):
- **Preorder** (root, left, right): 50 30 20 40 70 60 80
- **Inorder** (left, root, right): 20 30 40 50 60 70 80 (always sorted for a BST)
- **Postorder** (left, right, root): 20 40 30 60 80 70 50
- **Level order:** 50 30 70 20 40 60 80

Facts to remember:
- A binary tree of height h (edges) has at most 2^(h+1) − 1 nodes; for h = 3 that is **15**.
- In a **full** binary tree (every node has 0 or 2 children), leaves = internal nodes + 1. With 7 internal nodes there are **8** leaves.
- The number of different BSTs on n distinct keys is the Catalan number: **14** for n = 4.
- A preorder sequence alone identifies a BST uniquely (insert the keys in that order); preorder plus inorder identifies any binary tree.
- BST search, insert and delete take O(height): O(log n) when balanced, O(n) in the worst case.

## 4. Binary heaps
A heap is a complete binary tree stored in an array. With 1-based indexing, the parent of i is ⌊i/2⌋ and its children are 2i and 2i + 1. Insertion sifts up in O(log n); `extract-min` sifts down in O(log n); **building** a heap from n items takes O(n). The maximum of a min-heap is always at a leaf, so it is among the leaves (positions ⌊n/2⌋ + 1 to n).

## 5. Traps
- Mixing up preorder, inorder and postorder when the tree is drawn.
- Counting height in nodes when the question counts edges (or the reverse).
- Forgetting that heap operations keep the tree **complete**, not sorted.
- Using the wrong operand order for − and / in postfix evaluation.

## 6. Practice
1. How many leaves does a full binary tree with 12 internal nodes have?
2. How many different output sequences can be produced by pushing 1, 2, 3, 4 in order through a stack?
3. Evaluate the postfix expression `6 2 / 3 + 4 *`.

<details markdown="1"><summary>Answers</summary>

1. 12 + 1 = **13**.
2. The Catalan number C₄ = **14**.
3. 6 / 2 = 3, 3 + 3 = 6, 6 × 4 = **24**.
</details>
