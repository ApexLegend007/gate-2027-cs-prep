<!-- short: Combinational circuits -->
<!-- subject: Digital Logic -->
<!-- subjectslug: digital-logic -->
<!-- weight: combinational circuits about 0.8 marks per paper, in 3 of 8 past papers -->
# Combinational circuits: adders, multiplexers and decoders

**Why it matters:** the 2027 syllabus says "design of combinational and sequential circuits". Combinational means the output depends **only on the inputs right now** (no memory). The standard building blocks are adders, multiplexers and decoders, and past papers ask you to trace one or to count how many you need.

## 1. Adders
- **Half adder** adds two bits: sum = a ⊕ b, carry = a·b.
- **Full adder** adds two bits and a carry-in: sum = a ⊕ b ⊕ cin, carry-out = a·b + cin·(a ⊕ b). Example: 1 + 1 + 1 gives sum 1, carry 1 (binary 11).
- **Ripple-carry adder** chains n full adders. The carry has to travel through every stage, so the delay is about **(n − 1) × (carry delay) + (sum delay)**. For n = 8, carry 2 ns and sum 3 ns: 7 × 2 + 3 = **17 ns**.
- **Carry-lookahead adder** computes every carry at once from two signals per bit: **generate** g = a·b and **propagate** p = a ⊕ b. Then c₍ᵢ₊₁₎ = gᵢ + pᵢ·cᵢ, and each sum bit is pᵢ ⊕ cᵢ.

**Example (checked by script).** Add A = 0110 (6) and B = 0111 (7) with carry-in 0. Per bit from the right: g = 0, 1, 1, 0 and p = 1, 0, 0, 0. Carries: c₁ = 0, c₂ = 1, c₃ = 1, c₄ = 0. Sum bits = p ⊕ c = 1, 0, 1, 1, so the sum is 1101 = **13**, carry-out 0.
**Overflow** of signed numbers happens when the carry into the top bit differs from the carry out of it: here c₃ = 1 and c₄ = 0, so 6 + 7 overflows a 4-bit two's-complement number (the largest is 7).

## 2. Multiplexers
- A **2ⁿ-to-1 multiplexer** has n select lines and picks one of 2ⁿ data inputs.
- **Counting:** a 16-to-1 multiplexer built from 2-to-1 multiplexers needs 8 + 4 + 2 + 1 = **15**; from 4-to-1 multiplexers it needs 4 + 1 = **5**; a 64-to-1 from 4-to-1 needs 16 + 4 + 1 = **21**.
- **Implementing a function.** A 4-to-1 multiplexer with selects A and B can realise **any** function of A, B and C: for each value of AB, look at what F does as C varies and wire that to the data input (0, 1, C or C′).

**Example.** F(A, B, C) = Σm(1, 2, 6, 7). For AB = 00 the true minterm is 001, so F = C: I₀ = C. For AB = 01 the true minterm is 010, so F = C′: I₁ = C′. For AB = 10 there is none: I₂ = 0. For AB = 11 both 110 and 111 are true: I₃ = 1.

## 3. Decoders and encoders
- An **n-to-2ⁿ decoder** turns an n-bit input into a one-hot output: exactly one of the 2ⁿ outputs is 1. Output Dₖ is the minterm k.
- So **any function is an OR of decoder outputs**: F = Σm(1, 2, 6, 7) is D₁ + D₂ + D₆ + D₇.
- A decoder with an **enable** input can be used as a demultiplexer, and two 3-to-8 decoders with the fourth input bit as the enable make a **4-to-16 decoder**.
- An **encoder** does the reverse (2ⁿ inputs to n bits); a priority encoder picks the highest-numbered active input.

## 4. Hazards
A **static-1 hazard** is a short glitch to 0 when the output should stay 1. In F = A·B + A′·C with B = C = 1, changing A turns one product off a moment before the other turns on. Adding the **consensus term B·C** removes it.

## 5. Common traps
- Using n carry delays instead of n − 1 for a ripple adder.
- Forgetting that a mux data input may be a variable (C or C′), not only 0 or 1.
- Counting the multiplexers of the first level only.
- Mixing up the decoder (n inputs, 2ⁿ outputs) and the encoder.

## 6. Practice
1. A 6-bit ripple-carry adder has 1.5 ns carry delay and 2 ns sum delay per stage. Worst-case time for the last sum bit?
2. How many 4-to-1 multiplexers build a 64-to-1 multiplexer?
3. Realise F = Σm(0, 3, 5, 6) with a 4-to-1 multiplexer whose selects are A (MSB) and B. What are I₀ to I₃?
4. How many 3-to-8 decoders (with enable) make a 4-to-16 decoder?

<details markdown="1"><summary>Answers</summary>

1. 5 × 1.5 + 2 = **9.5 ns**.
2. 16 + 4 + 1 = **21**.
3. AB = 00: only 000 is true, so F = C′ (I₀ = **C′**). AB = 01: only 011, so F = C (I₁ = **C**). AB = 10: only 101, so F = C (I₂ = **C**). AB = 11: only 110, so F = C′ (I₃ = **C′**).
4. **2**: the top input bit drives the enables.
</details>
