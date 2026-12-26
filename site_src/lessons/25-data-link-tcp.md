<!-- short: Data link and TCP -->
<!-- subject: Computer Networks -->
<!-- subjectslug: networks -->
<!-- weight: data link about 1.8 and TCP about 1.8 marks per paper, in 6 and 7 of 8 past papers -->
# Data link and TCP: windows, errors and congestion

**Why it matters:** data-link topics (error detection, MAC, Ethernet, sliding windows) appeared in 6 of the 8 papers and TCP in 7. The 2027 syllabus lists "error detection, Medium Access Control, Ethernet" and "TCP: flow control and congestion control". (UDP, framing and bridging were removed.)

## 1. Optional: Stop-and-Wait and sliding window (not named in the 2027 syllabus)
> **Scope note.** The 2027 syllabus names flow control only for **TCP**; Stop-and-Wait, Go-Back-N and Selective Repeat at the data-link layer are not named. The window arithmetic below is the same one TCP flow control uses, so learn it, but give TCP windows priority.

Let Tt be the time to transmit one frame and Tp the one-way propagation delay. Define a = Tp / Tt.
- **Stop-and-Wait utilisation** = Tt / (Tt + 2Tp) = 1 / (1 + 2a).
- A sender with window W frames has utilisation min(1, W / (1 + 2a)). To keep the link busy you need **W = 1 + 2a**.
- With k-bit sequence numbers: **Go-Back-N** window ≤ 2ᵏ − 1 (k = 3 gives **7**), **Selective Repeat** window ≤ 2ᵏ⁻¹ (k = 3 gives **4**).

**Example.** Frames of 1000 bits on a 1 Mbps link, Tp = 20 ms: Tt = 1 ms, a = 20. Stop-and-Wait utilisation 1/41 ≈ 2.44%. A window of 7 gives 7/41 ≈ 17.1%. A window of 41 gives 100%.

**Throughput of a window protocol** ≈ window size / RTT. A 64 KB window and RTT of 100 ms give 65536 × 8 / 0.1 ≈ **5.24 Mbps**.

## 2. Ethernet and CSMA/CD
To detect a collision the sender must still be transmitting when the signal of a collision returns, so the frame time must be at least the round-trip time: **minimum frame size = 2 · Tp · bandwidth**. For 10 Mbps and a 51.2 µs round trip: 10⁷ × 51.2 × 10⁻⁶ = 512 bits = **64 bytes**.

## 3. Error detection
- **Hamming distance** d between codewords: a code detects up to d − 1 bit errors and corrects up to ⌊(d − 1)/2⌋. For d = 5: detects **4**, corrects **2**.
- **CRC:** append r zeros (r = degree of the generator), divide by the generator using XOR (modulo-2) division, and the remainder is the CRC. **Example (computed):** data 1101011011, generator 10011 (x⁴ + x + 1): the remainder is 1110 = **14**. The receiver divides the received word (data + CRC) by the generator and expects remainder 0.
- A parity bit detects any odd number of bit errors; a checksum adds words and complements the sum.

## 4. TCP congestion control
- **Slow start:** cwnd starts at 1 MSS and **doubles every RTT** until it reaches ssthresh.
- **Congestion avoidance:** after ssthresh, cwnd grows by about 1 MSS per RTT.
- On a **timeout:** ssthresh = cwnd / 2 and cwnd restarts at 1 MSS. (After three duplicate ACKs, fast retransmit and fast recovery halve cwnd instead of restarting.)

**Example (computed).** ssthresh = 16 MSS, no loss: cwnd per RTT is 1, 2, 4, 8, 16, 17, 18, 19. If a timeout happens when cwnd is 18, then ssthresh becomes **9** and cwnd restarts: 1, 2, 4, 8, 9, 10, 11.

Flow control uses the receiver's advertised window; the sender's window is the minimum of cwnd and the advertised window.

## 5. Traps
- Forgetting the factor 2 on propagation delay (round trip).
- Giving the window in bytes when frames are asked, or the reverse.
- Mixing Go-Back-N and Selective Repeat window limits.
- Treating Mbps as 2²⁰: network rates use powers of 10, while file sizes in questions may use powers of 2.

## 6. Practice
1. Tt = 2 ms, Tp = 30 ms. What window keeps a Go-Back-N sender busy?
2. A 100 Mbps Ethernet with a round-trip time of 5.12 µs: what is the minimum frame size in bytes?
3. A TCP sender in slow start has cwnd = 8 MSS and ssthresh = 32 MSS. How large is cwnd after 2 more RTTs without loss?

<details markdown="1"><summary>Answers</summary>

1. a = 15, so W = 1 + 2·15 = **31** frames.
2. 10⁸ × 5.12 × 10⁻⁶ = 512 bits = **64 bytes**.
3. 8 → 16 → **32** MSS (it reaches ssthresh).
</details>
