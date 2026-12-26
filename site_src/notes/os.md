# Notes: Operating System

The syllabus: system calls, processes, threads, inter-process communication, concurrency and synchronization, deadlock, CPU and I/O scheduling, memory management and virtual memory, file systems.

## System calls, processes and threads
{{stat OS|System calls/processes/threads/IPC}} {{lesson processes-file-systems}}
### Foundation
- **User mode and kernel mode;** a **system call** is a controlled entry into the kernel (a trap).
- **Process:** a program in execution with its own address space and a **process control block** (PCB). States: new, ready, running, waiting, terminated.
- **Threads** share code, data and open files of their process but have their own stack, registers and program counter; user-level threads are cheap but one blocking call blocks all of them, kernel-level threads are scheduled separately.
- **fork():** returns 0 in the child and the child's id in the parent; k successive forks give 2ᵏ processes.
- **IPC:** pipes, message queues, shared memory, sockets.
### Advancing
- **Context switch cost** includes saving and restoring registers and (for processes) switching address spaces, which can flush the TLB.
- **Zombie and orphan processes;** `wait()` collects a child's exit status.
- **Program output questions:** draw the process tree and note which print statements run in which process; buffered output printed before a fork is duplicated.
- **Multithreading models** (many-to-one, one-to-one, many-to-many) and the cost of creating a thread vs a process.

