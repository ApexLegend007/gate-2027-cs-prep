<!-- subject: Computer Organization -->
<!-- weight: about 4 marks per paper, appeared in 7 of 8 past papers -->
# Lesson 3: Cache memory — address split, mapping and AMAT

**Why it matters:** cache questions were the biggest part of Computer Organization in the 2022–2026 papers. The 2027 syllabus now names "cache memory mapping" and memory performance explicitly.

## 1. The idea
The cache keeps copies of recently used **blocks** of main memory. An address is cut into three fields:

`| tag | index | offset |`

- **Offset** picks the byte inside a block: log2(block size) bits.
- **Index** picks the cache line (or set): log2(number of lines or sets) bits.
- **Tag** is everything else, stored with the line to check it is the right block.

## 2. Mapping types
- **Direct mapped:** each block can go in exactly one line (index = block number mod lines).
- **k-way set associative:** the index picks a *set*; the block can go in any of the k lines of that set. Sets = lines / k.
- **Fully associative:** no index. Tag = address bits − offset.

## 3. Worked example A (direct mapped)
32-bit address, 16 KB cache, 64-byte blocks.
- Offset: log2(64) = 6 bits.
- Lines: 16384 / 64 = 256, so index = 8 bits.
- Tag: 32 − 8 − 6 = **18 bits**.

## 4. Worked example B (set associative)
32-bit address, 32 KB cache, 64-byte blocks, 4-way.
- Lines = 512, sets = 512 / 4 = 128, index = 7, offset = 6, tag = 32 − 13 = **19 bits**.

## 5. Average memory access time (AMAT)
AMAT = hit time + miss rate × miss penalty.
- Hit 1 ns, miss rate 5%, penalty 100 ns: 1 + 0.05 × 100 = **6 ns**.
- Two levels: AMAT = H1 + m1 × (H2 + m2 × P_mem), where m2 is the *local* miss rate of L2. With H1 = 1, m1 = 0.1, H2 = 10, m2 = 0.2, memory 100: 1 + 0.1 × (10 + 0.2 × 100) = **4 ns**.

## 6. Traps
- KB vs bytes, and word-addressable vs byte-addressable memory (this changes the offset bits).
- Local vs global miss rate in two-level caches.
- Counting the valid bit (and dirty bit for write-back) when asked for total tag-store size.
- Using the wrong number of lines when the cache is set associative (index uses *sets*).

## 7. Practice
1. 40-bit address, 64 KB cache, 128-byte blocks, 8-way: give offset, index and tag bits.
2. A direct-mapped cache has 8 lines. Block accesses: 0, 8, 0, 16, 8. How many hits?
3. A fully associative cache with 4 lines and LRU sees block accesses 1, 2, 3, 4, 1, 5, 2. How many hits?

<details><summary>Answers</summary>

1. Lines = 65536 / 128 = 512; sets = 512 / 8 = 64. Offset **7**, index **6**, tag 40 − 13 = **27**.
2. Blocks 0, 8 and 16 all map to line 0 (block mod 8 = 0), so each access evicts the previous one: **0 hits**.
3. 1, 2, 3, 4 miss. 1 hits. 5 misses and evicts the least recently used block, which is 2. Then 2 misses. **1 hit**.
</details>

Next: do the cache questions in the 2024–2026 papers, then continue with pipelining.
