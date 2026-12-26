# Notes: Computer Networks

The official 2027 syllabus lists: principles of layering; basics of switching (circuit, packet and virtual circuit) and performance metrics; data link layer: error detection, medium access control, Ethernet; distance vector and link state routing; IPv4 (fragmentation, CIDR notation, network address translation); TCP (flow control and congestion control, socket API); DNS and HTTP. The OSI and TCP/IP stacks, framing, Ethernet bridging, flooding, ARP, DHCP, ICMP, UDP, SMTP, FTP and email were **removed in 2027**, and data-link flow control (stop-and-wait, sliding window) and IPv6 are not named, so these notes leave all of them out.

## Layering, switching and performance metrics
{{stat CN|Layering/switching/metrics}} {{lesson switching-delay}}
### Foundation
- **Layering:** each layer provides a service to the one above and uses the one below; a header is added to each layer's data on the way down (encapsulation). The 2027 syllabus asks only for the principles, not the OSI or TCP/IP layer lists.
- **Switching:** **circuit switching** reserves a path for the whole call (no queueing, wasted capacity when idle); **packet switching** sends independent packets that share links (efficient, with queueing delay).
- **Delay:** total delay of a packet on a link = transmission time (L/R) + propagation time (d/s) + queueing + processing. For a message of L bits over k links of rate R, store-and-forward packet delivery takes k·L/R (ignoring propagation).
- **Bandwidth–delay product** = bandwidth × round-trip (or one-way) delay: the number of bits in flight on the link.
### Advancing
- **Splitting into packets pipelines the transfer:** a message of N packets over k store-and-forward links takes (N + k − 1)·(L_packet/R) in total, much less than sending it whole.
- **Packet vs circuit switching, quantitatively:** with n users each active a fraction p of the time, packet switching supports more users on the same link because the chance that many are active at once is small.
- **Throughput** of a path is the slowest link's rate; utilisation = useful transmission time divided by total time.
- **Units:** 1 Mbps = 10⁶ bits/s; 1 KB = 1024 or 1000 bytes depending on the question (read the convention).

## LAN technologies and Ethernet
{{stat CN|Data link (errors, MAC, Ethernet)}} {{lesson data-link-tcp}}
### Foundation
- **Ethernet:** frames carry source and destination MAC addresses (48 bits). A frame is sent only after the station has listened to the shared medium.
- **CSMA/CD** (classic Ethernet): listen before sending, detect collisions, back off for a random time. The minimum frame size must be at least 2 × propagation delay × bandwidth so a collision is detected before sending ends.
### Advancing
- **Minimum frame size:** L ≥ 2 · (distance/speed) · bandwidth; doubling the bandwidth doubles the minimum size for the same distance.
- **Binary exponential backoff:** after the k-th collision pick a slot at random from 0 to 2ᵏ − 1.
- **Collision domain:** the set of stations whose transmissions can collide; CSMA/CD exists to share one such domain fairly.
- **Ethernet limits:** because the minimum frame size is tied to the cable length and bandwidth, faster Ethernet needs shorter cables or bigger minimum frames.

