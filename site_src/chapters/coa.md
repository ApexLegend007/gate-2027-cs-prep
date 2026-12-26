## Instruction set and addressing modes
### Addressing modes, one by one
An **addressing mode** says where the operand is. Use `M[x]` for "the memory word at address x".

- **Immediate:** the operand is inside the instruction (`ADD R1, #5`). No memory access for the operand.
- **Direct:** the address field is the operand's address. Operand = `M[A]`. One memory access.
- **Indirect:** the address field points to a word that holds the address. Operand = `M[M[A]]`. Two accesses.
- **Register:** the operand is in a register. No memory access.
- **Register indirect:** the register holds the address. Operand = `M[R]`.
- **Indexed:** effective address = address field + index register. Good for arrays.
- **Base-register:** effective address = base register + offset. Good for relocating programs.
- **PC-relative:** effective address = PC + offset. Good for branches, and the code works wherever it is loaded.

**Worked example.** `M[100] = 200`, `M[200] = 300`, `R1 = 100`. For `LOAD 100`: direct gives 200, immediate gives 100, indirect gives `M[200]` = 300, register-indirect through R1 gives `M[100]` = 200.

**Exam tip.** Count memory accesses when asked about time. Indirect costs one more access than direct.

### Expanding opcodes
A fixed instruction length with a variable opcode length lets you fit more instructions. The method is to count free codes level by level.

**Worked example.** A 16-bit instruction has 4-bit fields. Three-address instructions use a 4-bit opcode and three 4-bit addresses; if 14 are used, 16 − 14 = 2 opcodes are free. Each free code is extended by 4 more bits (an 8-bit opcode, two addresses) into 16 two-address codes, giving up to 2 × 16 = 32. If 30 two-address instructions are used, the free codes left are 32 − 30 = 2. Extending these by another 4 bits gives 2 × 16 = 32 one-address instructions.

**Rule.** Free codes at the next level = (free codes at this level) × 2^(extra bits).

### Instruction size, address bits and memory
- Address bits = log₂(number of addressable units). A 64 MB byte-addressable memory needs 26 bits.
- Instruction length = opcode bits + operand-field bits. With 5-bit opcodes, 6-bit register fields and two registers, the length is 5 + 12 = 17 bits, usually padded to a whole word.
- If the memory is word-addressed, the word size sets the address count. A 1 MB memory with 4-byte words needs only 18 address bits.

**Common mistake.** Forgetting that byte-addressable and word-addressable memories need different address widths for the same size.

### RISC vs CISC and procedure calls
- **RISC:** fixed length, load-store, many registers, simple decoding, easy to pipeline.
- **CISC:** variable length, memory operands, complex instructions, smaller programs, harder to pipeline.
- **A call** pushes the return address (the PC of the next instruction) on the stack and jumps. **A return** pops it into the PC. Nested calls grow the stack, so deep recursion can overflow it.

## ALU and control unit
### ALU, flags and adders
The ALU does arithmetic and logic and sets **flags**: Zero, Sign (negative), Carry, Overflow.

- **Carry** is about unsigned overflow: a carry out of the top bit.
- **Overflow** is about signed overflow: the carry into the sign bit differs from the carry out of it, V = C_in(MSB) ⊕ C_out(MSB). Equivalently, two operands with the same sign produce a result with the other sign.
- **Ripple-carry adder:** n full adders in a chain. The delay is about n × (carry delay).
- **Carry-lookahead:** generate G = A·B and propagate P = A ⊕ B. Then C₍ᵢ₊₁₎ = Gᵢ + Pᵢ·Cᵢ, which can be expanded so every carry is computed in two-level logic.

**Worked example.** 8-bit 2's complement: 100 + 50 = 150 in binary 01100100 + 00110010 = 10010110. Both operands are positive and the result's sign bit is 1, so overflow = 1. Carry out of the top bit is 0.

### Hardwired vs microprogrammed control
| | Hardwired | Microprogrammed |
|---|---|---|
| Built from | gates, state counter, decoder | control store (ROM) and a micro-sequencer |
| Speed | faster | slower (a fetch from the control store per step) |
| Changing it | redesign the hardware | rewrite the microcode |
| Suits | RISC, simple instruction sets | CISC, complex instructions |

**Control store size** = number of microinstructions × width of one microinstruction.

**Horizontal** microinstructions have one bit per control signal: wide words, many things in parallel, no decoding. **Vertical** microinstructions encode groups of signals in fields: narrow words, need decoders, slower.

**Worked example.** 40 control signals in 6 mutually exclusive groups of sizes 4, 6, 8, 10, 6, 6. Vertical encoding needs ⌈log₂(n+1)⌉ bits per group if "no signal" is allowed: 3 + 3 + 4 + 4 + 3 + 3 = 20 bits instead of 40.

