<!-- short: Pipelining -->
<!-- subject: Computer Organization and Architecture -->
<!-- subjectslug: coa -->
<!-- weight: about 2 marks per paper, in 7 of 8 past papers -->
# Pipelining, hazards and CPU performance

**Why it matters:** pipelining questions appeared in 7 of the 8 papers (2022–2026); the 2027 syllabus lists instruction pipelining and pipeline hazards.

## 1. The core formulas
For a k-stage pipeline running n instructions with no stalls:
- Cycles = **k + n − 1** (the first instruction takes k cycles, each later one adds 1).
- Without pipelining, n instructions take n × k cycles (if each takes k cycles).
- **Speedup** = n·k / (k + n − 1). As n grows, speedup → k.

**Example.** k = 5, n = 100: cycles = 104, speedup = 500/104 ≈ **4.81**.

## 2. Clock period
The clock must fit the **slowest stage plus latch/register overhead**.
**Example.** Stage delays 200, 300, 250, 150 ps with 20 ps latch overhead: clock = 300 + 20 = **320 ps**. Non-pipelined time per instruction = 200 + 300 + 250 + 150 = 900 ps. Ideal speedup = 900/320 ≈ **2.81**, less than the 4 stages because the stages are unbalanced.

## 3. CPI and execution time
- Execution time = instruction count × CPI × clock period.
- Stalls add to CPI: CPI = 1 + (stall cycles per instruction).
- **Example.** 20% of instructions are branches, each costing 2 extra cycles: CPI = 1 + 0.2 × 2 = **1.4**.
- **Weighted CPI.** 50% of instructions take 1 cycle, 30% take 2, 20% take 4: CPI = 0.5 + 0.6 + 0.8 = **1.9**. On a 2 GHz clock this is 2000 / 1.9 ≈ **1053 MIPS**.

## 4. Hazards
- **Structural:** two instructions need the same hardware in the same cycle.
- **Data:** an instruction needs a result an earlier one has not produced yet. Types: RAW (read after write, the common one), WAR, WAW. Fixes: forwarding (bypassing), stalling.
- **Control:** a branch changes the next instruction. Fixes: stall, predict, delayed branch.

How many stall cycles a RAW hazard needs depends on whether the design has forwarding and when the register file is written and read. A well-posed question states this; use only the assumptions the question gives.

## 5. Traps
- Using k × n for the pipelined time (it is k + n − 1).
- Forgetting the latch overhead in the clock period.
- Using the average stage delay instead of the maximum.
- Mixing up ns, ps and GHz.

## 6. Practice
1. A 4-stage pipeline runs 50 instructions with no stalls. Cycles, and speedup over non-pipelined?
2. CPI is 1.4 and the clock is 2 GHz. Time per instruction?
3. Which hazard type is "load then immediate use of the loaded register"?

<details markdown="1"><summary>Answers</summary>

1. Cycles = 4 + 50 − 1 = **53**; speedup = 200/53 ≈ **3.77**.
2. 1.4 × 0.5 ns = **0.7 ns**.
3. A **data hazard (RAW)**.
</details>
