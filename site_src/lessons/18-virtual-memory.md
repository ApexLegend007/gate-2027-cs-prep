<!-- short: Virtual memory -->
<!-- subject: Operating System -->
<!-- subjectslug: os -->
<!-- weight: about 2.2 marks per paper, in 7 of 8 past papers -->
# Virtual memory and page replacement

**Why it matters:** memory management and virtual memory appeared in 7 of 8 papers (2022–2026); the syllabus lists memory management and virtual memory.

## 1. Addresses and pages
A virtual address splits into **page number | offset**. The offset has log₂(page size) bits, and the rest is the page number. The page table maps page number → frame number.

**Example.** 32-bit virtual address, 4 KB pages: offset 12 bits, page number 20 bits, so 2²⁰ entries. With 4-byte entries the page table is 2²⁰ × 4 B = **4 MB** per process (single level).

**Two-level paging.** Split the 20 page-number bits as 10 + 10. Each second-level table has 2¹⁰ entries × 4 B = 4 KB, exactly one page.

## 2. Effective access time with a TLB
The TLB caches recent translations. With TLB lookup 10 ns, memory access 100 ns, hit ratio 90% and a single-level page table:
- Hit: 10 + 100 = 110 ns.
- Miss: 10 + 100 (page-table access) + 100 = 210 ns.
- EAT = 0.9 × 110 + 0.1 × 210 = **120 ns**. (Verified.)
Always follow the timing assumptions the question gives; some overlap the TLB lookup with the memory access.

## 3. Page replacement
Reference string 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1 with 3 frames:
- FIFO: **15** faults. LRU: **12** faults. Optimal: **9** faults. (Checked by script.)

**Belady's anomaly (FIFO only).** For 1,2,3,4,1,2,5,1,2,3,4,5, FIFO gives 9 faults with 3 frames but **10 faults with 4 frames**. LRU and OPT never show this anomaly.

How to trace by hand: draw the frames after each reference, mark faults, and for LRU keep the order of last use.

## 4. Other ideas to know
- **Demand paging:** pages are loaded only when referenced; a page fault triggers a disk read.
- **Thrashing:** too many processes → constant faulting.
- **Fragmentation:** paging has internal fragmentation (last page partly empty); contiguous allocation suffers external fragmentation.

## 5. Traps
- Counting initial loads as non-faults: with empty frames, the first references are faults.
- Using the wrong offset size (page size, not frame count).
- For LRU, forgetting that a **hit** also updates recency.

## 6. Practice
1. Reference string 1,2,3,2,4,1,5,2 with 3 frames: faults under FIFO, LRU, OPT?
2. 32-bit addresses, 8 KB pages: offset bits and number of page-table entries?

<details markdown="1"><summary>Answers</summary>

1. FIFO **7**, LRU **7**, OPT **5** (script).
2. Offset 13 bits; page number 19 bits → **2¹⁹ = 524,288** entries.
</details>
