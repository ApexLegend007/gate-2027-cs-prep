# Notes: Theory of Computation

The syllabus: regular expressions and finite automata; context-free grammars and pushdown automata; regular and context-free languages, pumping lemma; Turing machines and undecidability.

## Regular languages: finite automata and regular expressions
{{stat TOC|Regular languages, DFA/NFA, regex}} {{lesson dfa-regex}}
### Foundation
- **DFA:** states, an alphabet, one transition per state and symbol, a start state and accepting states. **NFA:** may have several or no transitions per symbol (and ε-moves). Both accept exactly the regular languages.
- **Regular expressions:** ∅, ε, symbols, union (+ or |), concatenation, Kleene star. Know the identities (r\*)\* = r\*, (r + s)\* = (r\*s\*)\*.
- **Building DFAs:** decide what the machine must remember (last symbols, count modulo k, a flag) and make one state per possible memory value.
- **Closure:** regular languages are closed under union, intersection, complement, concatenation, star, reversal and difference.
### Advancing
- **Subset construction:** an NFA with n states gives a DFA with at most 2ⁿ states (and this is tight for some languages).
- **Minimisation:** merge indistinguishable states by partition refinement; the minimal DFA is unique. The number of states in the minimal DFA is the number of Myhill–Nerode classes.
- **Standard counts:** strings ending in a fixed string of length k need k + 1 states; "the k-th symbol from the end is 1" needs 2ᵏ states (a DFA) but only k + 1 (an NFA); divisibility by n over a unary alphabet needs n states.
- **Pumping lemma:** if L is regular there is p such that every w in L with |w| ≥ p splits as xyz with |xy| ≤ p, |y| ≥ 1, and xyⁱz ∈ L for all i. Use it only to show a language is **not** regular (aⁿbⁿ, primes, perfect squares).
- **Decision problems:** emptiness, finiteness, equivalence, membership are all decidable for regular languages.
- **Converting:** DFA to regular expression by state elimination; regular expression to ε-NFA by Thompson's construction.

## Context-free grammars and pushdown automata
{{stat TOC|CFG & PDA}} {{lesson grammars-pda}}
### Foundation
- **CFG:** variables, terminals, productions and a start symbol; a derivation produces strings; a parse tree shows the structure.
- **PDA:** a finite automaton with a stack; nondeterministic PDAs accept exactly the context-free languages. Deterministic PDAs accept a smaller class (DCFLs).
- **Examples:** aⁿbⁿ, balanced parentheses and palindromes are context-free; wwᴿ needs nondeterminism (guess the middle).
- **Closure:** context-free languages are closed under union, concatenation, star and reversal, but **not** under intersection or complement.
### Advancing
- **Ambiguity:** a grammar is ambiguous if some string has two parse trees (leftmost derivations). Some languages are inherently ambiguous. Deciding ambiguity is undecidable.
- **Intersection with a regular language** is context-free; this helps both in proofs and in showing a language is not context-free.
- **Pumping lemma for CFLs:** uvwxy with |vwx| ≤ p, |vx| ≥ 1, and uvⁱwxⁱy ∈ L. Shows that aⁿbⁿcⁿ, ww and aⁿ² are not context-free.
- **Normal forms:** Chomsky normal form (A → BC or A → a); every string of length n then has a derivation of exactly 2n − 1 steps. CYK parses in O(n³).
- **Deterministic CFLs** are closed under complement but not under union or intersection. Equivalence of two CFGs is undecidable; emptiness, finiteness and membership are decidable.

