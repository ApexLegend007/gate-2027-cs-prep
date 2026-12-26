# Notes: Computer Organization and Architecture

The 2027 syllabus: instruction set and addressing modes, design of ALU, design of control unit (hardwired and microprogrammed), memory interfacing and hierarchy (performance, cache memory mapping), I/O interface (interrupt and DMA), instruction pipelining and hazards.

## Instruction set and addressing modes
{{stat COA|Instructions & addressing modes}} {{lesson instructions-io}}
### Foundation
- **Instruction format:** opcode plus operand fields. Field widths come from the number of choices: ⌈log₂ N⌉ bits.
- **Instruction types:** data transfer, arithmetic/logic, control flow (branch, call, return), I/O. **Load–store (RISC)** architectures access memory only through load and store; **CISC** allows memory operands in many instructions.
- **Addressing modes:** immediate, direct, indirect, register, register-indirect, indexed, base-plus-offset, PC-relative, stack.
- **Number of addresses:** 0-address (stack machines), 1-address (accumulator), 2-address, 3-address instructions.
### Advancing
- **Effective-address calculation:** base + offset, address + index, PC + offset (the PC usually already points to the next instruction). Indirect modes need an extra memory access.
- **Expanding opcodes:** shorter instructions leave unused codes that longer ones reuse; count the free codes at each level.
- **Instruction size and memory:** the instruction size should divide into the word size so instructions are aligned; addressable space follows from the address field.
- **RISC vs CISC trade-offs:** fixed-length instructions simplify decoding and pipelining; variable-length instructions save code space.
- **Procedure calls** push the return address (and often registers) on the stack.

## ALU and control unit
{{stat COA|ALU / data path / control unit}} {{lesson instructions-io}}
### Foundation
- **ALU:** performs arithmetic and logic operations and sets status flags (zero, carry, sign, overflow).
- **Datapath:** registers, ALU and buses; an instruction executes in steps: fetch, decode, execute, memory access, write back.
- **Control unit** generates the control signals for each step. **Hardwired:** logic gates, fast, hard to change. **Microprogrammed:** a control store holds microinstructions; flexible, slower.
### Advancing
- **Microprogram size:** control store = number of microinstructions × microinstruction width; horizontal microcode uses wide words with little decoding, vertical microcode encodes the fields and needs decoders.
- **Adders:** ripple-carry delay grows with n; carry-lookahead uses generate/propagate terms; carry-select and carry-skip are intermediate designs.
- **Single-cycle vs multicycle:** the single-cycle clock must fit the slowest instruction; a multicycle design uses a shorter clock and different cycle counts per instruction.
- **Datapath questions:** trace which multiplexers and register-enable signals are active for each instruction type (register, load, store, branch).

## Memory hierarchy and cache
{{stat COA|Cache & memory hierarchy}} {{lesson cache-memory}}
### Foundation
- **Hierarchy:** registers, cache, main memory, secondary storage; faster is smaller and costlier. Locality of reference (temporal and spatial) makes caches work.
- **Cache address split:** tag | index | offset. Offset = log₂(block size); index = log₂(number of sets); tag = the remaining bits.
- **Mapping:** direct-mapped (one line per block), k-way set-associative, fully associative (no index).
- **Performance:** hit ratio, miss penalty, average memory access time AMAT = hit time + miss rate × miss penalty.
### Advancing
- **Two-level caches:** AMAT = H₁ + m₁(H₂ + m₂ · memory time) with m₂ the local miss rate of L2.
- **Write policies:** write-through (memory updated at every write) vs write-back (dirty bit, memory updated on replacement); write-allocate vs no-write-allocate.
- **Miss types:** compulsory, capacity and conflict; associativity reduces conflict misses.
- **Replacement:** LRU, FIFO, random; trace a reference string with the policy to count hits.
- **Tag-store size:** number of lines × (tag bits + valid bit [+ dirty bit]).
- **Virtual memory interplay:** TLB reach = entries × page size; a physically indexed cache can overlap TLB lookup with indexing when the index bits fit inside the page offset.
- **Memory interfacing:** chips = capacity/chip capacity; the high address bits drive a decoder that selects the chip, the low bits go to all chips.

