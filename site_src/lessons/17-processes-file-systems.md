<!-- short: Processes and file systems -->
<!-- subject: Operating System -->
<!-- subjectslug: os -->
<!-- weight: processes, threads and IPC about 1.2 marks per paper (5 of 8 papers); file systems 0.8 (3 of 8) -->
# Processes, threads, memory allocation and file systems

**Why it matters:** the syllabus lists "system calls, processes, threads, inter-process communication ... memory management ... file systems". Processes and threads appeared in 5 of the 8 papers and file systems in 3.

## 1. Processes and threads
- **Process states:** new → ready → running → (waiting ↔ ready) → terminated. A running process goes back to ready when its time slice ends or it is preempted; to waiting when it asks for I/O.
- **Thread vs process:** threads of one process **share** code, data, heap and open files but each has its own stack, registers and program counter. Switching threads is cheaper than switching processes. A context switch saves the registers, program counter and stack pointer (and, between processes, the memory-management state).
- **`fork()`** creates a copy of the calling process; it returns 0 in the child and the child's id in the parent. After n independent `fork()` calls in a row there are 2ⁿ processes, so 2ⁿ − 1 children. A **zombie** is a terminated process whose parent has not yet called `wait()`.
- **System calls** switch from user mode to kernel mode (a trap), do the work, and return.
- **IPC:** pipes, message queues, shared memory (fastest, needs synchronization) and sockets.

## 2. Contiguous memory allocation
Free holes (KB) in memory order: 100, 500, 200, 300, 600. Place processes of 212, 417, 112 and 426 KB in this order (computed):
- **First fit** (first hole that is big enough): 212 goes into 500 (288 left), 417 into 600 (183 left), 112 into 288 (176 left), and 426 **cannot be placed**.
- **Best fit** (smallest hole that is big enough): 212 into 300, 417 into 500, 112 into 200, 426 into 600. **All four fit.**
- **Worst fit** (largest hole): 212 into 600, 417 into 500, 112 into 388, and 426 cannot be placed.
- **External fragmentation:** free memory is split into pieces too small to use. **Internal fragmentation:** space wasted inside an allocated block (for example the unused end of the last page).

## 3. File allocation and inodes
- **Contiguous:** fast direct access, but external fragmentation and hard to grow.
- **Linked:** each block holds a pointer to the next. With 1024-byte blocks and 4-byte pointers, 1020 bytes of data fit per block, so a 10,000-byte file needs ⌈10000 / 1020⌉ = **10** blocks. Direct access is slow.
- **Indexed:** an index block lists the data blocks. With 1 KB blocks and 4-byte pointers one index block holds 256 pointers, so a single-level index limits a file to 256 KB.
- **Unix inode:** 10 direct pointers, one single indirect, one double indirect and one triple indirect pointer. With 4 KB blocks and 4-byte pointers (1024 pointers per block), the maximum file size using direct, single and double indirect blocks is (10 + 1024 + 1024²) × 4096 = **4,299,202,560** bytes (about 4 GB).
- **Free-space management:** a bitmap (1 bit per block) or a linked list of free blocks.

## 4. Traps
- Forgetting that the child process also runs the code after `fork()`.
- Counting the space taken by the pointers inside a linked-allocation block.
- Using the wrong pointer count per block (block size ÷ pointer size).
- Comparing hole-placement strategies with the holes in a different order.

## 5. Practice
1. A process runs `fork(); fork();` once. How many processes exist afterwards?
2. With 2 KB blocks and 4-byte pointers, how many pointers fit in one index block?
3. Holes of 90, 40 and 70 KB (in this order) and a request for 60 KB: which hole does best fit choose?

<details markdown="1"><summary>Answers</summary>

1. 2² = **4** processes (including the original).
2. 2048 / 4 = **512**.
3. The holes that fit are 90 and 70; best fit picks the smaller, **70 KB**.
</details>