## The Chomsky hierarchy and language classes
{{stat TOC|Pumping lemma & closure properties}} {{lesson grammars-pda}}
### Foundation
- **Hierarchy:** regular ⊂ context-free ⊂ context-sensitive ⊂ recursive ⊂ recursively enumerable.
- **Machines:** finite automaton, pushdown automaton, linearly bounded automaton, Turing machine (decider), Turing machine.
- **Quick tests:** one counter compared with another (aⁿbⁿ) is not regular; two counters compared (aⁿbⁿcⁿ) is not context-free; an unbounded memory of any kind is more than regular.
### Advancing
- **Closure table:** regular is closed under everything standard; CFL is not closed under intersection or complement; recursive languages are closed under complement; recursively enumerable languages are not.
- **Counting questions:** the number of strings of length n in a language, the number of states in a minimal DFA, whether a language is finite.
- **Identifying the class of a given language:** try to build a DFA, then a PDA, then argue with a pumping lemma; remember that a finite language is always regular.

## Turing machines and undecidability
{{stat TOC|Turing machines & undecidability}} {{lesson turing-machines}}
### Foundation
- **Turing machine:** a finite control, an infinite tape and a head that reads, writes and moves; it accepts, rejects or loops.
- **Decidable (recursive)** languages have a machine that always halts; **semi-decidable (recursively enumerable)** languages have a machine that accepts exactly the members.
- **Church–Turing thesis:** everything algorithmically computable is Turing-computable. Variants (multi-tape, nondeterministic) have the same power.
- **Halting problem:** undecidable (but semi-decidable).
### Advancing
- **Reductions:** to prove B undecidable, reduce a known undecidable A to B. The direction matters.
- **Rice's theorem:** every non-trivial property of the language of a Turing machine is undecidable. It does not apply to properties of the machine itself (number of states).
- **Closure:** a language is decidable iff both it and its complement are semi-decidable; r.e. languages are closed under union, intersection, concatenation and star but not under complement.
- **Other undecidable problems:** Post correspondence problem, equivalence of CFGs, ambiguity of CFGs, whether a TM accepts ε, whether L(M) is empty (semi-decidable the other way).
- **Time complexity link:** P, NP, NP-complete, and the idea that SAT is NP-complete are the bridge between this subject and Algorithms.

## Practice questions with answers
**Finite automata and regular expressions**
1. How many states does the minimal DFA for binary strings ending in 01 have?
2. How many states does the minimal DFA for "the third symbol from the end is 1" have?
3. An NFA has 5 states. How many states can the equivalent DFA have, at most?
4. Over {a}, the language of strings whose length is divisible by 3 or by 5: how many states does the minimal DFA need?
5. How many strings of length 4 over {a, b} do not contain aa as a substring?
6. Simplify (a\*b\*)\*.
7. How many states does the minimal DFA for (a+b)\*abb have?

**Context-free languages**
8. Is { aⁿbⁿ : n ≥ 0 } regular? Context-free?
9. Is { aⁿbⁿcⁿ : n ≥ 0 } context-free?
10. A grammar in Chomsky normal form derives a string of length 7. How many derivation steps?
11. Is the complement of a context-free language always context-free? Is the intersection of a CFL and a regular language context-free?
12. Is { wwᴿ : w ∈ {a, b}\* } accepted by a deterministic PDA?

**Turing machines and undecidability**
13. Is the halting problem decidable? Semi-decidable?
14. Is "does a given Turing machine accept at least one string?" decidable?
15. Is "is a given context-free grammar ambiguous?" decidable?

<details markdown="1"><summary>Answers</summary>

1. States remember the last two symbols' relevant part: **3**.
2. It must remember the last three symbols: 2³ = **8**.
3. At most 2⁵ = **32**.
4. The pattern repeats with period 15 and no smaller period works: **15**.
5. Counts for n = 1, 2, 3, 4 are 2, 3, 5, 8: **8**.
6. (a\*b\*)\* = **(a + b)\***.
7. **4** states.
8. **Not regular, but context-free.**
9. **No** (pumping lemma for CFLs).
10. 2n − 1 = **13**.
11. **No** for the complement; **yes** for the intersection with a regular language.
12. **No**: the machine must guess where the middle is, so it needs nondeterminism.
13. **Undecidable, but semi-decidable.**
14. **Undecidable** (Rice's theorem; it is semi-decidable).
15. **Undecidable.**
</details>
