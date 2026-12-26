<!-- short: Parsing -->
<!-- subject: Compiler Design -->
<!-- subjectslug: compiler -->
<!-- weight: about 2.2 marks per paper for parsing, in 7 of 8 past papers -->
# Parsing: FIRST, FOLLOW and LL(1)

**Why it matters:** parsing was the biggest Compiler Design topic in 2022–2026. The syllabus lists lexical analysis, parsing and syntax-directed translation.

## 1. Where parsing fits
The scanner turns characters into tokens; the **parser** checks the token stream against the grammar and builds a parse tree; syntax-directed translation attaches meaning to the tree.

## 2. FIRST and FOLLOW
- **FIRST(α)** = the set of terminals that can begin a string derived from α (plus ε if α can derive the empty string).
- **FOLLOW(A)** = the set of terminals that can appear immediately after A in some derivation ($ is the end marker).

Rules:
1. FIRST(terminal) = {terminal}.
2. For A → X₁X₂…: add FIRST(X₁) minus ε; if X₁ can be ε, also FIRST(X₂), and so on. If all can be ε, add ε.
3. FOLLOW(start) contains $.
4. For A → αBβ: add FIRST(β) minus ε to FOLLOW(B); if β can be ε (or is empty), add FOLLOW(A) to FOLLOW(B).

**Worked example (classic expression grammar).**
E → T E′, E′ → + T E′ | ε, T → F T′, T′ → * F T′ | ε, F → ( E ) | id

| Symbol | FIRST | FOLLOW |
|---|---|---|
| E, T, F | ( , id | E: ) $ ; T: + ) $ ; F: * + ) $ |
| E′ | + , ε | ) $ |
| T′ | * , ε | + ) $ |

(Computed by a script that implements the rules above.)

## 3. LL(1)
A grammar is **LL(1)** if, for each non-terminal with productions A → α | β:
- FIRST(α) and FIRST(β) are disjoint, and
- if β can derive ε, then FIRST(α) and FOLLOW(A) are disjoint.
Then the parse table has at most one entry per cell and a predictive parser needs no backtracking. LL(1) grammars cannot be **left-recursive** or ambiguous.

**Table idea.** For A → α, put the production in cell [A, a] for each a in FIRST(α); if α can derive ε, put it in [A, b] for each b in FOLLOW(A).

## 4. Bottom-up parsing (LR family)
- Shift-reduce parsers build the tree from the leaves up. LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ LR(1) in power.
- **Shift-reduce conflict:** the parser cannot decide whether to shift or reduce. **Reduce-reduce conflict:** two reductions are possible.
- SLR uses FOLLOW sets to decide reductions; LR(1) uses precise lookaheads; LALR merges LR(1) states with the same core.
- Every LL(1) grammar is LR(1), but not the other way round.

## 5. Traps
- Forgetting to add $ to FOLLOW of the start symbol.
- Adding ε to FOLLOW sets (FOLLOW never contains ε).
- Declaring a grammar LL(1) while it is left recursive or has common prefixes.

## 6. Practice
1. For S → a S b | ε, compute FIRST(S) and FOLLOW(S).
2. Is S → a S | a LL(1)?

<details markdown="1"><summary>Answers</summary>

1. FIRST(S) = {a, ε}. FOLLOW(S) = {b, $}.
2. **No.** Both productions begin with a, so FIRST sets overlap (it needs left factoring).
</details>
