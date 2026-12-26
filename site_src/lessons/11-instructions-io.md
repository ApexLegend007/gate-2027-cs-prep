<!-- short: Instructions and I/O -->
<!-- subject: Computer Organization and Architecture -->
<!-- subjectslug: coa -->
<!-- weight: instructions and addressing about 1.8, I/O 0.6, ALU and control 0.1 marks per paper -->
# Instruction formats, addressing modes, memory interfacing, DMA and control units

**Why it matters:** instruction-format and addressing-mode questions appeared in 6 of the 8 papers (2022–2026) and I/O in 5. The 2027 syllabus now names "instruction set and addressing modes, design of ALU, design of control unit (hardwired and microprogrammed), memory interfacing, I/O interface (interrupt and DMA)".

## 1. Sizing an instruction
Work out each field from the number of choices: bits = ⌈log₂ (choices)⌉.
**Example.** 100 distinct instructions need ⌈log₂ 100⌉ = **7** opcode bits. With 16 registers each register field takes **4** bits. A three-register instruction therefore needs 7 + 3 × 4 = **19** bits. In a 32-bit instruction that holds an opcode, two registers and an immediate value, the immediate has 32 − 7 − 4 − 4 = **17** bits.
If the opcode field is **expanded** (variable-length opcodes), count how many codes the shorter instructions leave unused for the longer ones.

## 2. Addressing modes and effective addresses
| Mode | Operand is found… | Effective address |
|---|---|---|
| Immediate | inside the instruction | none |
| Direct | at the address in the instruction | the address field |
| Indirect | at the address stored at that address | memory[address field] |
| Register / register indirect | in a register / at the address in a register | register value |
| Base + offset (displacement) | at base register + offset | base + offset |
| Indexed | at address field + index register | address + index |
| PC-relative | at PC + offset | PC + offset |

Examples: base register 1000 and offset 24 give an effective address of **1024**; PC-relative with PC = 2000 (already pointing past the instruction) and offset −16 gives **1984**. PC-relative addressing makes code position independent; indirect addressing needs an extra memory access.

## 3. Memory interfacing
- A 64K × 8 memory built from 16K × 8 chips needs 64K / 16K = **4** chips; the top two address bits (A15, A14) go to a 2-to-4 decoder that selects the chip, and A13–A0 go to every chip.
- A 4K × 8 memory built from 1K × 4 chips needs (4K/1K) × (8/4) = **8** chips: 4 rows to cover the addresses and 2 chips side by side to make 8 data bits.
- **Rule:** chips = (total capacity) / (chip capacity); bits for the chip select = log₂ (number of rows).

## 4. Interrupts and DMA
- **Programmed I/O** polls a device in a loop (busy waiting). **Interrupt-driven I/O** lets the device signal the CPU. **Vectored** interrupts carry the address of the service routine; **daisy chaining** gives priority by position.
- **DMA** lets a controller move blocks between a device and memory without the CPU for each word. In **burst mode** it holds the bus for the whole block; in **cycle stealing** it takes the bus for one cycle at a time between CPU cycles.
- **Cycle-stealing rate (computed).** A 5 MHz CPU, a DMA controller that moves 2 bytes per stolen cycle and uses 1% of the cycles: 5×10⁶ × 0.01 = 50,000 stolen cycles per second, which move 100,000 bytes/s = **800,000 bits/s**.

## 5. Control unit and ALU
- **Hardwired control:** logic gates generate the control signals. It is fast but hard to change.
- **Microprogrammed control:** each machine instruction runs a sequence of microinstructions kept in a **control store**. It is flexible but slower. A store of 64 microinstructions of 40 bits needs 64 × 40 = **2560** bits.
- A **ripple-carry adder** adds n bits in time proportional to n (the carry ripples); a **carry-lookahead** adder computes carries in parallel with a delay that grows only with log n.

## 6. Traps
- Treating PC-relative offsets as relative to the instruction's own address when the question says the PC is already incremented.
- Counting chips by addresses only and forgetting the data width.
- Using bytes where the question asks for bits per second.
- Confusing cycle stealing (one cycle at a time) with burst mode.

## 7. Practice
1. A processor has 32 registers and 200 instructions, all with three register operands. How many bits per instruction?
2. How many 2K × 8 chips make a 16K × 16 memory?
3. A microprogrammed unit has 128 microinstructions of 32 bits. What is the control-store size in bits?

<details markdown="1"><summary>Answers</summary>

1. Opcode ⌈log₂ 200⌉ = 8, registers 3 × 5 = 15, total **23** bits.
2. (16K/2K) × (16/8) = 8 × 2 = **16** chips.
3. 128 × 32 = **4096** bits.
</details>
