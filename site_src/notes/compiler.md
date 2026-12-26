# Notes: Compiler Design

The syllabus: lexical analysis, parsing, syntax-directed translation, runtime environments, intermediate code generation, local optimisation, and data-flow analyses (constant propagation, liveness, common subexpression elimination).

## Lexical analysis
{{stat Compiler|Lexical analysis}} {{lesson lexical-runtime}}
### Foundation
- **Tokens, patterns and lexemes:** a token class (identifier), its pattern (a regular expression) and the actual text matched (the lexeme).
- **Maximal munch:** take the longest possible match; ties go to the pattern listed first.
- **Implementation:** regular expressions become an NFA, then a DFA; the scanner runs the DFA.
### Advancing
- **Counting tokens in a code fragment** (do not count white space or comments; multi-character operators are single tokens).
- **Lookahead and buffering;** the symbol table stores names with their attributes and is shared by later phases.
- **Errors found here:** illegal characters and malformed numbers; a missing semicolon is a syntax error, not a lexical one.

## Parsing (top-down)
{{stat Compiler|Parsing (LL/LR/FIRST/FOLLOW)}} {{lesson parsing-first-follow}}
### Foundation
- **FIRST(α):** the terminals that can begin a string derived from α (add ε if α can vanish). **FOLLOW(A):** the terminals that can come right after A in some sentential form (add $ for the start symbol).
- **LL(1) condition:** for A → α | β, FIRST(α) and FIRST(β) are disjoint, at most one of them derives ε, and if β derives ε then FIRST(α) and FOLLOW(A) are disjoint.
- **Removing left recursion:** A → Aα | β becomes A → βA′, A′ → αA′ | ε. **Left factoring** removes a common prefix.
### Advancing
- **Predictive parsing table:** place A → α in row A under each terminal of FIRST(α) (and under FOLLOW(A) if α derives ε); two entries in a cell means the grammar is not LL(1).
- **An LL(1) grammar is never ambiguous or left-recursive.**
- **Recursive descent** implements each variable as a procedure; a left-recursive rule makes it loop forever.
- **Computing FIRST and FOLLOW:** iterate until nothing changes; the common mistake is to forget propagating FOLLOW through a nullable suffix.

## Parsing (bottom-up)
{{stat Compiler|Parsing (LL/LR/FIRST/FOLLOW)}} {{lesson parsing-first-follow}}
### Foundation
- **Shift–reduce parsing:** a stack and an input; shift moves a symbol onto the stack, reduce replaces a handle (the right side of a production) by its left side. The result is a rightmost derivation in reverse.
- **LR(0) items** (A → α · β) and the canonical collection of item sets drive the parser. **Parsers:** LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ LR(1) in power.
- **Conflicts:** shift–reduce and reduce–reduce.
### Advancing
- **SLR(1):** reduce A → α only on terminals in FOLLOW(A); LR(1) uses a finer look-ahead per item, and LALR(1) merges LR(1) states with the same core (it can add reduce–reduce conflicts but never shift–reduce ones).
- **State counts:** SLR(1), LALR(1) and LR(0) automata have the same number of states; canonical LR(1) can have more.
- **Every LL(1) grammar is LR(1)** but not conversely; an ambiguous grammar is never LR(1).
- **Precedence and associativity** resolve conflicts for expression grammars (shift if the operator binds tighter, reduce otherwise).
- **Parsing a string:** write the stack, input and action in a table; check against a handle at each step.

## Syntax-directed translation
{{stat Compiler|Syntax-directed translation}} {{lesson compiler-dataflow}}
### Foundation
- **Attributes:** **synthesised** attributes are computed from children; **inherited** attributes from the parent or siblings. An **S-attributed** definition uses only synthesised attributes and fits bottom-up parsing; an **L-attributed** definition also allows inherited ones that depend on the left siblings and fits top-down parsing.
- **Evaluation:** build the parse tree, then evaluate attributes in a dependency order.
### Advancing
- **Translation schemes** put semantic actions in the right-hand sides; where an action sits decides when it runs.
- **Typical questions:** the value computed for an expression, the number of times a particular action runs, or whether a definition is S- or L-attributed.
- **Postfix and tree output** for expressions as examples of translation.

