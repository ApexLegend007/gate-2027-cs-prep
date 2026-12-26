## Regular languages: finite automata and regular expressions
### DFA and NFA
A **DFA** has states, an alphabet, one transition for each (state, symbol), a start state and accepting states. An **NFA** may have several or no transitions per symbol (and ε-moves). They accept the same languages (the regular ones), but converting an NFA with n states can need up to **2ⁿ** DFA states.

**Subset construction:** each DFA state is a set of NFA states; start with the ε-closure of the start state; for each symbol, take the union of moves.

### Building DFAs
Think of each state as "what I still need to remember".
- **Strings ending in 01:** track the longest suffix that is a prefix of 01. 3 states.
- **Number of 1s divisible by k:** k states (counter mod k).
- **Binary numbers divisible by k:** k states (state = value mod k; reading bit b goes to (2r + b) mod k).
- **Strings with at least one a and at least one b:** product of "seen a" and "seen b", 4 states.
- **Complement:** swap accepting and non-accepting states of a **complete DFA**.

**Worked example.** Binary numbers divisible by 3: states 0, 1, 2 (remainder). Transitions: from r reading bit b go to (2r + b) mod 3. Start and accept at 0. The string 110 (= 6): 0 → 1 → (2+1) mod 3 = 0 → 0. Accepted.

### Minimisation and standard counts
Two states are **equivalent** if no string tells them apart. Minimise by splitting the groups of {accepting, non-accepting} until stable. The minimal DFA is **unique** up to renaming. Standard counts: the minimal DFA for "contains the substring w" has |w| + 1 states; for "length divisible by k" it has k; for "the n-th symbol from the end is 1" it has 2ⁿ states.

### Regular expressions and closure
Operations: union (+ or |), concatenation, Kleene star. Regular languages are closed under union, intersection, complement, concatenation, star, reversal, difference and homomorphism. Decision problems (emptiness, finiteness, membership, equivalence) are all decidable for regular languages.

### Pumping lemma
If L is regular, there is a length p such that every string w in L with |w| ≥ p can be split w = xyz with |xy| ≤ p, |y| ≥ 1, and xyⁱz in L for every i ≥ 0. It is used only to **prove a language is not regular**.

**Worked example.** L = {aⁿbⁿ}: take w = aᵖbᵖ. Then y is all a's, so xy²z has more a's than b's and is not in L. So L is not regular.

## Context-free grammars and pushdown automata
### CFG, derivations and ambiguity
A CFG has variables, terminals, productions and a start symbol. A derivation builds a string; a parse tree shows its structure. A grammar is **ambiguous** if some string has two parse trees (or two leftmost derivations). Ambiguity belongs to the grammar; **inherent ambiguity** belongs to the language (every grammar for it is ambiguous).

### PDAs
A PDA is a finite automaton with a stack. Nondeterministic PDAs accept exactly the CFLs. **Deterministic PDAs are strictly weaker** (palindromes w wᴿ need nondeterminism).

**Examples.** {aⁿbⁿ}: push a on each a, pop on each b. {aⁿbⁿcⁿ} is **not** context-free. {aⁿbᵐcⁿ} is context-free (match a with c, b free); {aⁿbⁿcⁿ} needs two counts.

### Closure and normal forms
CFLs are closed under union, concatenation, star and reversal, **not** closed under intersection or complement. The intersection of a CFL with a **regular** language is a CFL. **Chomsky normal form:** every production is A → BC or A → a. **Greibach:** A → aα. A CNF derivation of a string of length n takes exactly 2n − 1 steps.

### Pumping lemma for CFLs
Every long string z splits into uvwxy with |vwx| ≤ p, |vx| ≥ 1, and uvⁱwxⁱy in L for all i ≥ 0. Used to show a language is not context-free, for instance {aⁿbⁿcⁿ} and {ww}.

## The Chomsky hierarchy and language classes
### Hierarchy and machines
| Type | Grammar | Machine |
|---|---|---|
| 3 | Regular | Finite automaton |
| 2 | Context-free | Pushdown automaton |
| 1 | Context-sensitive | Linear bounded automaton |
| 0 | Unrestricted | Turing machine |

Regular ⊂ DCFL ⊂ CFL ⊂ context-sensitive ⊂ recursive ⊂ recursively enumerable.

### Quick tests
- One counter: **regular** only if the counted quantity is bounded; otherwise context-free ({aⁿbⁿ}).
- Two or three correlated counters (aⁿbⁿcⁿ), or copying (ww): **not context-free**.
- Unbounded comparison with a remainder, e.g. {aⁿbᵐ | n ≠ m}: context-free.
- The closure table: regular is closed under all the usual operations; CFL is not under intersection and complement; recursive languages are closed under complement and intersection; r.e. languages are not closed under complement.

## Turing machines and undecidability
### Machines and decidability
A TM has an infinite tape, a head and a finite control. A language is **recursive (decidable)** if some TM halts on every input and accepts exactly its members. It is **recursively enumerable** if some TM accepts exactly its members (it may loop on non-members). A language is recursive if and only if both it and its complement are r.e.

### Halting problem, reductions and Rice's theorem
The **halting problem** (does M halt on w?) is undecidable but r.e. To prove a problem undecidable, **reduce a known undecidable problem to it**. **Rice's theorem:** every non-trivial property of the *language* a TM accepts is undecidable (is it empty, regular, finite, does it contain a given string?). Properties of the machine itself (number of states) are not covered by it.

### Other facts
- Undecidable: whether a CFG is ambiguous; whether two CFGs generate the same language; whether the intersection of two CFLs is empty; Post correspondence problem.
- Decidable: emptiness and membership for CFLs; everything about DFAs.
- **Church–Turing thesis:** anything effectively computable is computable by a TM.
