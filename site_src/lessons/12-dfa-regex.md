<!-- short: DFA and regex -->
<!-- subject: Theory of Computation -->
<!-- subjectslug: toc -->
<!-- weight: about 2.8 marks per paper for regular languages, in all 8 past papers -->
# DFAs, regular expressions and the pumping lemma

**Why it matters:** regular languages and finite automata appeared in all 8 papers (2022–2026). The syllabus lists regular expressions and finite automata, context-free grammars and push-down automata, the pumping lemma, and Turing machines and undecidability.

## 1. What a DFA is
A DFA reads a string one symbol at a time, always moving to exactly one next state. It **accepts** if it ends in an accepting state. A language is **regular** if some DFA (equivalently NFA, equivalently regular expression) accepts it.

## 2. Designing a DFA: remember only what you need
Decide what the machine must **remember**, and make one state per possible memory.

**Example 1: binary numbers divisible by 3.** Remember the remainder so far (0, 1, 2). Reading a bit b changes the value v to 2v + b, so δ(r, b) = (2r + b) mod 3. Start and accept state: remainder 0. Test: 110 (6) accepted, 101 (5) rejected, 1001 (9) accepted. (Checked by simulation.)

**Example 2: strings over {a,b} ending in abb.** Remember how much of "abb" you have just matched: states 0 (nothing), 1 (a), 2 (ab), 3 (abb, accepting). I checked that this 4-state DFA agrees with "ends with abb" on every string up to length 9. That is also the **minimal** DFA for this language.

## 3. Regular expressions
Operators: union (+ or |), concatenation, star. Useful identities: (a*)* = a*, (a + b)* = (a*b*)*, a*a = aa*, ε + aa* = a*.

## 4. Closure properties
- **Regular:** closed under union, intersection, complement, concatenation, star, reversal, difference.
- **Context-free:** closed under union, concatenation, star, reversal; **not** closed under intersection or complement; closed under intersection with a **regular** language.
- Decidable languages are closed under complement; recursively enumerable languages are not.

## 5. The pumping lemma (to show a language is NOT regular)
If L is regular, there is a length p such that every string w in L with |w| ≥ p can be split w = xyz with |xy| ≤ p, |y| ≥ 1, and xyⁱz in L for all i ≥ 0.
**Example.** L = {aⁿbⁿ}. Take w = aᵖbᵖ. Then y is all a's, and xy²z has more a's than b's, which is not in L. So L is **not regular**.
The lemma can only **disprove** regularity; it can never prove a language regular.

## 6. Minimal DFA and equivalent states
Two states are equivalent if no string distinguishes them (one accepting and the other not after the same suffix). Merge equivalent states. First remove unreachable states.

## 7. Traps
- A DFA must have a transition for **every** state and symbol (use a dead state).
- Complementing an NFA by flipping accepting states is wrong; convert to a DFA first.
- Mixing up "regular" and "finite language": every finite language is regular, but not conversely.

## 8. Practice
1. Minimum number of DFA states for "strings over {a,b} with at least two a's"?
2. Is {aⁿ | n is prime} regular?
3. Is the complement of a CFL always a CFL?

<details markdown="1"><summary>Answers</summary>

1. States: 0 a's, 1 a, 2 or more a's (accepting): **3 states** (a dead state is not needed because the machine is complete).
2. **No** (pumping lemma).
3. **No**; context-free languages are not closed under complement.
</details>
