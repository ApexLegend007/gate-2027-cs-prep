<!-- short: Turing machines -->
<!-- subject: Theory of Computation -->
<!-- subjectslug: toc -->
<!-- weight: Turing machines and undecidability about 0.8 marks per paper, in 3 of 8 past papers -->
# Turing machines, simulation and undecidability

**Why it matters:** the syllabus ends with "Turing machines and undecidability" (3 of the 8 papers). These questions are about reading a machine, counting its steps, and classifying languages.

## 1. The machine
A Turing machine has a finite control, an infinite tape of cells and a head that reads a symbol, writes a symbol and moves left or right. Each rule says: in state q reading a, write b, move L or R, go to state q′. It accepts if it reaches the accepting state, rejects if it gets stuck, and may loop forever.

**Example machine for { 0ⁿ1ⁿ : n ≥ 1 }.** Mark a 0 as X, find the matching 1 and mark it Y, return to the left, and repeat; when no 0 is left check that no 1 is left.

| State | Reads | Writes, moves, next state |
|---|---|---|
| q0 | 0 | X, R, q1 |
| q0 | Y | Y, R, q3 |
| q1 | 0 or Y | same symbol, R, q1 |
| q1 | 1 | Y, L, q2 |
| q2 | 0 or Y | same symbol, L, q2 |
| q2 | X | X, R, q0 |
| q3 | Y | Y, R, q3 |
| q3 | blank | accept |

Any situation not in the table means **reject**. A simulator confirms: **01** is accepted in **5** steps, **0011** in **13** steps and **000111** in **25** steps, and **001** is rejected after **7** steps. For input length 2n the machine makes a number of steps that grows like n², since each of the n rounds sweeps across the tape.

## 2. What machines can do
- **Variants** such as several tapes, a two-way infinite tape or nondeterminism accept the **same languages** as the basic machine (multi-tape machines can be faster, by at most a polynomial factor).
- **Church–Turing thesis:** anything computable by an algorithm can be computed by a Turing machine.
- A language is **decidable** (recursive) if some machine halts on every input and answers correctly; **semi-decidable** (recursively enumerable) if some machine accepts exactly the strings of the language but may loop on others.

## 3. Undecidable problems and tools
- The **halting problem** (does M halt on w?) is undecidable but semi-decidable. Its complement is not even semi-decidable.
- **Reductions:** to show problem B undecidable, reduce a known undecidable problem A to it. If A reduces to B and A is undecidable, B is undecidable.
- **Rice's theorem:** every non-trivial property of the language accepted by a machine is undecidable ("does it accept ε?", "is its language finite?", "is it regular?").
- A language is decidable if and only if both it and its complement are semi-decidable.
- Decidable for CFGs: membership and emptiness. Undecidable: equivalence of two CFGs and "is this CFG ambiguous?".

## 4. Traps
- Assuming that nondeterminism or extra tapes adds power (it only changes speed).
- Calling a property of the **machine** (for example "has 5 states") undecidable by Rice's theorem; Rice's theorem covers properties of the accepted **language**.
- Forgetting that "rejects by getting stuck" must be handled when counting steps.

## 5. Practice
1. Is { aⁿbⁿcⁿ : n ≥ 1 } decidable?
2. Is "does Turing machine M accept at least one string?" decidable?
3. How many steps does the machine above need to reject 001? (Use the table.)

<details markdown="1"><summary>Answers</summary>

1. **Yes**: a Turing machine can mark one a, one b and one c per round and check that all are used up together (it is not context-free, but it is decidable).
2. **No**: it is a non-trivial property of the language (Rice's theorem), semi-decidable but not decidable.
3. **7** steps (the simulation above).
</details>
