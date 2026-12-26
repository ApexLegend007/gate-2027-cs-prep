<!-- short: Switching and delay -->
<!-- subject: Computer Networks -->
<!-- subjectslug: networks -->
<!-- weight: switching and performance metrics about 0.4 marks per paper, in 2 of 8 past papers -->
# Switching, delays and performance metrics

**Why it matters:** the 2027 syllabus now says "principles of layering; basics of switching (circuit, packet and virtual circuit) and performance metrics". These are short calculation questions: add up the delays on a path.

## 1. Three ways to switch
- **Circuit switching:** a path with reserved capacity is set up for the whole call (like a phone call). No queueing once set up, but capacity is wasted when the line is idle, and setup takes time.
- **Packet switching (datagram):** data is cut into packets, and each packet is routed on its own. No setup; links are shared, so packets may wait in queues.
- **Virtual circuit:** packet switching with a path chosen first. A setup phase fixes the route and gives a circuit number on each link; every packet then carries the number instead of the full destination, and routers keep state for each circuit.

## 2. The four delays at one hop
- **Transmission delay** = L / R (packet size ÷ link rate). 1000 bits at 1 Mbps: **1 ms**.
- **Propagation delay** = d / s (distance ÷ signal speed). 2000 km at 2 × 10⁸ m/s: **10 ms**.
- **Queueing delay:** waiting for earlier packets (depends on traffic).
- **Processing delay:** reading the header and choosing a port (usually tiny).

## 3. Store-and-forward
A router must receive a **whole** packet before it forwards it.
- One packet of L bits over k links of rate R takes **k × L/R**. L = 8000 bits, R = 1 Mbps, k = 3: 3 × 8 = **24 ms**.
- Split the message into N packets of 1000 bits. The links work in a pipeline, so the last packet arrives after **(N + k − 1) × (L/R)**: (8 + 3 − 1) × 1 ms = **10 ms**, much less than 24 ms.
- Add propagation: if each link also has 2 ms of propagation delay, the last bit arrives at 10 + 3 × 2 = **16 ms**. (For the single big packet it is 24 + 3 × 2 = 30 ms.) Both values were checked by simulating the packets.

## 4. Throughput and bandwidth–delay product
- The **throughput** of a path is limited by its slowest link (the bottleneck). Links of 2 Mbps, 500 kbps and 1 Mbps give 0.5 Mbps. A 4,000,000-byte file is 32,000,000 bits and takes 32,000,000 / 500,000 = **64 s**.
- The **bandwidth–delay product** is the number of bits "in flight" on the link: 10 Mbps × 40 ms = 400,000 bits = **50,000 bytes**. A sender must have at least that much outstanding to keep the link busy (this is why TCP windows matter).

## 5. Why packet switching supports more users
A 1 Mbps link and users who each send 100 kbps but are active only 10% of the time. Circuit switching reserves 100 kbps each, so it supports **10** users. Packet switching can admit 35 users, because the chance that more than 10 are active at once is only P(X > 10) with X ~ Binomial(35, 0.1) = **0.00042**. Packet switching wins on bursty traffic; circuit switching wins on steady traffic that needs guaranteed delay.

## 6. Common traps
- Multiplying packets × links instead of (N + k − 1) for the pipelined case.
- Mixing KB and kbit: 1 byte = 8 bits.
- Using round-trip delay where the question gives one-way delay.
- Forgetting that propagation delay does not depend on packet size.

## 7. Practice
1. A 12,000-bit packet crosses 4 store-and-forward links of 2 Mbps each. Ignoring propagation, how long does it take?
2. The same 12,000 bits are sent as 12 packets of 1,000 bits over the same 4 links. How long now?
3. A link is 100 Mbps with 25 ms round-trip time. What is the bandwidth–delay product in bytes?

<details markdown="1"><summary>Answers</summary>

1. 4 × 12,000 / 2,000,000 = 4 × 6 ms = **24 ms**.
2. Packet time = 1,000 / 2,000,000 = 0.5 ms. (12 + 4 − 1) × 0.5 = **7.5 ms**.
3. 100 × 10⁶ × 0.025 = 2,500,000 bits = **312,500 bytes**.
</details>