## CPU scheduling
{{stat OS|CPU/IO scheduling}} {{lesson cpu-scheduling-deadlock}}
### Foundation
- **Metrics:** turnaround time = completion − arrival; waiting time = turnaround − burst; response time = first run − arrival.
- **Algorithms:** FCFS, SJF (non-preemptive), SRTF (preemptive SJF), round robin with a time quantum, priority scheduling.
- **SJF/SRTF minimise average waiting time**; round robin gives good response time; FCFS suffers the convoy effect.
### Advancing
- **Gantt-chart procedure:** at every event (arrival or completion or quantum expiry) choose the next process by the rule; list the ready queue explicitly. Tie-breaking rules (arrival order) are stated in the question.
- **Round robin details:** a new arrival that coincides with a quantum expiry normally enters the queue before the preempted process (check the question's convention).
- **Starvation and aging** in priority scheduling; **multilevel feedback queues** move processes between queues.
- **Context-switch overhead:** with quantum q and switch cost s the useful fraction is q/(q + s).
- **Real-time scheduling:** rate-monotonic (fixed priority by period) is schedulable if the utilisation is at most n(2^(1/n) − 1); EDF (earliest deadline first) if utilisation is at most 1.

## Concurrency and synchronization
{{stat OS|Synchronization/concurrency}} {{lesson cpu-scheduling-deadlock}}
### Foundation
- **Race condition:** the result depends on the interleaving of operations on shared data. The **critical section** must be accessed with mutual exclusion.
- **Requirements for a solution:** mutual exclusion, progress, bounded waiting.
- **Semaphores:** wait (P) decrements and blocks at 0; signal (V) increments or wakes a waiter. A binary semaphore works as a mutex; a counting semaphore tracks a number of resources.
- **Classic problems:** producer–consumer (bounded buffer), readers–writers, dining philosophers.
### Advancing
- **Software solutions:** Peterson's algorithm (flags and a turn variable) satisfies all three requirements for two processes; a naïve flag-only solution can deadlock; a turn-only solution forces alternation and violates progress.
- **Hardware support:** test-and-set and compare-and-swap give atomic operations; spinlocks waste CPU while waiting.
- **Counting the possible outputs** of interleaved processes with semaphores: write the semaphore values and check which waits can proceed.
- **Initialisation matters:** wrong initial semaphore values cause deadlock or lost wake-ups; the order of the waits on two semaphores can create deadlock.
- **Monitors and condition variables** wrap mutual exclusion in a language construct.

## Deadlock
{{stat OS|Deadlock}} {{lesson cpu-scheduling-deadlock}}
### Foundation
- **Four necessary conditions:** mutual exclusion, hold and wait, no preemption, circular wait. Break any one to prevent deadlock.
- **Resource-allocation graph:** a cycle is necessary for deadlock; with single-instance resources it is also sufficient.
- **Safe state:** there exists an order in which every process can finish. **Banker's algorithm** avoids deadlock by granting a request only if the state stays safe.
### Advancing
- **Minimum resources to guarantee no deadlock:** with n processes each needing at most m units, the system is deadlock-free if the total R ≥ n(m − 1) + 1.
- **Banker's algorithm steps:** compute the Need matrix (Max − Allocation); repeatedly find a process whose need fits in the available vector, finish it, add its allocation back; the order found is a safe sequence (there may be several).
- **Detection and recovery:** a wait-for graph (for single instances), or the same procedure as the safety test; recover by terminating processes or preempting resources.
- **Unsafe is not the same as deadlocked,** but a deadlocked state is unsafe.

## Memory management and virtual memory
{{stat OS|Memory management/virtual memory}} {{lesson virtual-memory}}
### Foundation
- **Contiguous allocation:** first fit, best fit, worst fit; **external fragmentation** (free space in small pieces) and **internal fragmentation** (waste inside an allocated block).
- **Paging:** the logical address splits into page number and offset; the page table maps pages to frames; the number of page-table entries is the number of pages; the page size equals the frame size.
- **Page table size** = number of pages × entry size; a multilevel page table reduces space.
- **Page replacement:** FIFO, optimal, LRU; a page fault occurs when a needed page is not in memory.
- **Effective access time** EAT = (1 − p)·memory time + p·fault service time.
### Advancing
- **TLB:** EAT with a TLB = hit ratio × (TLB + memory) + miss ratio × (TLB + 2 × memory) for a single-level page table, and more levels add more memory accesses on a miss.
- **Belady's anomaly:** FIFO can have more faults with more frames; LRU and optimal are stack algorithms and never show it.
- **Multi-level page table design:** choose the bits per level so each table fits in one page.
- **Page-fault counting:** simulate the reference string and mark hits and faults; for a given number of frames compare algorithms.
- **Thrashing:** too many processes cause constant page faults; the working-set model limits the multiprogramming level.
- **Segmentation** and **inverted page tables** appear occasionally; demand paging brings a page in only when it is first referenced.

## File systems and I/O
{{stat OS|File systems}} {{lesson processes-file-systems}}
### Foundation
- **File allocation:** contiguous, linked, indexed. **Unix inode:** direct pointers plus single, double and triple indirect blocks.
- **Directory structures** (single level, tree, acyclic graph) and **free-space management** (bitmap, linked list).
- **Disk scheduling:** FCFS, SSTF, SCAN (elevator), C-SCAN, LOOK; **disk access time** = seek + rotational latency + transfer time.
### Advancing
- **Maximum file size** with an inode: (direct + P + P² + P³) blocks of data, with P = block size / pointer size; use only the levels the question allows.
- **Disk-scheduling trace:** compute the total head movement from the sequence of cylinders; SCAN goes to the end of the disk (LOOK stops at the last request).
- **Average rotational latency** is half a rotation; the transfer time of one block = block size / transfer rate; sectors per track and rotation speed give the rate.
- **Buffering, caching and spooling** hide I/O latency; RAID levels trade capacity, speed and fault tolerance.

## Practice questions with answers
**Processes, scheduling and synchronization**
1. How many processes exist after `fork(); fork(); fork();` (including the original)?
2. Non-preemptive SJF: P1 (arrives 0, burst 7), P2 (2, 4), P3 (4, 1), P4 (5, 4). What is the average waiting time? (Break ties by arrival.)
3. Round robin with quantum 2: P1 (arrives 0, burst 5), P2 (1, 3), P3 (2, 1). A process arriving at the moment a quantum expires enters the queue before the preempted one. What is the average waiting time?
4. A counting semaphore starts at 3; five waits and two signals are executed. How many processes are blocked at the end, and what is the value?
5. Four processes each need at most 3 units of one resource. What is the least total number of units that guarantees no deadlock?
6. 12 units in total. Allocated / maximum: P0 5/10, P1 2/4, P2 2/9. Is the state safe?

**Memory**
7. 32-bit virtual addresses, 4 KB pages, 4-byte page-table entries, single-level table: size of the page table?
8. TLB hit ratio 90%, TLB access 10 ns, memory access 100 ns, single-level page table. What is the effective access time?
9. Reference string 1 2 3 4 1 2 5 1 2 3 4 5: page faults with FIFO for 3 frames and 4 frames, and with LRU for 3 frames?

**Files and disks**
10. A file system with 1 KB blocks, 4-byte pointers and 12 direct pointers plus one single indirect pointer: largest file?
11. Head at cylinder 53, requests 98, 183, 37, 122, 14, 124, 65, 67. Total head movement for FCFS and for SSTF?

<details markdown="1"><summary>Answers</summary>

1. 2³ = **8**.
2. Order P1 (0–7), P3 (7–8), P2 (8–12), P4 (12–16); waits 0, 6, 3, 7: average **4**.
3. Completion times 9, 8 and 5 give waiting times 4, 4 and 2: average **10/3 ≈ 3.33**.
4. The first three waits succeed (value 0), the other two block, and the two signals wake them: **0 blocked, value 0**.
5. n(m − 1) + 1 = 4 × 2 + 1 = **9**.
6. Available 12 − 9 = 3. P1 needs 2 and finishes (available 5), P0 needs 5 and finishes (available 10), P2 needs 7: **safe**, order P1, P0, P2.
7. 2²⁰ entries × 4 B = **4 MB**.
8. 0.9 × 110 + 0.1 × 210 = **120 ns**.
9. FIFO: **9** with 3 frames and **10** with 4 frames (Belady's anomaly); LRU with 3 frames: **10**.
10. (12 + 256) × 1 KB = **268 KB**.
11. FCFS **640**; SSTF **236**.
</details>
