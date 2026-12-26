<!-- short: Grammars and PDAs -->
<!-- subject: Theory of Computation -->
<!-- subjectslug: toc -->
<!-- weight: context-free grammars and PDAs about 2.0 marks per paper, in 7 of 8 past papers -->
# Context-free grammars, pushdown automata and decidability

**Why it matters:** context-free grammars and PDAs were asked in 7 of the 8 papers (2022–2026), and the syllabus continues with "regular and context-free languages, pumping lemma, Turing machines and undecidability".

## 1. Grammars and derivations
A CFG has variables, terminals, productions and a start symbol. A string is in the language if the start symbol can derive it. A **leftmost derivation** always rewrites the leftmost variable.

**Ambiguity.** A grammar is ambiguous if some string has two different parse trees. E → E + E | id is ambiguous: the string id + id + id has **2** parse trees (grouping the first two or the last two operands); in general n operands have the Catalan number C(n − 1) parse trees. Ambiguity is a property of the grammar, not of the language: some languages have both ambiguous and unambiguous grammars, and a few context-free languages are **inherently ambiguous**.

## 2. Counting with Chomsky normal form
In **CNF** every production is A → BC or A → a. For a string of length n:
- the parse tree has n leaves, and the derivation takes exactly **2n − 1** steps (n − 1 steps of the A → BC kind and n of the A → a kind);
- the grammar S → SS | a is in CNF, and for aaaa the derivation uses 3 + 4 = **7** steps, which equals 2·4 − 1 (confirmed by counting).

**Counting strings.** The balanced-parenthesis grammar S → (S)S | ε generates the Catalan numbers: **5** strings of length 6 and **14** of length 8 (I generated and counted them).

## 3. Pushdown automata
- A PDA is a finite automaton with a stack. **Deterministic PDAs (DPDAs)** accept a smaller class than nondeterministic ones.
- {aⁿbⁿ} is accepted by a DPDA (push a's, pop for b's). Even-length palindromes {wwᴿ} need **nondeterminism** (the machine must guess the middle).
- CFLs are closed under union, concatenation, star and reversal, and under intersection with a **regular** language. They are **not** closed under intersection or complement. Deterministic CFLs are closed under complement but not under union.
- A language that needs two unrelated counters, such as {aⁿbⁿcⁿ}, is not context-free (pumping lemma for CFLs).

## 4. Turing machines and decidability
| Class | Meaning | Closed under complement? |
|---|---|---|
| Decidable (recursive) | some TM always halts with the right answer | yes |
| Semi-decidable (recursively enumerable) | some TM halts on "yes" instances | no |

- The **halting problem** is RE but not decidable. Its complement is not RE.
- **Rice's theorem:** any non-trivial property of the **language** of a Turing machine is undecidable (for example, "is L(M) empty?", "is L(M) regular?").
- A language is decidable iff both it and its complement are RE.
- Decidable for regular languages: membership, emptiness, finiteness, equivalence. For CFGs: membership and emptiness are decidable; equivalence and "is it ambiguous?" are not.

## 5. Traps
- Counting 2n steps instead of 2n − 1 for a CNF derivation.
- Saying "CFLs are closed under intersection" (only with a regular language).
- Mixing up "decidable" and "recursively enumerable".
- Calling a language ambiguous because one grammar for it is.

## 6. Practice
1. How many derivation steps does a CNF grammar need to derive a string of length 10?
2. Is {wwᴿ : w ∈ {a, b}*} accepted by a deterministic PDA?
3. How many strings of length 4 does the grammar S → (S)S | ε generate?

<details markdown="1"><summary>Answers</summary>

1. 2·10 − 1 = **19**.
2. **No**; it needs a nondeterministic PDA.
3. The balanced strings of length 4: (()) and ()(): **2**.
</details>
