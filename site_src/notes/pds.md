# Notes: Programming and Data Structures

The syllabus: programming in C, recursion, arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps and graphs. This is the subject with the largest share of past-paper marks, and most of its numerical questions are "what does this program print".

## Programming in C
{{stat PDS|C programming (pointers, recursion, output)}} {{lesson c-pointers}}
### Foundation
- **Types and operators:** `int` (usually 32 bits), `char` (1 byte), `float`, `double`; integer division truncates; `%` takes the sign of the dividend; `&&`, `||` short-circuit.
- **Pointers:** `&x` is the address of x, `*p` the object p points to; `p + 1` moves by one **element**; `a[i]` is `*(a + i)`; an array name decays to a pointer to its first element.
- **Storage:** local variables on the stack, `static` variables keep their value between calls, global variables live for the whole program, `malloc` allocates on the heap.
- **Functions:** arguments are passed **by value**; to modify a caller's variable pass its address.
### Advancing
- **Evaluation order:** the order of evaluating function arguments and of operands in an expression is unspecified in C; a question that depends on it will state an assumption. `i = i++ + 1` is undefined behaviour.
- **Arrays:** row-major layout for `a[i][j]` (address = base + (i·columns + j)·size); `sizeof` of an array parameter inside a function is the pointer size.
- **Strings:** a C string ends with `'\0'`; `strlen` does not count it, `sizeof` of the array does.
- **Scope and shadowing:** an inner declaration hides an outer one; a block-local `int i` does not change the outer `i`.
- **Common pitfalls:** pointer to a local variable returned from a function (dangling), integer overflow, uninitialised variables, off-by-one in loops, `sizeof(int *)` vs `sizeof(int)`.

## Recursion
{{practice PDS|Recursion}}
{{stat PDS|C programming (pointers, recursion, output)}} {{lesson c-pointers}}
### Foundation
- **Parts:** a base case and a recursive case that moves towards it; each call gets its own stack frame.
- **Tracing:** write the call tree or a table of (call, returned value); evaluate from the base case upwards.
- **Examples:** factorial, Fibonacci, sum of digits, gcd (Euclid), binary search, tree traversals.
### Advancing
- **Cost of a recursive function:** write the recurrence (for example T(n) = T(n − 1) + O(1) is linear; T(n) = 2T(n − 1) + 1 is exponential) and solve it.
- **Stack depth:** the number of simultaneously active frames; deep recursion can overflow the stack.
- **Tail recursion** can be converted to a loop.
- **Mutual recursion and side effects** (printing before or after the recursive call changes the output order).

## Arrays, stacks and queues
{{stat PDS|Stacks & queues}} {{lesson data-structures}}
### Foundation
- **Array:** O(1) access by index; insertion or deletion in the middle costs O(n) shifts.
- **Stack (LIFO):** push, pop, peek; uses: expression evaluation, recursion, undo, balanced brackets.
- **Queue (FIFO):** enqueue, dequeue; circular array implementation uses (rear + 1) mod n; uses: scheduling, BFS.
- **Postfix evaluation:** push operands, apply operators to the top two items.
### Advancing
- **Counting stack outputs:** pushing 1, …, n in order, the number of obtainable pop sequences is the Catalan number (5 for n = 3, 14 for n = 4).
- **Queue with two stacks** and **stack with two queues**; amortised costs.
- **Deque and priority queue** variants; a priority queue is usually a heap.
- **Capacity puzzles:** with limited capacity, track the full and empty conditions precisely (overflow on a full stack, underflow on an empty one).
- **Circular queue full test:** with the rear/front convention that leaves one slot empty, full means (rear + 1) mod n = front.

## Linked lists
{{stat PDS|Linked lists}} {{lesson data-structures}}
### Foundation
- **Singly linked list:** each node has data and a next pointer; insertion at the head is O(1); search is O(n).
- **Doubly linked list:** previous and next pointers; deletion of a given node is O(1).
- **Circular lists** link the last node to the first.
### Advancing
- **Reversal** with three pointers in O(n) time and O(1) space.
- **Cycle detection** with a slow and a fast pointer; the middle node with the same trick.
- **Deleting a node given only a pointer to it** (singly linked): copy the next node's data into it and unlink the next node (fails for the last node).
- **Pointer code tracing:** draw the list and update boxes after each statement; watch the order of pointer assignments.