## Runtime environments and intermediate code
{{stat Compiler|Runtime environments / symbol table}} {{lesson lexical-runtime}}
### Foundation
- **Activation records** hold parameters, return address, saved registers, locals and links; frames live on a stack.
- **Static vs dynamic scope;** parameter passing by value, reference, copy-restore and name.
- **Intermediate code:** three-address code (x = y op z), quadruples, triples; a **basic block** is straight-line code with one entry and one exit.
### Advancing
- **Counting:** the number of temporaries or instructions generated for an expression, and the number of basic blocks (find the leaders: the first instruction, every jump target, and every instruction after a jump).
- **Control-flow graph:** nodes are basic blocks and edges are possible jumps; loops appear as back edges.
- **Register allocation** by graph colouring: variables that are live at the same time interfere and need different registers.

## Local optimisation and data-flow analysis
{{stat Compiler|Intermediate code, optimisation, data flow}} {{lesson compiler-dataflow}}
### Foundation
- **Local optimisations:** constant folding, common-subexpression elimination, copy propagation, dead-code elimination, strength reduction.
- **Liveness:** a variable is live at a point if its current value may be used later. **Constant propagation** tracks variables with known constant values.
### Advancing
- **Data-flow equations:** reaching definitions are a forward may-analysis (out = gen ∪ (in − kill), in = union of the predecessors' out); live variables are a backward may-analysis (in = use ∪ (out − def)); available expressions are a forward **must** analysis (in = intersection).
- **Iterate to a fixed point;** the order of visiting blocks changes the speed, not the result.
- **Typical questions:** the live variables at a point, the number of registers needed, the value of a variable after constant propagation, the expressions available at a block entry.

## Practice questions with answers
**Lexical analysis and parsing**
1. How many tokens are in `a = b * (c + 10);`?
2. Remove the left recursion from A → Aa | b.
3. For E → T E′, E′ → + T E′ | ε, T → id: give FIRST(E′), FOLLOW(E), FOLLOW(T).
4. Is S → aS | a an LL(1) grammar? Why?
5. Which has more power: SLR(1) or LALR(1)? And the number of states in their automata?
6. How many LR(0) items does the production A → X Y Z give?

**Syntax-directed translation and runtime**
7. A definition that uses only synthesised attributes is called what, and which parser fits it?
8. With int x = 1; void f() { print(x); } void g() { int x = 2; f(); }, what does g() print under static scope and under dynamic scope?

**Optimisation and data flow**
9. Count the basic blocks: 1 x = 0; 2 i = 0; 3 if i ≥ 5 goto 7; 4 x = x + i; 5 i = i + 1; 6 goto 3; 7 print x.
10. After constant propagation of x = 3; y = x + 2; z = y \* x, what is z?
11. Which of these are forward analyses: reaching definitions, live variables, available expressions? Which is a "must" analysis?
12. For a = 1; b = 2; c = a + b; d = c \* 2; print d, what is the maximum number of simultaneously live variables?

<details markdown="1"><summary>Answers</summary>

1. a, =, b, \*, (, c, +, 10, ), ; = **10**.
2. **A → b A′, A′ → a A′ | ε**.
3. FIRST(E′) = {+, ε}; FOLLOW(E) = {$}; FOLLOW(T) = {+, $}.
4. **No**: both alternatives start with a, so the first symbol cannot choose between them; left-factor it to S → aS′, S′ → S | ε.
5. LALR(1) is more powerful; both have the **same number of states**.
6. **4** items: A → ·XYZ, X·YZ, XY·Z, XYZ·.
7. An **S-attributed** definition; it fits **bottom-up** (LR) parsing.
8. **1** under static scope, **2** under dynamic scope.
9. Leaders are 1, 3, 4 and 7: blocks {1,2}, {3}, {4,5,6}, {7} = **4**.
10. y = 5, z = 5 × 3 = **15**.
11. Reaching definitions and available expressions are forward; live variables is backward. Available expressions is the **must** (intersection) analysis.
12. a and b are live together after line 2, and no more than two are ever live: **2**.
</details>
