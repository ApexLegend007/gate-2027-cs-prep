<!-- short: Sequential circuits -->
<!-- subject: Digital Logic -->
<!-- subjectslug: digital-logic -->
<!-- weight: about 1.8 marks per paper, in 5 of 8 past papers -->
# Sequential circuits: flip-flops, counters and state machines

**Why it matters:** sequential circuits were the third most common Digital Logic topic in 2022–2026, and they produced several numerical (NAT) questions, for example counting the states a circuit visits. The syllabus says "design of combinational and sequential circuits".

## 1. Flip-flops in one table
A flip-flop stores one bit and changes it only on a clock edge. Q is the current value and Q⁺ the value after the clock edge.

| Type | Inputs | Next state Q⁺ |
|---|---|---|
| D | D | D |
| T | T | T ⊕ Q (toggles when T = 1) |
| JK | J, K | J·Q′ + K′·Q (J=K=1 toggles, J=K=0 holds) |
| SR | S, R | S + R′·Q (S=R=1 is not allowed) |

## 2. Counters
- **Ripple (asynchronous) counter:** each flip-flop is clocked by the previous one, so each stage halves the frequency. An n-bit ripple counter counts 0 to 2ⁿ − 1 (modulus 2ⁿ), and the last output has frequency f/2ⁿ.
- **Synchronous counter:** all flip-flops share the clock; the next-state logic decides which toggle.
- **Mod-N counter:** needs ⌈log₂ N⌉ flip-flops.
- **Ring counter:** n flip-flops, one hot bit circulating, **n** states. **Johnson (twisted-ring) counter:** the inverted last output is fed back, **2n** states.

**Examples (computed):**
- A 4-bit ripple counter clocked at 1 MHz: the last output has frequency 1/16 MHz = **62.5 kHz** (period 16 µs).
- A 3-bit ripple counter clocked at 800 Hz: the most significant output runs at 800 / 8 = **100 Hz**.
- A mod-6 counter needs ⌈log₂ 6⌉ = **3** flip-flops.
- A 4-bit Johnson counter cycles through **8** states (I checked this by simulating it).

## 3. Reading a sequential circuit
1. Write the next-state equation for each flip-flop from its type and its input logic.
2. Start from the given initial state and apply the clock repeatedly, writing each new state.
3. Stop when a state repeats. The number of **distinct** states visited is the cycle length (plus any states before it enters the cycle).

## 4. State machines
- **Moore:** the output depends only on the current state. **Mealy:** the output depends on the state and the input, and appears on the transition.
- **Sequence detector for "101" with overlapping allowed:** keep three states for how much of the pattern you have matched (none, "1", "10"). A Mealy machine outputs 1 when it is in "10" and reads 1. On the input 1101011101 it detects the pattern **3** times (positions 2–4, 4–6 and 8–10), which a program confirms.
- To minimise a machine, merge states that produce the same outputs and lead to equivalent states.

## 5. Traps
- Reading a T flip-flop as D: T toggles, D loads.
- Counting the states of a Johnson counter as n instead of 2n.
- Forgetting that a ripple counter's outputs do not change at the same instant (the delay builds up, which can cause glitches).
- Stopping the trace before the state sequence repeats.

## 6. Practice
1. A 3-bit ripple counter is clocked at 800 Hz. What is the frequency of its last output?
2. How many flip-flops does a mod-6 counter need?
3. How many distinct states does a 4-bit ring counter (one hot bit) have? And a 4-bit Johnson counter?

<details markdown="1"><summary>Answers</summary>

1. 800 / 2³ = **100 Hz**.
2. **3**.
3. Ring counter **4**, Johnson counter **8**.
</details>
