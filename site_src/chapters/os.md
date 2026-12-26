## System calls, processes and threads
### Modes, system calls and processes
The CPU runs in **user mode** (restricted) or **kernel mode** (privileged). A **system call** is the controlled way for a program to ask the kernel for a service; it switches to kernel mode through a trap, and back on return.

A **process** is a program in execution with its own address space (code, data, heap, stack), registers and PCB (process control block). States: new, ready, running, waiting (blocked), terminated.

### Threads and models
Threads in one process share code, data, heap and open files, but each has its own stack, registers and program counter. Thread creation and switching are cheaper than for processes. **User-level threads** are invisible to the kernel (one blocking call blocks all of them); **kernel-level threads** are scheduled by the kernel and can run on several CPUs.

### fork() counting
`fork()` creates a child copy and returns 0 to the child and the child's pid to the parent.

**Worked example.** `fork(); fork(); fork();` creates 2³ = 8 processes in total, so 7 new ones. A loop `for (i=0;i<n;i++) fork();` creates 2ⁿ processes. With `if (fork() == 0) {...}` only the child enters the block.

### IPC, context switch, zombie and orphan
- **IPC:** shared memory (fast, needs synchronisation), message passing, pipes, sockets.
- **Context switch:** save the state of the old process and load the new one. Pure overhead.
- **Zombie:** the child has finished but the parent has not yet called `wait()`. **Orphan:** the parent ended first; init adopts the child.

## CPU scheduling
### Metrics and algorithms
- **Turnaround time** = completion − arrival. **Waiting time** = turnaround − burst. **Response time** = first run − arrival.
- **FCFS:** simple; the convoy effect hurts short jobs.
- **SJF** (non-preemptive) and **SRTF** (preemptive) give the minimum average waiting time; they need burst times and can starve long jobs.
- **Round robin:** each process gets a time quantum q, then goes to the back of the queue. A large q behaves like FCFS; a very small q wastes time on context switches.
- **Priority:** starvation can be cured by **aging**.

### Gantt-chart procedure
1. List arrivals and bursts.
2. At each decision time, choose from the processes that have arrived.
3. Draw the chart; record each completion.
4. Compute turnaround and waiting times; average them.

**Worked example (SRTF).** P1 arrives at 0 with burst 8, P2 at 1 with burst 4, P3 at 2 with burst 2. At 1, P2 (4) preempts P1 (7 left). At 2, P3 (2) preempts P2 (3 left). Chart: P1 0–1, P2 1–2, P3 2–4, P2 4–7, P1 7–14. Completion: P3 4, P2 7, P1 14. Waiting: P1 = 14 − 0 − 8 = 6, P2 = 7 − 1 − 4 = 2, P3 = 4 − 2 − 2 = 0. Average = 8/3 ≈ 2.67.

### Round-robin and overhead
With q = 4 and a context-switch cost s, the CPU efficiency is q/(q + s). **Worked example.** q = 4 ms, s = 1 ms gives 80%.

## Concurrency and synchronization
### Race condition and the critical section
A **race condition** occurs when the result depends on the order in which processes access shared data. A solution to the critical-section problem needs **mutual exclusion**, **progress** and **bounded waiting**.

### Semaphores and classic problems
A **semaphore** is an integer with two atomic operations. **wait (P):** if S > 0 then S = S − 1, else block. **signal (V):** S = S + 1, waking a waiter if any. A **binary semaphore** (value 0 or 1) works as a lock; a **counting semaphore** counts resources.

- **Producer–consumer** (bounded buffer): `empty = N`, `full = 0`, `mutex = 1`. Producer: wait(empty), wait(mutex), add, signal(mutex), signal(full). Swapping the two waits in the producer can deadlock.
- **Readers–writers:** many readers or one writer.
- **Dining philosophers:** five philosophers, five forks. Everyone picking up the left fork first can deadlock.

### Counting outputs and initial values
**Worked example.** Two processes each run `x = x + 1` 1,000 times on a shared `x = 0` without locking. The final value can be anything from 2 to 2,000, because the load, add and store steps interleave.

**Initial values matter.** A semaphore initialised to 0 makes the first `wait` block until someone signals. Always check the initial values first.

### Software and hardware solutions
**Peterson's algorithm** (two processes) uses `flag[i]` and `turn` and achieves mutual exclusion, progress and bounded waiting with busy waiting. **Test-and-set** and **compare-and-swap** are atomic hardware instructions used to build locks. **Monitors** bundle data, procedures and condition variables with mutual exclusion built in.

## Deadlock
### Four necessary conditions
All four must hold: **mutual exclusion**, **hold and wait**, **no preemption**, **circular wait**. Breaking any one prevents deadlock. Ordering resources breaks circular wait.

### Resource-allocation graph and safe states
- In a resource graph with **single-instance** resources, a cycle means deadlock. With **multi-instance** resources a cycle is necessary but not sufficient.
- A state is **safe** if some order of completing processes lets all of them finish. An unsafe state is not necessarily deadlocked, but a deadlock can only arise from an unsafe state.

### Banker's algorithm
Keep Available, Max, Allocation and Need = Max − Allocation. To test safety: find a process whose Need ≤ Work (initially Available); pretend it finishes and release its Allocation (Work += Allocation); repeat. If all finish, the state is safe, and the order found is a safe sequence.

**Worked example.** Available (3), processes with (Alloc, Max) = P1 (2, 5), P2 (3, 6), P3 (1, 3) for one resource type. Needs: 3, 3, 2. Work 3 satisfies P3 (2): Work = 4. Then P1 (3): Work = 6. Then P2 (3): Work = 9. Safe sequence P3, P1, P2.

