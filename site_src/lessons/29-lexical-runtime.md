<!-- short: Lexical analysis and runtime -->
<!-- subject: Compiler Design -->
<!-- subjectslug: compiler -->
<!-- weight: lexical analysis about 0.4 marks per paper (3 of 8 papers); runtime environments about 0.1 (1 of 8) -->
# Lexical analysis and runtime environments

**Why it matters:** the syllabus starts with "lexical analysis, parsing, syntax-directed translation. Runtime environments." Lexical questions usually ask you to count tokens; runtime questions are about activation records and scoping.

## 1. Lexical analysis
The scanner turns characters into **tokens** (identifiers, keywords, numbers, operators, punctuation). Rules:
- **Maximal munch:** at each position, take the **longest** prefix that matches some token pattern. So `>=` is one token, not `>` followed by `=`.
- When two patterns match the same length, the one listed **first** wins (this is why keywords are listed before identifiers).
- White space and comments separate tokens but are not tokens.

**Example (counted by a tokenizer).** `if (x >= 10) y = y + 1;` has **12** tokens: `if`, `(`, `x`, `>=`, `10`, `)`, `y`, `=`, `y`, `+`, `1`, `;`.
Token patterns are written as regular expressions, for example identifier = letter (letter | digit)\*, number = digit⁺. The scanner is built as a DFA from these (see the DFA lesson); the longest match is the last accepting state reached before the machine gets stuck.
The **symbol table** (names and their attributes) is filled in during analysis and used by later phases. The lexical analyser may report errors such as an illegal character or an unterminated string.

## 2. Runtime environments
- **Activation record** (stack frame) for one call: parameters, return address, saved registers, local variables, a **control link** to the caller's frame and, for nested-scope languages, an **access link** to the frame of the enclosing scope.
- Frames are pushed and popped on the **stack**; dynamically allocated data lives on the **heap**; global and static data live in a fixed **static** area.
- **Recursion depth.** A recursive function `fact(n)` with the base case n ≤ 1, called as `fact(5)`, has at most **5** frames active at the same time (fact(5) to fact(1)). Stack space is proportional to the depth.
- **Parameter passing:** call by **value** copies the argument (changes inside the function are not visible to the caller); by **reference** passes an address (changes are visible); by **copy-restore** copies in and copies back at the end; by **name** substitutes the expression and re-evaluates it at each use.
- **Scoping:** with **static (lexical)** scope a name refers to the declaration that encloses the code in the source text; with **dynamic** scope it refers to the most recent binding on the call stack. If a global x = 10, a function f prints x, and another function g declares a local x = 20 and calls f, then f prints **10** under static scoping and **20** under dynamic scoping.

## 3. Traps
- Splitting a multi-character operator into pieces when counting tokens.
- Counting comments or white space as tokens.
- Mixing up the control link (caller) and the access link (enclosing scope).
- Reading dynamic scope as the default (C, Java and Python use static scope).

## 4. Practice
1. How many tokens are in `a = b >>= c ;`? (Treat `>>=` as one operator, as maximal munch requires.)
2. What is the maximum stack depth (number of frames) for the call fib(4) with fib(n) = fib(n−1) + fib(n−2) and base cases n ≤ 1?
3. A function gets an integer argument by value and doubles it. Does the caller's variable change?

<details markdown="1"><summary>Answers</summary>

1. a, =, b, >>=, c, ; = **6** tokens.
2. The deepest chain is fib(4) → fib(3) → fib(2) → fib(1): **4** frames.
3. **No**; only the copy changes.
</details>