## Error detection
{{stat CN|Data link (errors, MAC, Ethernet)}} {{lesson data-link-tcp}}
### Foundation
- **Why detect errors:** noise can flip bits, so the receiver needs a way to notice damaged frames.
- **Parity:** one extra bit makes the number of 1s even (or odd). It detects any odd number of bit errors but misses an even number.
- **Checksum:** add up the data in fixed-size words (one's-complement addition for the Internet checksum), send the sum, and the receiver repeats the addition.
- **CRC:** append (generator length − 1) zeros to the data, divide by the generator using XOR (modulo-2) division, and send the remainder with the data. The receiver divides the whole frame; a zero remainder means no error was found.
- **Hamming distance:** the number of bit positions in which two codewords differ. If the smallest distance between any two codewords is d, the code detects up to d − 1 bit errors.
### Advancing
- **CRC strength:** a generator of degree r detects every burst error of length at most r and any odd number of errors if the generator has x + 1 as a factor.
- **Compute a CRC by hand:** line up the generator under the leading 1, XOR, drop to the next 1, and repeat; do not borrow and do not subtract.
- **Parity limits:** two flipped bits cancel out, so simple parity is weak against burst errors.
- **Error detection vs correction:** this syllabus names error *detection*; correcting codes (such as Hamming codes) are not named.

## IP addressing and forwarding
{{stat CN|IP (fragmentation, CIDR, NAT)}} {{lesson ipv4-cidr}}
### Foundation
- **IPv4:** 32-bit addresses; classes A, B, C by the first bits (old); **CIDR** a.b.c.d/n with n network bits; subnet mask; the network address (host bits 0) and broadcast address (host bits 1); a /n network has 2^(32−n) − 2 usable hosts.
- **Forwarding:** a router matches the destination against the routing table and uses the **longest prefix match**; a default route catches the rest.
- **IPv4 header:** total length, identification, flags, fragment offset (in units of 8 bytes), TTL, protocol, header checksum; **fragmentation** splits a datagram to fit the link MTU.
### Advancing
- **Subnetting arithmetic:** given a block and the number of hosts needed per subnet, allocate the largest subnets first; check that the blocks are aligned and do not overlap.
- **Route aggregation:** combine contiguous blocks into one shorter prefix if they are aligned.
- **Fragmentation:** each fragment's data (except the last) is a multiple of 8 bytes; the header (20 bytes) is repeated; the offset field counts 8-byte units; count fragments = ⌈data / (MTU − 20)⌉ using the largest multiple of 8.
- **Network address translation (NAT):** a private network shares one public address by rewriting ports.
- **Private addresses:** 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16 are not routed on the public Internet, which is why NAT is needed.

## Routing
{{stat CN|Routing (DV/LS)}} {{lesson routing-dns-http}}
### Foundation
- **Distance vector (Bellman–Ford):** each router shares its table with neighbours; update with min(cost to neighbour + neighbour's distance). RIP is a distance-vector protocol.
- **Link state (Dijkstra):** each router floods its own link costs so all hold the full map, then runs Dijkstra. OSPF is a link-state protocol.
### Advancing
- **Count to infinity,** split horizon and poisoned reverse for distance-vector routing.
- **Updating tables after a link-cost change** step by step: apply the exchange rule in rounds.
- **Comparing:** link state converges faster and uses more memory; distance vector is simpler.
- **Hierarchical routing:** autonomous systems use an interior protocol inside (RIP, OSPF) and BGP between them (path vector).

## Transport layer: TCP
{{stat CN|Transport (TCP flow/congestion, sockets)}} {{lesson data-link-tcp}}
### Foundation
- **TCP:** reliable, connection-oriented byte stream. Three-way handshake (SYN, SYN+ACK, ACK) opens a connection; FIN or RST closes it.
- **Sequence and acknowledgement numbers** count bytes; the ACK number is the next byte expected (cumulative).
- **Flow control:** the receiver advertises a window (rwnd); the sender never has more than min(cwnd, rwnd) bytes in flight.
- **Congestion control:** slow start (cwnd doubles per round trip up to ssthresh), then congestion avoidance (+1 MSS per round trip); on a timeout ssthresh = cwnd/2 and cwnd = 1 MSS; on three duplicate ACKs (fast retransmit and recovery) cwnd is halved.
### Advancing
- **Throughput limits:** throughput ≤ window/RTT; to fill a link, the window must be at least bandwidth × RTT.
- **Timeout estimation:** the retransmission timeout follows the smoothed RTT and its variance.
- **Tracing cwnd over time:** write the cwnd at the end of each round trip and apply slow start, avoidance, loss events; check whether the threshold is rounded.
- **Sequence-number wrap-around:** the sequence-number space must be larger than the number of bytes sent in the maximum segment lifetime.
- **TCP header fields:** the data offset (header length in 4-byte units), flags, window, checksum; the maximum segment size is limited by the MTU.
- **Connection teardown** takes up to four segments; TIME_WAIT holds the connection for 2 × MSL.

## Application layer: DNS and HTTP
{{stat CN|Application (DNS, HTTP)}} {{lesson routing-dns-http}}
### Foundation
- **DNS** resolves names to addresses through a hierarchy: root, top-level domain and authoritative servers; resolvers cache answers.
- **HTTP:** request–response over TCP; GET and POST; stateless (cookies add state). HTTP/1.1 uses persistent connections by default.
### Advancing
- **Page-load time arithmetic:** non-persistent connections cost 2 round trips per object; persistent without pipelining 1 + objects; persistent with pipelining about 3 round trips for a base page plus all its objects.
- **DNS resolution time:** add the round trips to each server asked; caching skips levels; iterative vs recursive queries differ in who does the work.
- **Caching and proxies:** a conditional GET returns a short "not modified" reply when the cached copy is still current.

## Practice questions with answers
**Layering, Ethernet and error detection**
1. A 10 Mbps Ethernet has one-way propagation delay 25.6 µs. What is the minimum frame size in bytes for collision detection?
2. Data 1101 with generator 1011 (x³ + x + 1): what is the CRC remainder?
3. A code has the codewords 0000, 0111 and 1011. How many bit errors is it guaranteed to detect?
4. A TCP sender uses a constant window of 32 KB (1 KB = 1024 bytes) and the round-trip time is 40 ms. What is the maximum throughput in Mbps (ignore the link rate)?
5. A CSMA/CD Ethernet runs at 100 Mbps over a 1 km segment, with signals at 2×10⁸ m/s. What is the minimum frame size in bytes?

**IP**
6. How many usable hosts are in a /26 network?
7. For 192.168.10.77/26, give the network and broadcast addresses.
8. A 4000-byte IP datagram (20-byte header) crosses a link with MTU 1500. How many fragments, and what are their offset values?
9. Longest-prefix match with 10.0.0.0/8 → A, 10.1.0.0/16 → B, 10.1.2.0/24 → C. Where do 10.1.2.9, 10.1.9.9 and 10.2.0.1 go?

**Routing, TCP, application layer**
10. Which of RIP and OSPF is distance-vector, and which is link-state?
11. TCP slow start begins at 1 MSS with ssthresh 16. At the start of the 6th round, what is cwnd? What happens after a timeout at cwnd = 24?
12. TCP window 64 KB and RTT 100 ms: the maximum throughput?
13. A TCP segment has sequence number 1000 and 500 bytes of data. What acknowledgement number does the receiver send?
14. A web page has 1 base file and 4 embedded objects. With non-persistent HTTP, one connection at a time, how many round-trip times (ignoring transmission)?
15. An 8000-bit packet crosses 3 store-and-forward links of 1 Mbps each (ignore propagation). How long does it take?
16. A message is sent as 4 packets of 1000 bits over 2 store-and-forward links of 1 Mbps. What is the total time (ignore propagation)?

<details markdown="1"><summary>Answers</summary>

1. 2 × 25.6 µs × 10 Mbps = 512 bits = **64 bytes**.
2. 1101000 divided by 1011 leaves remainder **001**.
3. Distances: 0000–0111 is 3, 0000–1011 is 3, 0111–1011 is 2. The minimum is 2, so it detects up to 2 − 1 = **1** bit error.
4. One window per round trip: 32 × 1024 × 8 bits / 0.04 s = 6,553,600 bits/s = **6.55 Mbps**.
5. Round trip = 2 × 1000 / (2×10⁸) = 10 µs; 10 µs × 100 Mbps = 1000 bits = **125 bytes**.
6. 2⁶ − 2 = **62**.
7. 77 lies in the block 64–127: network **192.168.10.64**, broadcast **192.168.10.127**.
8. Data 3980 bytes; fragments carry 1480, 1480 and 1020 bytes: **3** fragments with offsets **0, 185, 370**.
9. 10.1.2.9 → **C**, 10.1.9.9 → **B**, 10.2.0.1 → **A**.
10. RIP is **distance-vector**; OSPF is **link-state**.
11. Rounds start at 1, 2, 4, 8, 16, then 17: cwnd = **17** at the start of the 6th round. After a timeout at 24, ssthresh = **12** and cwnd = **1** MSS.
12. 64 KB / 0.1 s = 655,360 B/s ≈ **5.24 Mbps**.
13. **1500**.
14. 5 objects × 2 RTT = **10** RTT.
15. 3 × 8000/10⁶ = **24 ms**.
16. (N + k − 1) × 1 ms = (4 + 2 − 1) = **5 ms**.
</details>