### Single-cycle vs multicycle
In a **single-cycle** design every instruction takes one clock, so the clock period equals the slowest instruction. In a **multicycle** design the clock equals the slowest step, and instructions use different numbers of cycles. Compare with average CPI × period.

**Worked example.** Steps take 200, 100, 200, 200, 100 ps (fetch, decode, execute, memory, write back). Single-cycle period = 800 ps. Multicycle period = 200 ps, and a load takes 5 cycles = 1000 ps. Single-cycle is faster for a load, but a 4-cycle ALU instruction takes 800 ps in multicycle, the same as single-cycle. So the benefit depends on the instruction mix.

## Memory hierarchy and cache
### Address split: tag, index, offset
For a cache with **block size B bytes**, **C bytes total** and **associativity k**:

- Number of blocks = C / B
- Number of sets = C / (B × k)
- Offset bits = log₂ B
- Index bits = log₂ (number of sets)
- Tag bits = address bits − index − offset

**Worked example.** 32-bit address, 16 KB cache, 64-byte blocks, 4-way. Blocks = 256, sets = 64. Offset = 6, index = 6, tag = 32 − 12 = 20 bits.

Direct-mapped is k = 1 (index = log₂ blocks). Fully associative is k = number of blocks (index = 0 bits, the whole block address is the tag).

### Mapping and placement
- **Direct-mapped:** block j goes to line j mod N. Fast, simple, but two hot blocks can fight over a line (conflict misses).
- **Set-associative:** block j goes to set j mod S, any way within it. A compromise.
- **Fully associative:** any line. Fewest conflicts, but every tag must be compared.

**Worked trace.** Direct-mapped cache with 4 lines. Block addresses 0, 4, 0, 4: 0 maps to line 0, 4 maps to line 0, so each access evicts the other. Four misses, no hits. With 2-way, both fit in set 0: 2 misses then 2 hits.

### Average access time and write policies
- **AMAT = hit time + miss rate × miss penalty.**
- **Two levels:** AMAT = H₁ + m₁ × (H₂ + m₂ × M), where m₂ is the *local* miss rate of L2.
- **Write-through:** every write goes to memory too. Simple, always consistent, more traffic (often with a write buffer).
- **Write-back:** write only the cache and set a dirty bit. Memory is written when a dirty line is evicted.
- **Write-allocate:** on a write miss, fetch the block, then write. **No-write-allocate:** write straight to memory. Write-back usually pairs with write-allocate.

**Worked example.** H₁ = 1 cycle, m₁ = 5%, H₂ = 10, m₂ = 20%, M = 100. AMAT = 1 + 0.05 × (10 + 0.2 × 100) = 1 + 0.05 × 30 = 2.5 cycles.

### Miss types and replacement
The three Cs: **compulsory** (first touch), **capacity** (the working set exceeds the cache) and **conflict** (too many blocks map to one set). More associativity cuts conflict misses; a bigger cache cuts capacity misses; a bigger block can cut compulsory misses.

Replacement policies: **LRU** (evict the least recently used), **FIFO** (oldest), random. To count hits, keep an ordered list and update it on each access.

**Worked trace (fully associative, 3 lines, LRU).** Sequence 1 2 3 1 4 2: miss 1, miss 2, miss 3, hit 1, miss 4 (evict 2, the least recent), miss 2 (evict 3). Hits: 1.

### Tag store and memory interfacing
Tag-store bits = lines × (tag + valid + dirty if write-back). In the earlier example, 256 lines × (20 + 1) = 5,376 bits (write-through); add 256 dirty bits for write-back.

**Interfacing:** to build a memory of N × w bits from chips of n × v bits, you need (N / n) × (w / v) chips. The low address bits go to every chip. The high address bits go to a decoder that selects a row of chips.

**Worked example.** 64K × 16 from 16K × 8 chips: (64K/16K) × (16/8) = 4 × 2 = 8 chips. The decoder takes the top 2 of 16 address bits.

## Pipelining and hazards
### Time, speedup and CPI
With k stages, n instructions and no stalls, time = (k + n − 1) cycles. Speedup over a non-pipelined machine with the same total work: n·k/(k + n − 1), approaching k for large n.

**Clock period** = slowest stage delay + pipeline register delay.

**Worked example.** Stage delays 200, 250, 150, 300, 200 ps, register overhead 20 ps. Pipelined clock = 320 ps. Non-pipelined time per instruction = 1,100 ps. Speedup (large n) = 1100/320 = 3.44, not 5, because stages are unbalanced and registers cost time.

**CPI = 1 + stall cycles per instruction.** Execution time = instructions × CPI × clock period.

