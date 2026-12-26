## Programming in C
### Types, sizes and operators
Typical sizes on a 32/64-bit GATE machine: `char` 1 byte, `short` 2, `int` 4, `float` 4, `double` 8, pointers 4 or 8 bytes (use what the question says).

- **Integer division truncates toward zero:** `7/2 = 3`, `-7/2 = -3`. `%` takes the sign of the left operand: `-7 % 3 = -1`.
- **Integer promotion:** `char` and `short` become `int` in expressions.
- **Mixed types:** if one side is `float`/`double`, the other converts. `5/2*1.0 = 2.0` but `5/2.0 = 2.5`.
- **Signed overflow** is undefined; unsigned wraps modulo 2ⁿ.
- **Bitwise:** `&`, `|`, `^`, `~`, `<<`, `>>`. `x << k` multiplies by 2ᵏ. `x & (x-1)` clears the lowest set bit, so a loop of it counts set bits.
- **Logical operators short-circuit:** in `a && b`, `b` is skipped if `a` is 0.

**Worked example.** `int x = 5; printf("%d", x++ + ++x);` is undefined behaviour (two modifications of `x` with no sequence point). GATE avoids it, but if it appears, the intended answer is usually flagged "compiler dependent".

### Pointers
A pointer holds an address. `*p` is the value at that address, `&x` the address of `x`.

- **Pointer arithmetic is scaled:** `p + 1` moves by `sizeof(*p)` bytes. For `int *p` at address 1000, `p + 3` is 1012.
- **Array and pointer:** `a[i]` means `*(a + i)`. `a` as an expression is the address of `a[0]`, but `sizeof(a)` is the whole array.
- **Pointer difference** is in elements, not bytes: `&a[5] - &a[2] = 3`.
- **Pointer to pointer:** `int **pp = &p;` then `**pp` is the `int`.
- **Precedence:** `*p++` means `*(p++)` (use the value, then advance). `(*p)++` increments the value. `++*p` increments the value first.

**Worked example.**
```c
int a[] = {10, 20, 30, 40};
int *p = a;
printf("%d ", *p++);   /* prints 10, then p points to 20 */
printf("%d ", *p);     /* prints 20 */
printf("%d ", ++*p);   /* the 20 becomes 21, prints 21 */
```
Output: `10 20 21`. Putting all three in one `printf` would leave the order unspecified, so avoid that when you trace.

### Storage classes, scope and lifetime
- **auto (local):** created at function entry, destroyed at exit; uninitialised values are garbage.
- **static local:** one copy for the whole run, initialised once, keeps its value between calls.
- **global:** visible to the whole file, lifetime is the whole run, defaults to 0.
- **register:** a hint; you cannot take its address.
- **Inner declarations shadow outer ones:** the inner `x` hides the outer `x` only inside its block.

**Worked example.**
```c
int f(void){ static int c = 0; c++; return c; }
```
Three calls return 1, 2, 3. If `c` were not `static`, each call would return 1.

### Functions, parameter passing and evaluation order
C passes **by value**. To change the caller's variable, pass its address. A swap that takes `int a, int b` swaps copies only. Arrays decay to pointers when passed, so a function can modify the caller's array.

- **Evaluation order of function arguments** is unspecified.
- **Macro pitfalls:** `#define SQ(x) x*x` gives `SQ(a+1) = a+1*a+1`. Parenthesise everything.
- **Recursion** uses a stack frame per call. The frame holds parameters, the return address and locals.

### Arrays and strings
- `int a[5]` has indexes 0 to 4, and C does not check bounds.
- **2-D array** `int a[R][C]` is stored row by row (row-major). Address of `a[i][j]` = base + (i × C + j) × size.
- **Strings** are `char` arrays ending in `'\0'`. `"abc"` needs 4 bytes. `strlen` does not count the terminator; `sizeof` of an array does.
- `char s[] = "hi"` is a modifiable copy; `char *s = "hi"` points to a read-only literal.
- **Copy loops:** `while (*d++ = *s++);` copies including the terminator.

**Worked example.** `int a[3][4]`, base 2000, `int` 4 bytes. `&a[2][1]` = 2000 + (2 × 4 + 1) × 4 = 2036.

### Common pitfalls checklist
1. Off-by-one in loops (`<=` vs `<`).
2. `=` vs `==` in conditions.
3. Missing `break` in `switch` causes fall-through.
4. A semicolon after `for(...)` or `if(...)` makes the body empty.
5. Integer division and mixed types.
6. Dangling pointers: returning the address of a local variable.
7. Uninitialised locals.
8. `sizeof` on a pointer parameter gives the pointer size, not the array size.

