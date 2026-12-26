<!-- short: Numbers and K-maps -->
<!-- subject: Digital Logic -->
<!-- subjectslug: digital-logic -->
<!-- weight: about 2.4 marks per paper, in all 8 past papers -->
# Number representation and K-maps

**Why it matters:** number representation and arithmetic appeared in all 8 papers (2022–2026), and Boolean minimisation in 6 of 8. The 2027 syllabus names K-maps and the tabular method, and fixed-point and floating-point arithmetic.

## 1. Two's complement
With n bits, two's complement represents **−2ⁿ⁻¹ to 2ⁿ⁻¹ − 1**. To negate: invert all bits and add 1.

**Example (8 bits).** +5 = 00000101. Invert: 11111010. Add 1: **11111011** = −5. (Checked by script.)

**Overflow in addition.** It happens when two numbers of the **same sign** give a result of the opposite sign. In 8 bits, 100 + 50 = 150 does not fit (max 127), and the stored result is 150 − 256 = **−106**.

Other forms: sign-magnitude has two zeros (+0 and −0) and one's complement also has two; two's complement has one.

## 2. IEEE 754 single precision
32 bits: 1 sign, 8 exponent (bias 127), 23 fraction. For normal numbers, value = (−1)^s × 1.fraction × 2^(exponent − 127).

**Example.** Encode −6.5. 6.5 = 110.1₂ = 1.101₂ × 2². Sign = 1, exponent = 2 + 127 = 129 = 10000001, fraction = 101 followed by zeros. Bits: 1 10000001 10100000000000000000 = **0xC0D00000**. (Checked by script.)

**Decode.** 0x40490FDB has sign 0, exponent 0x80 = 128 → 2¹, and the value is about **3.14159274** (the float nearest to π).

Special cases: exponent all 0 means zero or subnormal; exponent all 1 means infinity or NaN.

## 3. Boolean minimisation with a K-map
A K-map arranges minterms in Gray-code order so that adjacent cells differ in one variable. Group 1s in rectangles of size 1, 2, 4, 8 (powers of 2, wrapping around the edges). Bigger groups give simpler terms. Each variable that changes inside the group disappears from the term.

**Example.** F(A,B,C,D) = Σm(0, 2, 5, 7, 8, 10, 13, 15).
- Minterms 0, 2, 8, 10 form a group of four where B and D are both 0: term **B′D′**.
- Minterms 5, 7, 13, 15 form a group of four where B and D are both 1: term **BD**.
- So F = B′D′ + BD. (I checked this against the full truth table.)

The **tabular (Quine–McCluskey) method** does the same thing systematically: group minterms by the number of 1s, merge pairs that differ in one bit to get prime implicants, then choose a minimum cover.

## 4. Traps
- Reading the K-map in binary order instead of Gray order.
- Leaving out wrap-around groups.
- Treating "don't care" cells as required ones (you may use them only if they make a group bigger).
- Mixing signed and unsigned interpretations of the same bit pattern.

## 5. Practice
1. Write −12 in 8-bit two's complement.
2. Decode the sign of the float with bits 1 01111110 000…0 (exponent field 126, fraction 0).
3. How many bits do you need to represent −100 to +100 in two's complement?

<details markdown="1"><summary>Answers</summary>

1. 12 = 00001100; invert 11110011; add 1 → **11110100**.
2. The sign bit is 1 so it is negative; the value is −1.0 × 2^(126−127) = **−0.5**.
3. 7 bits cover −64..63; 8 bits cover −128..127. So **8 bits**.
</details>