### Hazards and fixes
- **Structural:** two instructions need the same unit. Fix: duplicate the unit, or stall.
- **Data:** RAW (read after write) is the real one in an in-order pipeline; WAR and WAW arise only with reordering.
- **Control:** a branch is not known until later, so the fetched instructions may be wrong.

**Forwarding** passes a result from the ALU output to the next instruction's input without waiting for write-back. A **load-use** hazard still needs one stall even with forwarding, because the data is only available after the memory stage.

**Worked example.** `LW R1, 0(R2)` then `ADD R3, R1, R4`, with forwarding: 1 stall cycle. Without forwarding, the stall depends on whether the register file writes in the first half of the cycle and reads in the second half (commonly 2 stalls).

### Branch penalty and performance
CPI = 1 + (branch fraction × misprediction rate × penalty cycles).

**Worked example.** 20% branches, 30% mispredicted, penalty 3 cycles: CPI = 1 + 0.2 × 0.3 × 3 = 1.18. With always-stall (penalty applies to every branch): 1 + 0.2 × 3 = 1.6.

Pipelining raises **throughput**, not the latency of one instruction.

## I/O: interrupts and DMA
### Programmed I/O, interrupts and DMA
- **Programmed (polling):** the CPU loops checking a status flag. Simple, wasteful.
- **Interrupt-driven:** the device signals when ready. The CPU saves the PC and flags, runs the **interrupt service routine (ISR)**, then returns. A vectored interrupt gives the ISR address directly.
- **DMA:** a controller moves a block between device and memory with no CPU involvement per word. The CPU only sets up (address, count, direction) and gets one interrupt at the end.

### DMA modes and cycle stealing
- **Burst (block) mode:** the DMA controller holds the bus for the whole block. The CPU is blocked for that time.
- **Cycle stealing:** the DMA takes the bus for one word at a time and gives it back, so the CPU slows down a little.
- **Transparent:** the DMA uses the bus only when the CPU is not using it.

**Worked example (cycle stealing).** A device transfers 1 word per 1 µs (a 4-byte word at 4 MB/s). Each steal takes 100 ns. The DMA uses 100 ns / 1 µs = 10% of bus time, so the CPU keeps about 90%.

### Priorities and bus arbitration
With several interrupts, a **priority** decides which is served first. A **daisy chain** passes the grant signal along the devices so the nearest one wins. **Bus arbitration** (centralised or distributed) decides who gets the bus. DMA requests are normally higher priority than the CPU for the bus.

**Efficiency of interrupts vs polling.** If an ISR takes t_isr and a device interrupts every T, the CPU spends t_isr/T of its time on I/O.

## Instruction set and addressing modes
### Effective-address calculation
Effective address (EA) is the address actually sent to memory. Direct: EA = A. Indirect: EA = M[A]. Register indirect: EA = R. Indexed: EA = A + X. Base-register: EA = B + offset. PC-relative: EA = PC + offset, with the PC already pointing past the current instruction (add the instruction length when the question says so). Example: PC = 2000, instruction length 4, offset +20 gives EA = 2024.

## ALU and control unit
### ALU
An ALU combines an adder, logic gates and a shifter, with a **function-select** input choosing the operation. Subtraction uses the adder with B inverted and carry-in 1. The ALU outputs status flags (zero, carry, sign, overflow) that conditional branches test. The ALU's delay often sets the clock period.

## Memory hierarchy and cache
### Performance
Hit ratio h and miss ratio 1 − h. With cache time tc and memory time tm: simultaneous access gives average = h·tc + (1 − h)·tm; hierarchical (look in cache first, then memory) gives h·tc + (1 − h)(tc + tm). Always check which model the question states.

### Two-level caches
Local miss rate (misses ÷ accesses to that level) differs from global miss rate (misses ÷ CPU accesses). Global L2 miss rate = m₁ × m₂(local). Example: m₁ = 10%, local m₂ = 40%: global = 4%.

## Pipelining and hazards
### CPI
CPI = total cycles ÷ instructions. For a mix: CPI = Σ (fraction × cycles). Pipelined: CPI = 1 + stalls per instruction. Time = IC × CPI × cycle time. A processor with higher clock but higher CPI may be slower: compare IC × CPI ÷ clock rate.

## I/O: interrupts and DMA
### DMA
The CPU sets the DMA controller registers (memory address, word count, direction) and continues. The controller requests the bus (HOLD), transfers, then interrupts when the count reaches 0. DMA is best for large, fast transfers; for a few bytes, interrupts are cheaper than setup.

## Memory hierarchy and cache
### Hierarchy
Going down: registers, cache (L1, L2, L3), main memory (DRAM), disk. Each level is bigger, slower and cheaper per bit. It works because of **locality**: temporal (a used item is used again soon) and spatial (nearby items are used soon). The aim is an average access time close to the fastest level at a cost close to the slowest.