## Trees, binary search trees and heaps
{{stat PDS|Trees, BST, heaps}} {{lesson data-structures}}
### Foundation
- **Binary tree terms:** root, leaf, height (edges or nodes, as the question defines), depth, complete, full, perfect.
- **Traversals:** preorder (root, left, right), inorder (left, root, right), postorder, level order.
- **BST:** left < root < right; inorder gives sorted order; search, insert and delete take O(height).
- **Binary heap:** a complete binary tree in an array with the heap property; parent of i is ⌊i/2⌋, children 2i and 2i + 1 (1-based).
### Advancing
- **Counting:** a binary tree with n nodes has n + 1 null pointers; a full binary tree has one more leaf than internal nodes; the number of different binary trees (or BSTs) with n nodes is the Catalan number.
- **Reconstruction:** preorder (or postorder) with inorder identifies a binary tree; the preorder of a BST alone does.
- **BST deletion cases:** leaf, one child, two children (replace by inorder successor or predecessor).
- **Heaps:** insertion and extract in O(log n); build-heap in O(n); the maximum of a min-heap is at a leaf; heap sort is O(n log n).
- **Balanced trees:** AVL trees keep height O(log n) using rotations (balance factor within −1, 0, 1); an AVL tree of height h has at least F(h + 3) − 1 nodes.
- **Forms of questions:** which insertion order gives a complete tree, the height after a sequence of insertions, the array after heapify, the traversal printed by a given function.

## Graphs: representations
{{stat PDS|Arrays & hashing}} {{lesson algorithms}}
### Foundation
- **Adjacency matrix:** O(V²) space, O(1) edge test; **adjacency list:** O(V + E) space, good for sparse graphs.
- **Degrees and paths:** in a simple undirected graph the sum of degrees is 2E; the adjacency matrix is symmetric.
### Advancing
- **Matrix powers:** the (i, j) entry of Aᵏ counts walks of length k from i to j; the trace of A³ is six times the number of triangles in a simple undirected graph.
- **Choosing a representation:** dense graph or frequent edge tests favour the matrix; BFS and DFS in O(V + E) need lists.
- **Incidence matrix and edge list** are alternatives used in some algorithms (for example Kruskal sorts an edge list).

## Practice questions with answers
**C programming and recursion**
1. `int a[] = {1, 2, 3, 4}; int *p = a + 1; printf("%d", *(p + 2));` prints?
2. What does `printf("%d", 7/2 + 7%2 + (-7)/2);` print (C99, integer division truncates toward zero)?
3. A function has `static int c = 0; c++; return c;`. What does the third call return?
4. For `int f(int n) { return n <= 1 ? 1 : n * f(n - 1); }`, what is f(5), and how many frames are active at the deepest point?

**Stacks, queues, lists**
5. In how many different orders can the keys 1, 2, 3, 4, pushed in this order, be popped (pops may be interleaved with pushes)?
6. A circular queue array has 8 slots and uses the "one slot always empty" convention. How many items can it hold?
7. Write the postfix form of a * (b + c) - d.
8. Which time does deleting the last node of a singly linked list take if only the head pointer is kept?

**Trees and heaps**
9. Insert 40, 20, 60, 10, 30, 50, 70 into an empty BST. Give the preorder traversal and the height (in edges).
10. Insert 40, 30, 20, 10 one at a time into an empty min-heap. What is the array?
11. A full binary tree has 15 nodes. How many leaves?
12. A binary tree has 20 nodes. How many null child pointers?
13. How many different BSTs can be built from 5 distinct keys?
14. In a heap stored from index 1, what are the parent of node 13 and the children of node 5?
15. Insert 1, 2, 3, 4, 5, 6, 7 in this order into an AVL tree. What is the root and the height?

<details markdown="1"><summary>Answers</summary>

1. p points to a[1]; p + 2 is a[3]: **4**.
2. 3 + 1 + (−3) = **1**.
3. **3** (the static variable keeps its value).
4. f(5) = **120**; deepest point has **5** frames.
5. Catalan number C₄ = **14**.
6. **7**.
7. **a b c + * d −**.
8. **O(n)**: you must walk to the second-last node.
9. Preorder **40 20 10 30 60 50 70**; height **2**.
10. [40] → insert 30 and swap: [30, 40]; insert 20: [20, 40, 30]; insert 10 at position 4, swap with its parent (40) then with 20: **[10, 20, 30, 40]**.
11. A full binary tree has one more leaf than internal nodes: (15 + 1)/2 = **8**.
12. n + 1 = **21**.
13. Catalan C₅ = **42**.
14. Parent of 13 is ⌊13/2⌋ = **6**; children of 5 are **10 and 11**.
15. Root **4**, a perfect tree of height **2**.
</details>