## Recursion
### Tracing a recursive function
Draw the **call tree**. Each node is a call with its arguments; the value flows back up. Write the base case first.

**Worked example.** `f(n) = (n <= 1) ? 1 : f(n-1) + f(n-2)`. `f(4)`: f(3) + f(2). f(3) = f(2) + f(1) = (f(1) + f(0)) + 1 = 3. f(2) = 2. So f(4) = 5. The number of calls grows like Fibonacci, exponentially.

### Cost of a recursive function
Write a recurrence for the work, then solve it. `T(n) = T(n-1) + c` gives O(n). `T(n) = 2T(n-1) + c` gives O(2ⁿ). `T(n) = T(n/2) + c` gives O(log n). `T(n) = 2T(n/2) + n` gives O(n log n).

**Stack depth** is the deepest chain of pending calls, not the total number of calls. For `f(n) = f(n-1)+...` the depth is n; for the Fibonacci tree above it is also n, even though there are ~φⁿ calls.

### Tail recursion and side effects
A call is a **tail call** if nothing remains to do after it returns. A compiler can reuse the frame, so it runs in O(1) stack. `return f(n-1)` is a tail call; `return n * f(n-1)` is not.

With global or static variables or pointer arguments, output order matters: print before the recursive call and you get pre-order; print after and you get post-order.

**Worked example.** `void p(int n){ if(n>0){ printf("%d ", n); p(n-1); printf("%d ", n);} }` with `p(3)` prints `3 2 1 1 2 3`.

## Arrays, stacks and queues
### Stack and queue operations
- **Stack (LIFO):** push, pop, top. All O(1) with an array or a linked list.
- **Queue (FIFO):** enqueue at the rear, dequeue at the front.
- **Circular queue** of size n: next = (i + 1) mod n. To tell full from empty, either keep a count or leave one slot unused: **full** when (rear + 1) mod n == front, **empty** when front == rear.

### Postfix, infix and expression evaluation
Evaluate postfix with a stack: push numbers; on an operator, pop two (the first popped is the right operand), apply, push the result.

**Worked example.** `5 1 2 + 4 * + 3 -`: push 5, 1, 2. `+` pops 2 and 1 and pushes 3. Push 4. `*` gives 12. `+` gives 5 + 12 = 17. Push 3. `-` gives 17 − 3 = 14.

**Infix to postfix:** an operator stack plus precedence; pop operators of higher or equal precedence (for left-associative operators) before pushing the new one.

### Counting stack outputs and two-stack queues
- With input 1, 2, …, n pushed in order, the number of distinct pop orders is the Catalan number C(2n, n)/(n+1). For n = 3 it is 5; for n = 4 it is 14. For n = 3, 3 1 2 is **not** possible.
- **Queue from two stacks:** push to stack A; to dequeue, if stack B is empty move everything from A to B, then pop B. Each element moves at most twice, so the amortised cost per operation is O(1).
- **Stack from two queues:** push is O(1), pop O(n) (or the reverse).

## Linked lists
### Operations and costs
- **Singly linked:** insert at head O(1); insert after a given node O(1); delete a given node needs its predecessor, so O(n) to find it; search O(n).
- **Doubly linked:** each node has `prev` and `next`, so deleting a known node is O(1).
- **Circular:** the last node points to the first. A circular list with a tail pointer gives O(1) insertion at both ends.

### Reversal and cycle detection
**Reverse** with three pointers:
```c
Node *prev = NULL, *cur = head;
while (cur) { Node *nxt = cur->next; cur->next = prev; prev = cur; cur = nxt; }
head = prev;
```
**Cycle detection (Floyd):** a slow pointer moves 1 step and a fast pointer 2 steps. If they meet, there is a cycle. O(n) time, O(1) space.

### Deleting a node given only a pointer to it
Copy the next node's data into this node, then unlink the next node. This works for every node except the tail.

### Pointer-code tracing
Draw boxes and arrows and execute statement by statement. Watch the order of `p->next = ...` assignments: overwriting `next` before saving it loses the rest of the list.

## Trees, binary search trees and heaps
### Terms, traversals and counting
Height of a single node is 0 (or 1, if the question says so; read it). A binary tree with n nodes has at least ⌈log₂(n+1)⌉ − 1 height and at most n − 1.

