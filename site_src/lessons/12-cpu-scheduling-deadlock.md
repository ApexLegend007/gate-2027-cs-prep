<!-- short: Scheduling and deadlock -->
<!-- subject: Operating System -->
<!-- subjectslug: os -->
<!-- weight: CPU and I/O scheduling about 1.9, synchronization 1.1, deadlock 0.6 marks per paper -->
# CPU scheduling, disk scheduling, synchronization and deadlock

**Why it matters:** CPU and I/O scheduling appeared in 7 of the 8 papers (2022–2026); synchronization in 5 and deadlock in 3. Operating System was the subject with the largest share of marks from numerical and multiple-select questions.

## 1. CPU scheduling numbers
For each process: **turnaround time** = completion − arrival, **waiting time** = turnaround − burst, **response time** = first run − arrival.

**Example.** Processes (arrival, burst): P1 (0, 8), P2 (1, 4), P3 (2, 9), P4 (3, 5). Average waiting time (computed):
- **FCFS:** P1 0–8, P2 8–12, P3 12–21, P4 21–26. Waits 0, 7, 10, 18, average **8.75**.
- **SJF (non-preemptive):** P1 0–8, then P2, then P4, then P3. Waits 0, 7, 15 (P3), 9 (P4), average **7.75**.
- **SRTF (preemptive SJF):** P1 0–1, P2 1–5, P4 5–10, P1 10–17, P3 17–26. Waits P1 9, P2 0, P3 15, P4 2, average **6.5**.
- **Round robin, quantum 3:** average **13.5** (waits 15, 11, 15, 13). Convention used: a process arriving exactly when a quantum ends is queued before the pre-empted process.

SRTF gives the smallest average waiting time but can starve long jobs; **aging** fixes starvation. FCFS suffers the **convoy effect**.

## 2. Disk scheduling
Head at cylinder 53, requests 98, 183, 37, 122, 14, 124, 65, 67 (cylinders 0 to 199). Total head movement (computed):
- **FCFS:** 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = **640**.
- **SSTF** (nearest first: 65, 67, 37, 14, 98, 122, 124, 183): **236**.
- **SCAN** moving towards 0 first, then up: 53 down to 0, then up to 183 = 53 + 183 = **236**.

## 3. Synchronization
A correct critical-section solution needs **mutual exclusion, progress and bounded waiting**.
- A binary semaphore initialised to 1 gives mutual exclusion. A counting semaphore initialised to k lets k processes in.
- **Producer–consumer** with a buffer of N slots uses `empty = N`, `full = 0` and `mutex = 1`. The producer does `wait(empty); wait(mutex); insert; signal(mutex); signal(full)`. Swapping the two `wait` calls can deadlock.

## 4. Deadlock
Four conditions must hold together: mutual exclusion, hold and wait, no preemption, circular wait. Break one to prevent deadlock.

**Banker's algorithm example (computed).** 5 processes, 3 resource types, Available = (3, 3, 2). Need matrix (Max − Allocation): P0 (7,4,3), P1 (1,2,2), P2 (6,0,0), P3 (0,1,1), P4 (4,3,1). A safe sequence is **P1, P3, P4, P0, P2**. If P1 then requests (1, 0, 2), granting it still leaves a safe sequence, so the request can be granted.

**Minimum resources to avoid deadlock:** n processes each needing at most m instances of one resource type cannot deadlock if there are at least n(m − 1) + 1 instances. For 4 processes with m = 3 that is 4·2 + 1 = **9**.

## 5. Traps
- Using completion time instead of waiting time (subtract arrival and burst).
- Ignoring arrival times when a process arrives while another is running.
- Forgetting that in SCAN the head first goes to the **end** of the disk (some questions say "LOOK", which turns around at the last request).
- Calling an unsafe state "deadlocked": unsafe only means deadlock is possible.

## 6. Practice
1. Three processes arrive at time 0 with bursts 6, 8 and 3. What is the average waiting time under FCFS (order P1, P2, P3)?
2. Using the same bursts, what is it under SJF?
3. How many instances of a resource guarantee no deadlock for 5 processes that each need at most 2?

<details markdown="1"><summary>Answers</summary>

1. Waits 0, 6, 14: average 20/3 = **6.67**.
2. Order 3, 6, 8: waits 0, 3, 9: average 12/3 = **4**.
3. n(m − 1) + 1 = 5·1 + 1 = **6**.
</details>
