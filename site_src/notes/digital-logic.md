# Notes: Digital Logic

The 2027 syllabus names Boolean algebra and minimisation (algebraic technique, Karnaugh map, tabular method), design of combinational and sequential circuits, and number representation and arithmetic (fixed and floating point).

## Boolean algebra and minimisation
{{stat Digital Logic|Boolean algebra / K-map}} {{lesson number-representation}}
### Foundation
- **Laws:** identity (x + 0 = x, x·1 = x), null (x + 1 = 1, x·0 = 0), idempotent, complement (x + x′ = 1), De Morgan ((x + y)′ = x′y′), absorption (x + xy = x), consensus (xy + x′z + yz = xy + x′z).
- **Forms:** sum of products (SOP, minterms) and product of sums (POS, maxterms). A function with minterms m(…) has maxterms exactly at the other indices.
- **Karnaugh maps:** cells in Gray-code order; group 1s in rectangles of size 1, 2, 4, 8 (powers of two, wrap-around allowed); each group gives one product term and bigger groups give fewer literals.
- **Universal gates:** NAND and NOR can each build every function.
### Advancing
- **Prime implicants and essential prime implicants:** choose all essential ones, then cover the rest with the fewest others. A minimal expression may not be unique.
- **Don't-cares** can be treated as 1 only when they enlarge a group.
- **Tabular (Quine–McCluskey) method:** group minterms by the number of 1s, combine pairs that differ in one bit, repeat, then pick a minimum cover with a prime-implicant chart.
- **Dual and complement:** the dual swaps AND/OR and 0/1; the complement uses De Morgan.
- **Counting:** a function of n variables has 2^(2ⁿ) forms; the number of minterms with F = 1 is the number of 1s in the truth table.

## Combinational circuits
{{stat Digital Logic|Combinational circuits}} {{lesson combinational-circuits}}
### Foundation
- **Outputs depend only on current inputs** (no memory).
- **Building blocks:** half adder (sum = a ⊕ b, carry = ab), full adder (sum = a ⊕ b ⊕ c, carry = ab + c(a ⊕ b)), multiplexer (2ⁿ data inputs, n selects), decoder (n inputs, 2ⁿ outputs), encoder, comparator.
- **Implementing functions:** an n-variable function can be built with a 2ⁿ-to-1 mux, or with a 2ⁿ⁻¹-to-1 mux by feeding variables or constants on the data inputs.
### Advancing
- **Delays and hazards:** a **static-1 hazard** is a glitch when a signal that should stay at 1 briefly drops; it is removed by adding the consensus term. Propagation delay of a ripple-carry adder grows linearly with n; a **carry-lookahead** adder computes carries from generate (g = ab) and propagate (p = a ⊕ b) signals in time proportional to log n.
- **Decoder-based implementation:** a function is the OR of the decoder outputs for its minterms.
- **Gate-level tracing:** label every internal wire with its expression, from inputs to output; watch NOT bubbles and mux select order.
- **Overflow in signed addition:** inputs of the same sign give an output of the opposite sign.

## Sequential circuits
{{stat Digital Logic|Sequential circuits}} {{lesson sequential}}
### Foundation
- **Memory:** outputs depend on inputs and stored state. A latch is level-sensitive; a flip-flop changes on a clock edge.
- **Flip-flop equations:** D: Q⁺ = D; T: Q⁺ = T ⊕ Q; JK: Q⁺ = JQ′ + K′Q; SR: Q⁺ = S + R′Q with S = R = 1 forbidden.
- **Counters and registers:** a ripple counter with n flip-flops has modulus 2ⁿ and divides the clock by 2ⁿ; a ring counter has n states and a Johnson counter 2n; shift registers move bits one place per clock.
### Advancing
- **State machines:** Moore (output depends on the state) and Mealy (output depends on state and input). Minimise by merging equivalent states; encode states with ⌈log₂ N⌉ flip-flops.
- **Analysis procedure:** write next-state equations, build the state table, then trace from the initial state until a state repeats; count the distinct states in the cycle.
- **Excitation tables** give the flip-flop inputs needed for a desired transition (for a T flip-flop, T = 1 exactly when the state must change).
- **Timing:** setup time, hold time and clock-to-Q delay limit the clock rate: T ≥ t_clk-to-Q + t_logic + t_setup.
- **Asynchronous (ripple) counters** have outputs that change at different instants, so decoding their states can produce glitches.