### Minimum resources to avoid deadlock
n processes each needing at most m units of one resource type: the system is deadlock-free if the total resources R satisfy **R ≥ n(m − 1) + 1**. Example: 4 processes each needing 3 resources need at least 4 × 2 + 1 = 9.

## Memory management and virtual memory
### Paging and page-table size
Logical address = page number + offset; physical address = frame number + offset. Page size = frame size, a power of 2.

- Offset bits = log₂(page size). Number of pages = logical address space / page size.
- **Page-table size** = number of entries × entry size.

**Worked example.** 32-bit virtual address, 4 KB pages, 4-byte entries: pages = 2²⁰ and the table is 4 MB. A **multi-level** page table keeps only the parts that are used. Choose the sizes so each level's table fits exactly in a page.

### TLB and effective access time
The **TLB** caches recent translations. EAT = h × (t_TLB + t_mem) + (1 − h) × (t_TLB + 2 × t_mem) for a single-level page table, where h is the hit ratio.

**Worked example.** TLB 10 ns, memory 100 ns, hit ratio 90%: 0.9 × 110 + 0.1 × 210 = 99 + 21 = 120 ns. With demand paging and a page-fault rate p: EAT = (1 − p) × memory time + p × fault time.

### Page replacement
Trace the reference string. **FIFO:** replace the oldest page. **LRU:** least recently used. **Optimal:** replace the page whose next use is farthest away (the lower bound). **Belady's anomaly:** with FIFO, more frames can cause more faults. Stack algorithms like LRU and optimal never show it.

**Worked example (FIFO, 3 frames).** Reference 1 2 3 4 1 2 5 1 2 3 4 5 gives 9 faults; with 4 frames it gives 10.

**Thrashing:** the system spends more time swapping than executing; it comes from too many processes for the memory.

### Contiguous allocation and segmentation
First-fit, best-fit and worst-fit place a process into a free hole. External fragmentation leaves small unusable holes (fix: compaction). Paging avoids external fragmentation but has **internal** fragmentation in the last page. **Segmentation** divides memory by logical units (code, stack, heap) with a base and limit for each.

## File systems and I/O
### File allocation and maximum file size
- **Contiguous:** fast access, external fragmentation. **Linked:** no external fragmentation, slow random access. **Indexed (inode):** direct, single-indirect, double-indirect pointers.
- **Maximum file size** with block size B and pointer size P: direct blocks + (B/P) + (B/P)² + (B/P)³.

**Worked example.** B = 1 KB, P = 4 B (256 pointers per block), 10 direct, one single, one double indirect: (10 + 256 + 65,536) KB = 65,802 KB.

### Directory structures
Single-level (all in one), two-level (one per user), tree, acyclic graph (links), general graph.

### Disk scheduling
Disk time = seek + rotational latency + transfer. Average rotational latency = half a rotation. Trace the head movement:
- **FCFS:** in request order. **SSTF:** nearest first (can starve). **SCAN (elevator):** sweep one way then reverse. **C-SCAN:** sweep one way, jump back. **LOOK / C-LOOK:** go only as far as the last request.

**Worked example.** Head at 53, requests 98, 183, 37, 122, 14, 124, 65, 67. FCFS total movement = 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = 640 cylinders. SSTF: 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183 = 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = 236.

**Buffering, caching and spooling** hide the speed difference between devices and CPU.

## System calls, processes and threads
### IPC
Shared memory: fast, no kernel call per access, but you need synchronisation. Message passing: the kernel copies data; simpler to reason about; slower. Pipes connect the output of one process to the input of another (unnamed pipes between related processes; named pipes (FIFOs) between unrelated ones). Sockets work across machines.

## CPU scheduling
### SJF
Shortest job first picks the process with the smallest next CPU burst. Non-preemptive SJF is optimal for average waiting time when all processes arrive together. Burst times must be predicted (exponential average: τₙ₊₁ = α·tₙ + (1 − α)·τₙ). Long jobs can starve.

## Concurrency and synchronization
### Initialisation matters
A semaphore initialised to 1 acts as a mutex. Initialised to 0, the first wait blocks until a signal. Initialised to N, it admits N processes. Wrong initial values cause deadlock (all wait) or lost mutual exclusion. When counting possible outputs of a semaphore program, first find which processes can run initially.

## Deadlock
### Detection and recovery
Detection algorithm: like the banker's safety test, but with current requests instead of maximum needs. Processes that cannot finish are deadlocked. Recovery: terminate processes (all, or one at a time with a cost rule) or preempt resources and roll back a process. Running detection every request is costly; it is usually done periodically.

## Memory management and virtual memory
### TLB
The TLB holds recent page-to-frame translations. A hit avoids the page-table memory access. TLB reach = entries × page size. On a context switch the TLB is flushed or tagged with address-space ids. EAT with a TLB hit ratio h: h(t_tlb + t_m) + (1 − h)(t_tlb + 2t_m) for a one-level table.

## CPU scheduling
### Real-time scheduling
Hard real-time tasks must meet deadlines; soft real-time tasks should. **Rate-monotonic** (static priority, shorter period gets higher priority) is schedulable if utilisation Σ Cᵢ/Tᵢ ≤ n(2^(1/n) − 1) (about 69% for large n). **Earliest deadline first** (dynamic priority) is schedulable if utilisation ≤ 1. Example: tasks (C, T) = (1, 4) and (2, 6): utilisation 0.25 + 0.333 = 0.583, fine for both.
