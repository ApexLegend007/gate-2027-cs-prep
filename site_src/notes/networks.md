# Notes: Computer Networks

The 2027 syllabus lists: concepts of layering (OSI and TCP/IP stacks were removed, only the idea of layering remains); LAN technologies (Ethernet); flow and error control techniques, switching; IPv4/IPv6, routers and routing algorithms (distance vector, link state); TCP, congestion control; application layer protocols (DNS, HTTP, etc.). UDP, ARP, DHCP, ICMP, SMTP and FTP are **not** listed and the notes leave them out.

## Layering, switching and performance metrics
{{stat CN|Layering/switching/metrics}}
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
- **Ethernet:** frames carry source and destination MAC addresses (48 bits); a hub repeats bits to all ports, a **switch** learns which MAC address is on which port and forwards frames only there.
- **CSMA/CD** (classic Ethernet): listen before sending, detect collisions, back off for a random time. The minimum frame size must be at least 2 × propagation delay × bandwidth so a collision is detected before sending ends.
### Advancing
- **Minimum frame size:** L ≥ 2 · (distance/speed) · bandwidth; doubling the bandwidth doubles the minimum size for the same distance.
- **Binary exponential backoff:** after the k-th collision pick a slot at random from 0 to 2ᵏ − 1.
- **Switch learning and flooding:** an unknown destination is flooded to all ports except the incoming one; learning is from source addresses.
- **Collision and broadcast domains:** each switch port is its own collision domain; a router (or a VLAN) separates broadcast domains.

## Flow and error control
{{stat CN|Data link (errors, MAC, Ethernet)}} {{lesson data-link-tcp}}
### Foundation
- **Error detection:** parity, checksum, **CRC** (divide the message with n appended zeros by the generator polynomial; the remainder is the check value). **Hamming distance** d detects d − 1 errors and corrects ⌊(d − 1)/2⌋.
- **Flow control:** stop-and-wait, go-back-N and selective repeat. Utilisation = transmission time of a window / (transmission time + 2 × propagation delay).
### Advancing
- **Window size limits:** sequence-number space of n bits allows a go-back-N window of 2ⁿ − 1 and a selective-repeat window of 2ⁿ⁻¹.
- **Efficiency of sliding window:** efficiency = min(1, N · L/B / (L/B + 2 · tprop)); the best window is the bandwidth–delay product plus one.
- **CRC checks:** compute the remainder by modulo-2 long division; a burst error shorter than the generator's degree is always detected.
- **Hamming codes:** with r check bits, 2ʳ ≥ m + r + 1 for m data bits.
- *Scope note:* the 2027 syllabus names flow and error control as a topic heading in the older text; treat these items as lower priority than TCP, IP and routing.

## IP addressing and forwarding
{{stat CN|IP (fragmentation, CIDR, NAT)}} {{lesson ipv4-cidr}}
### Foundation
- **IPv4:** 32-bit addresses; classes A, B, C by the first bits (old); **CIDR** a.b.c.d/n with n network bits; subnet mask; the network address (host bits 0) and broadcast address (host bits 1); a /n network has 2^(32−n) − 2 usable hosts.
- **Forwarding:** a router matches the destination against the routing table and uses the **longest prefix match**; a default route catches the rest.
- **IPv4 header:** total length, identification, flags, fragment offset (in units of 8 bytes), TTL, protocol, header checksum; **fragmentation** splits a datagram to fit the link MTU.
- **IPv6:** 128-bit addresses, a fixed 40-byte header, no router fragmentation, no header checksum.
### Advancing
- **Subnetting arithmetic:** given a block and the number of hosts needed per subnet, allocate the largest subnets first; check that the blocks are aligned and do not overlap.
- **Route aggregation:** combine contiguous blocks into one shorter prefix if they are aligned.
- **Fragmentation:** each fragment's data (except the last) is a multiple of 8 bytes; the header (20 bytes) is repeated; the offset field counts 8-byte units; count fragments = ⌈data / (MTU − 20)⌉ using the largest multiple of 8.
- **Network address translation (NAT):** a private network shares one public address by rewriting ports.
- **IPv6 vs IPv4 differences** and tunnelling are asked occasionally.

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
**Layering, Ethernet and error control**
1. A 10 Mbps Ethernet has one-way propagation delay 25.6 µs. What is the minimum frame size in bytes for collision detection?
2. Data 1101 with generator 1011 (x³ + x + 1): what is the CRC remainder?
3. How many check bits are needed to protect 4 data bits with a single-error-correcting Hamming code?
4. With 3-bit sequence numbers, what is the largest window for go-back-N and for selective repeat?
5. Stop-and-wait: 1000-bit frames, 1 Mbps, one-way propagation 4 ms. What is the utilisation?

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
3. 2ʳ ≥ 4 + r + 1 gives r = **3**.
4. Go-back-N **7**, selective repeat **4**.
5. Transmission 1 ms; U = 1/(1 + 2 × 4) = **1/9 ≈ 11.1%**.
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
