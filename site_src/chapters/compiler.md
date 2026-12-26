## Lexical analysis
### Tokens, patterns and lexemes
A **lexeme** is the actual text matched (`count`), a **token** is its category (identifier), a **pattern** is the rule (letter followed by letters or digits). The scanner uses regular expressions turned into a DFA.

### Maximal munch and counting tokens
The scanner takes the **longest** match: `a+++b` reads as `a`, `++`, `+`, `b`. Comments and white space are discarded.

**Worked example.** Count tokens in `if (x >= 10) y = y + 1;`: `if`, `(`, `x`, `>=`, `10`, `)`, `y`, `=`, `y`, `+`, `1`, `;` = 12. Lexical errors include illegal characters and unterminated strings; a missing semicolon is a *syntax* error.

## Parsing (top-down)
### FIRST and FOLLOW
- **FIRST(α):** the terminals that can begin a string derived from α (include ε if α can vanish).
- **FOLLOW(A):** the terminals that can follow A in some sentential form. Put $ in FOLLOW(start).

**Rules.** For A → αBβ, everything in FIRST(β) except ε goes into FOLLOW(B); if β can vanish, add FOLLOW(A) to FOLLOW(B).

**Worked example.** E → T E′, E′ → + T E′ | ε, T → id. FIRST(E) = {id}, FIRST(E′) = {+, ε}, FOLLOW(E) = {$}, FOLLOW(E′) = {$}, FOLLOW(T) = {+, $}.

### LL(1) condition and predictive parsing
A grammar is **LL(1)** if, for every pair of productions A → α | β, FIRST(α) and FIRST(β) are disjoint, at most one of them derives ε, and if β derives ε, FIRST(α) is disjoint from FOLLOW(A). The parsing table cell M[A, a] holds A → α if a is in FIRST(α), or if α derives ε and a is in FOLLOW(A). An LL(1) grammar is never ambiguous and never left-recursive.

**Removing left recursion:** A → Aα | β becomes A → βA′, A′ → αA′ | ε. **Left factoring** fixes common prefixes.

## Parsing (bottom-up)
### Shift–reduce parsing
A bottom-up parser reduces the input toward the start symbol by finding a **handle** (the right side of a production that, when replaced, leads to a rightmost derivation in reverse). Actions: shift, reduce, accept, error.

### LR(0), SLR(1), LALR(1), LR(1)
- **LR(0) item:** a production with a dot, such as E → E + · T.
- **Conflicts:** shift–reduce or reduce–reduce.
- **SLR(1)** reduces on tokens in FOLLOW(A); **LALR(1)** merges LR(1) states with the same core; **LR(1)** is the most powerful and has the most states.
- **Power:** LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ LR(1). The number of states: LR(0) = SLR(1) = LALR(1) ≤ LR(1).
- Every LL(1) grammar is LR(1). Operator precedence and associativity are encoded by the grammar structure (lower precedence closer to the start symbol).

## Syntax-directed translation
### Attributes and evaluation
**Synthesised** attributes depend on children; **inherited** attributes depend on parent or siblings. An **S-attributed** definition uses only synthesised attributes and can be evaluated during bottom-up parsing; an **L-attributed** definition's inherited attributes depend only on the parent and left siblings.

**Worked example.** E → E₁ + T { E.val = E₁.val + T.val }, with the input 2 + 3 gives val = 5. Postfix output: emit the operator after both operands.

## Runtime environments and intermediate code
### Activation records and scope
Each call pushes an **activation record** (parameters, return address, saved registers, locals). **Static (lexical) scope:** a name refers to the nearest enclosing declaration in the source text. **Dynamic scope:** the most recent binding on the call stack.

### Three-address code and flow graph
Three-address code has at most one operator per instruction: `t1 = b * c; t2 = a + t1`. A **basic block** is straight-line code with one entry and one exit. A **control-flow graph** links the blocks. Leaders: the first instruction, any jump target, and any instruction following a jump.

**Counting:** `x = a*b + c*d` needs 3 instructions and 3 temporaries (or 2 with reuse).

## Local optimisation and data-flow analysis
### Local optimisations
Constant folding, constant propagation, common-subexpression elimination, dead-code elimination, strength reduction (multiply by 2 → shift), loop-invariant code motion.

### Liveness and data-flow
A variable is **live** at a point if its current value may be used later. Backward analysis: live-in(B) = use(B) ∪ (live-out(B) − def(B)), and live-out(B) = union of the live-in of successors. **Reaching definitions** is a forward analysis (union at joins). **Available expressions** is forward with intersection at joins. Iterate until nothing changes (a fixed point). Register allocation colours an **interference graph**: two variables that are live together get different registers.