## Pipelining and hazards
{{stat COA|Pipelining, hazards, CPU performance}} {{lesson pipelining}}
### Foundation
- **Time:** k stages and n instructions take k + n − 1 cycles; speedup over non-pipelined n·k is n·k/(k + n − 1), approaching k.
- **Clock period** = slowest stage + register overhead.
- **Hazards:** structural (resource conflict), data (RAW, WAR, WAW) and control (branches). Remedies: stalls, forwarding (bypassing), branch prediction.
- **CPI** = 1 + average stall cycles per instruction; execution time = instruction count × CPI × clock period.
### Advancing
- **RAW hazard stalls** depend on the design (with or without forwarding, when the register file is written and read); a load followed by an instruction that uses its result still needs a stall even with forwarding (the load-use hazard).
- **Branch penalty:** CPI = 1 + (branch frequency × misprediction rate × penalty).
- **Imbalanced stages** limit speedup to (sum of stage delays)/(clock period).
- **Throughput vs latency:** pipelining improves throughput; the latency of one instruction does not drop (it can rise due to register overhead).
- **Performance comparison:** compare time per instruction = CPI/clock rate, not clock rate alone; MIPS = clock rate/(CPI × 10⁶).

## I/O: interrupts and DMA
{{stat COA|I/O (interrupt, DMA, disk)}} {{lesson instructions-io}}
### Foundation
- **Programmed I/O** polls the device in a loop; **interrupt-driven I/O** lets the device interrupt the CPU; **DMA** moves blocks between a device and memory without the CPU handling each word.
- **Interrupt handling:** finish the current instruction, save state, find the service routine (vectored interrupts carry its address), run it, restore state.
- **DMA modes:** burst (holds the bus for the whole block) and cycle stealing (one bus cycle at a time).
### Advancing
- **Priorities:** daisy chaining, a priority encoder, or masking decide which interrupt is served first.
- **Cycle stealing arithmetic:** data rate = (stolen cycles per second) × (bytes per cycle); the fraction of CPU time lost equals the fraction of stolen cycles.
- **Bus arbitration** decides which device is bus master when several request the bus.
- **Efficiency:** polling wastes CPU time for slow devices; interrupts have overhead per event, so for very fast devices DMA is better.

## Practice questions with answers
**Instructions and addressing**
1. A machine has 64 registers and 100 instructions, each with three register operands. How many bits per instruction?
2. An indexed instruction has address field 200 and the index register holds 500. What is the effective address?
3. A 32K × 8 memory is built from 8K × 4 chips. How many chips are needed?

**Cache**
4. A direct-mapped cache of 32 KB with 64-byte blocks and 32-bit addresses: how many offset, index and tag bits?
5. The same cache made 4-way set-associative: how many index and tag bits?
6. Hit time 2 ns, miss rate 5%, miss penalty 100 ns. What is the average memory access time?
7. A direct-mapped cache with 4 lines gets the block references 0, 4, 8, 0, 4, 8. How many misses?

**Pipelining and control**
8. A 5-stage pipeline with no stalls executes 100 instructions. How many cycles?
9. Stage delays are 2, 3, 2, 4 and 2 ns and the pipeline register adds 0.5 ns. What is the speedup over a non-pipelined design for a very long program (non-pipelined time per instruction = 13 ns)?
10. Branches are 20% of instructions, 60% of them mispredicted, each misprediction costing 3 cycles. What is the CPI (base CPI 1)?
11. A microprogrammed control store has 256 microinstructions of 48 bits. How many bytes?

**I/O**
12. A device sends 1 MB/s, one interrupt per byte, and each interrupt costs the CPU 0.4 µs. What fraction of the CPU time goes to servicing the device?

<details markdown="1"><summary>Answers</summary>

1. Opcode ⌈log₂ 100⌉ = 7; registers 3 × 6 = 18; total **25** bits.
2. 200 + 500 = **700**.
3. (32K/8K) × (8/4) = 4 × 2 = **8** chips.
4. Offset 6; lines = 32K/64 = 512, index 9; tag 32 − 15 = **17** bits.
5. Sets = 512/4 = 128: index **7**, tag **19**.
6. 2 + 0.05 × 100 = **7 ns**.
7. Blocks 0, 4 and 8 all map to line 0 (mod 4), so every reference replaces the last one: **6** misses.
8. 5 + 100 − 1 = **104** cycles.
9. Clock = 4 + 0.5 = 4.5 ns; speedup = 13/4.5 ≈ **2.89**.
10. 1 + 0.2 × 0.6 × 3 = **1.36**.
11. 256 × 48 = 12,288 bits = **1,536 bytes**.
12. 10⁶ interrupts/s × 0.4 µs = 0.4: **40%**.
</details>
