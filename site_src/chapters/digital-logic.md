## Boolean algebra and minimisation
### Laws, forms and duality
- **Identity, null, idempotent, complement:** A + 0 = A, A·1 = A, A + 1 = 1, A·0 = 0, A + A = A, A + A′ = 1, A·A′ = 0.
- **Absorption:** A + AB = A; A(A + B) = A. **Consensus:** AB + A′C + BC = AB + A′C. **A + A′B = A + B.**
- **De Morgan:** (AB)′ = A′ + B′ and (A + B)′ = A′B′.
- **SOP** (sum of minterms) and **POS** (product of maxterms). A function of n variables has 2ⁿ minterms.
- **Dual:** swap AND/OR and 0/1. **Complement:** also complement every variable.
- **Universal gates:** NAND and NOR alone can build every function.

### Karnaugh maps
Arrange the truth table in Gray-code order so neighbouring cells differ in one variable. Group 1s in blocks of 1, 2, 4, 8, … (powers of two); larger groups give simpler terms; groups may wrap around the edges. A group of size 2ᵏ removes k variables.

- **Prime implicant:** a group that cannot be enlarged. **Essential prime implicant:** covers some 1 that no other prime implicant covers; it must appear in every minimal cover.
- **Don't-cares (X)** may be used as 1s when they enlarge a group, and ignored otherwise.

**Worked example.** F(A,B,C,D) = Σm(0, 1, 2, 5, 8, 9, 10). Groups: m0,1,8,9 gives B′C′; m0,2,8,10 gives B′D′; m1,5 gives A′C′D. Minimal SOP: B′C′ + B′D′ + A′C′D.

### Quine–McCluskey and counting
List minterms by number of 1s, combine pairs differing in one bit, repeat, then choose a minimal cover from the prime implicant chart. The number of **self-dual** functions of n variables is 2^(2^(n−1)).

## Combinational circuits
### Building blocks
A combinational circuit's output depends only on its present inputs.
- **Half adder:** sum = A ⊕ B, carry = A·B. **Full adder:** sum = A ⊕ B ⊕ Cin, carry = AB + Cin(A ⊕ B).
- **Multiplexer (2ⁿ : 1):** n select lines choose one of 2ⁿ inputs. A 2ⁿ-to-1 MUX can implement any function of n + 1 variables if the data inputs are 0, 1, the last variable or its complement.
- **Decoder (n to 2ⁿ):** one output is high for each input code; an OR gate over decoder outputs implements any function as a sum of minterms. **Encoder** is the reverse. **Priority encoder** picks the highest active input.
- **Comparator, parity generator, subtractor** (A + B′ + 1).

### Delay and hazards
Propagation delay accumulates along a path; the **critical path** sets the maximum speed. A **static hazard** is a momentary glitch when an output should stay constant; adding the consensus (redundant) term removes it.

### Overflow
For signed addition, overflow occurs when the carry into the sign bit differs from the carry out of it, or when two operands of the same sign give a result of the other sign.

## Sequential circuits
### Latches and flip-flops
Sequential circuits have memory: the output depends on the present input **and** the stored state.
- **SR latch:** S = R = 1 is forbidden (for the NOR version). **D flip-flop:** Q⁺ = D. **JK:** Q⁺ = JQ′ + K′Q; J = K = 1 toggles. **T:** Q⁺ = T ⊕ Q.

### Excitation tables and analysis
To design: find the next-state equations, then choose flip-flop inputs from the excitation table (for a JK, a 0→1 change needs J = 1 with K don't-care; 1→0 needs K = 1 with J don't-care; 0→0 needs J = 0; 1→1 needs K = 0).

**Counters.** An n-bit binary counter has 2ⁿ states; a **ring counter** with n flip-flops has n states; a **Johnson (twisted-ring)** counter has 2n states. A **ripple counter** is asynchronous: each stage's output clocks the next, so the delays add up (n × t_pd).

### Timing
Setup time and hold time must be respected. Minimum clock period T ≥ t_clk-to-Q + t_logic(max) + t_setup. Maximum clock frequency = 1/T. A **Mealy** machine's output depends on state and input; a **Moore** machine's output depends on state only.

## Number representation and arithmetic
### Conversions and signed integers
- n-bit **unsigned:** 0 to 2ⁿ − 1.
- **Sign-magnitude:** −(2ⁿ⁻¹ − 1) to +(2ⁿ⁻¹ − 1); two zeros.
- **1's complement:** same range; two zeros.
- **2's complement:** −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1; one zero. To negate: invert and add 1.
- Sign extension copies the sign bit. 2's complement subtraction: A − B = A + (2's complement of B).

**Worked example.** −13 in 8-bit 2's complement: 13 = 00001101, invert = 11110010, add 1 = 11110011.

### IEEE 754
**Single precision:** 1 sign bit, 8 exponent bits (bias 127), 23 fraction bits. Value = (−1)ˢ × 1.fraction × 2^(exponent − 127). **Double:** 1, 11 (bias 1023), 52.

**Worked example.** 5.75 = 101.11₂ = 1.0111 × 2². Exponent = 2 + 127 = 129 = 10000001. Fraction = 0111 followed by zeros. Hex: 40B80000.

**Special values:** exponent all 0 with fraction 0 is ±0; exponent all 0 with non-zero fraction is denormal; exponent all 1 with fraction 0 is ±∞; exponent all 1 with non-zero fraction is NaN.

### BCD and Gray code
**BCD** codes each decimal digit in 4 bits (the BCD adder adds 6 when the digit sum exceeds 9). **Gray code:** adjacent values differ in one bit. Binary to Gray: g = b ⊕ (b >> 1).