- **Inorder:** left, root, right. **Preorder:** root, left, right. **Postorder:** left, right, root.
- Inorder of a BST is the sorted order.
- **Reconstruction:** inorder plus preorder (or postorder) fixes the tree. Preorder plus postorder alone does not, in general.
- **Counting:** the number of binary trees with n nodes is the Catalan number C(2n, n)/(n+1). For n = 3 it is 5.
- A full binary tree with L leaves has L − 1 internal nodes. A binary tree with n₀ leaves and n₂ nodes of degree 2 satisfies n₀ = n₂ + 1.

**Worked example.** Preorder A B D E C, inorder D B E A C. Root is A. Left subtree has D B E (inorder), right has C. Preorder of left is B D E, so B is its root, D to its left, E to its right. Postorder: D E B C A.

### BST insertion, search and deletion
Search, insert and delete cost O(h). Insert goes to a leaf position following the comparisons. **Delete:** a leaf is removed; a node with one child is replaced by that child; a node with two children is replaced by its inorder successor (smallest in the right subtree) or predecessor, which is then removed. Inserting sorted keys gives a chain of height n − 1.

### Heaps
A binary heap is a complete binary tree stored in an array. Node i has children 2i and 2i + 1, parent ⌊i/2⌋ (1-indexed).

- **Insert:** add at the end, bubble up. O(log n).
- **Delete-min (or max):** move the last to the root, sift down. O(log n).
- **Build-heap** by sifting down from n/2 to 1 costs O(n), not O(n log n).
- Heap of n nodes has height ⌊log₂ n⌋. There are at most ⌈n/2^(h+1)⌉ nodes of height h.
- Minimum in a max-heap is at a leaf, so finding it takes O(n).

### Balanced trees
**AVL:** the balance factor (height of left − height of right) of every node is −1, 0 or 1. Height is O(log n). Rotations (LL, RR, LR, RL) restore balance after an insert or delete. The minimum number of nodes N(h) of an AVL tree of height h satisfies N(h) = N(h−1) + N(h−2) + 1.

## Graphs: representations
### Matrix and list
- **Adjacency matrix:** n × n, O(n²) space, edge test O(1), listing neighbours O(n).
- **Adjacency list:** O(n + e) space, listing neighbours proportional to degree, edge test O(degree).
- **Sparse graphs** (e ≈ n) suit lists; **dense** (e ≈ n²) suit matrices.

### Degrees, paths and matrix powers
Undirected: sum of degrees = 2e. Directed: sum of in-degrees = sum of out-degrees = e. Entry (i, j) of Aᵏ is the number of walks of length k from i to j.

**Worked example.** For a triangle (3 nodes, all connected), A² has diagonal entries 2 (each node has 2 walks of length 2 returning to itself) and off-diagonal entries 1.

## Recursion
### Parts
Every recursive function has a **base case** (stops recursion), a **recursive case** (calls itself on a smaller input) and progress toward the base case. Missing or unreachable base case gives infinite recursion and a stack overflow.

### Examples
`gcd(a, b) = b == 0 ? a : gcd(b, a % b)`: gcd(48, 18) → gcd(18, 12) → gcd(12, 6) → gcd(6, 0) = 6. Power: `pow(x, n) = n == 0 ? 1 : x * pow(x, n−1)` takes n calls; squaring halves n each time: O(log n). Sum of digits, binary representation and Hanoi (2ⁿ − 1 moves) are other staples.

## Arrays, stacks and queues
### Capacity puzzles
A stack in an array of size n is full when top = n − 1. Two stacks sharing one array grow from opposite ends and overflow only when top₁ + 1 = top₂, so each can use the free space. A circular queue of n slots stores at most n − 1 items if you use the "one empty slot" rule.

## Trees, binary search trees and heaps
### BST
For every node, keys in the left subtree are smaller and keys in the right subtree larger. Inorder traversal lists keys in order. Building from a sequence: insert left to right. Height depends on the insertion order: sorted input gives a chain of height n − 1, while a balanced order gives height about log₂ n. Different orders can give the same tree.

### Forms of questions
Typical forms: give traversals and ask for another; count trees; height after inserting a sequence; number of comparisons to search; heap after insertions or deletions; position of the k-th smallest. Draw the structure each time, never guess.

## Graphs: representations
### Choosing a representation
Choose by what you do most. Many edge look-ups on a dense graph: adjacency matrix. Walking neighbours on a sparse graph (BFS, DFS): adjacency list. Listing all edges: edge list. For n = 1,000 vertices and 5,000 edges, a matrix holds 1,000,000 cells and a list about 11,000 entries.