## Number representation and arithmetic
{{stat Digital Logic|Number representation & arithmetic}} {{lesson number-representation}}
### Foundation
- **Conversions** between binary, octal, hexadecimal and decimal.
- **Signed integers (n bits):** sign–magnitude, 1's complement and 2's complement. 2's complement represents −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1; to negate, invert all bits and add 1.
- **Overflow in 2's-complement addition** occurs when both operands have the same sign and the result has the opposite sign.
- **IEEE 754 single precision:** 1 sign bit, 8 exponent bits (bias 127), 23 fraction bits; value = (−1)^s × 1.f × 2^(e − 127) for normal numbers.
### Advancing
- **Special values:** exponent all 0 means zero or subnormal; exponent all 1 means infinity (fraction 0) or NaN. The smallest normal number has exponent field 1; the largest finite number has exponent field 254 and fraction all 1.
- **Floating-point addition** aligns exponents by shifting the smaller operand, adds the significands, then renormalises; precision is lost when the exponents differ a lot.
- **Double precision:** 11 exponent bits (bias 1023) and 52 fraction bits.
- **Fixed-point:** a fixed position of the binary point; range and resolution trade off against each other.
- **Arithmetic:** multiplication and division of signed numbers (Booth's algorithm for 2's-complement multiplication); the range of an n-bit unsigned number is 0 to 2ⁿ − 1.
- **BCD and Gray code:** BCD uses 4 bits per decimal digit (values 0 to 9); in Gray code successive values differ in one bit.

## Practice questions with answers
**Boolean algebra and minimisation**
1. Simplify AB + A′C + BC.
2. How many essential prime implicants does F(A, B, C) = Σm(0, 1, 2, 5, 6, 7) have?
3. How many different Boolean functions of 3 variables are there?

**Combinational circuits**
4. How many 2-input NAND gates are needed to make an XOR gate (minimum standard design)?
5. How many select lines does a 16-to-1 multiplexer have?
6. A 4-bit ripple-carry adder uses full adders with 3 ns carry delay each. What is the worst-case carry delay?

**Sequential circuits**
7. A 3-bit ripple counter starts at 000 and receives 13 clock pulses. What is its state?
8. A T flip-flop is in state 1 with T = 1. What is the next state?
9. How many flip-flops does a mod-10 counter need?

**Number representation**
10. What is the 8-bit 2's complement representation of −37?
11. What is the range of an 8-bit 2's-complement integer?
12. Add 0111 and 0101 in 4-bit 2's complement. Is there overflow?
13. Decode the IEEE 754 single-precision value 0x40A00000.

<details markdown="1"><summary>Answers</summary>

1. By consensus: **AB + A′C**.
2. There are six prime implicants (00-, 0-0, -01, -10, 1-1, 11-) and every minterm is covered by exactly two of them, so there are **0** essential prime implicants (a cyclic map); a minimum cover uses 3 of them.
3. 2^(2³) = **256**.
4. **4** NAND gates.
5. log₂ 16 = **4** select lines.
6. 4 × 3 = **12 ns**.
7. 13 mod 8 = 5: **101**.
8. T = 1 toggles it: **0**.
9. ⌈log₂ 10⌉ = **4**.
10. 37 = 00100101; invert = 11011010; add 1 = **11011011**.
11. **−128 to +127**.
12. 7 + 5 = 12 which does not fit (max 7): result 1100, **overflow yes**.
13. 0x40A00000: sign 0, exponent 10000001 = 129, so 2²; fraction .01 → 1.25; value = 1.25 × 4 = **5.0**.
</details>
