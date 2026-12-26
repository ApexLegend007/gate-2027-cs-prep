<!-- short: Data flow and SDT -->
<!-- subject: Compiler Design -->
<!-- subjectslug: compiler -->
<!-- weight: intermediate code, optimisation and data flow about 1.9 and syntax-directed translation about 1.2 marks per paper -->
# Basic blocks, liveness and syntax-directed translation

**Why it matters:** intermediate code, optimisation and data-flow questions appeared in 7 of the 8 papers (2022–2026) and syntax-directed translation in 6. The 2027 syllabus lists "intermediate code generation, local optimisation, data flow analyses: constant propagation, liveness analysis, common sub expression elimination".

## 1. Basic blocks
A **basic block** is a straight run of three-address code with one entry (at the top) and one exit (at the bottom). To find the blocks, mark the **leaders**:
1. the first instruction;
2. every instruction that is the **target** of a jump;
3. every instruction that **immediately follows** a jump.
A block runs from one leader up to (but not including) the next.

**Example (computed).**
```
1: i = 0
2: s = 0
3: if i >= 10 goto 8
4: t = i * 4
5: s = s + t
6: i = i + 1
7: goto 3
8: print s
```
Leaders: 1 (first), 3 (target of the jump in 7), 8 (target of the jump in 3), and 4 (follows the jump in 3). The leaders are 1, 3, 4 and 8, so there are **4** basic blocks: [1–2], [3], [4–7] and [8].

## 2. Liveness analysis
A variable is **live** at a point if its current value may be used later before being redefined. It is a **backward** analysis:

live-out(B) = union of live-in(S) over the successors S of B
live-in(B) = use(B) ∪ (live-out(B) − def(B))

**Example (computed).** B1 defines x, y, z, w; B2 defines z from x and y; B3 defines w from x; B4 uses z and w. B1 branches to B2 or B3, both go to B4.

| Block | live-in | live-out |
|---|---|---|
| B4 | {z, w} | ∅ |
| B2 | {x, y, w} | {z, w} |
| B3 | {x, z} | {z, w} |
| B1 | ∅ | {x, y, z, w} |

Iterate until nothing changes. Live-in of the entry block should be empty if every variable is initialised.

## 3. Other optimisations
- **Common subexpression elimination** is a **forward** analysis (available expressions): an expression is available if every path computes it and no operand changes afterwards.
- **Constant propagation:** replace a variable by its known constant value, then fold constants.
- **Dead code elimination:** remove assignments to variables that are not live afterwards.

## 4. Syntax-directed translation
A **syntax-directed definition (SDD)** attaches attributes to grammar symbols. **Synthesized** attributes are computed from the children; **inherited** attributes come from the parent or siblings. An **S-attributed** SDD uses only synthesized attributes (evaluated bottom-up while parsing); an **L-attributed** SDD also allows inherited attributes that depend on the parent and on siblings to the left.

**Example.** For the grammar E → E + T | T, T → T * F | F, F → num with rules E.val = E₁.val + T.val, T.val = T₁.val * F.val, F.val = num.lexval, the string 3 + 4 * 2 evaluates to 3 + (4 × 2) = **11**, because * is lower in the parse tree and is evaluated first.

## 5. Traps
- Forgetting the instruction **after** a conditional jump when listing leaders.
- Running liveness forward instead of backward.
- Treating a use and a definition in the same instruction wrongly: in x = x + 1, x is **used before** it is defined.
- Mixing up synthesized and inherited attributes.

## 6. Practice
1. A program has 12 instructions with jumps at instructions 4 (to 9) and 10 (to 2). How many leaders does it have (assume instruction 11 exists)?
2. In block B: `a = b + c; d = a + e`, what are use(B) and def(B)?

<details markdown="1"><summary>Answers</summary>

1. Leaders: 1, 9 (target of the jump in 4), 5 (follows the jump in 4), 2 (target of the jump in 10), 11 (follows the jump in 10): that is **5** leaders {1, 2, 5, 9, 11}.
2. use(B) = {b, c, e} (a is defined before it is used in the block) and def(B) = {a, d}.
</details>
