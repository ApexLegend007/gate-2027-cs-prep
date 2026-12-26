## Layering, switching and performance metrics
### Layering and switching
**Layering** splits a network into layers, each using the service below and offering a service above. Each layer adds its own header to the data it carries (encapsulation). Layering hides detail and lets one layer change without disturbing the others.

- **Circuit switching:** a path is reserved for the whole call. No queueing once set up, but capacity is idle when the user is silent, and set-up takes time.
- **Packet switching:** data is split into packets that share links. Better use of capacity, but queueing delay and possible loss.
- **Virtual circuit:** packets of a flow follow one pre-set path, identified by a circuit number at each switch.

### Delay and the bandwidth–delay product
Total delay on one link = **transmission** (L/R) + **propagation** (d/s) + **queueing** + **processing**.

- **Transmission delay** = packet length in bits / link rate in bits per second. Example: 1,500 bytes at 10 Mbps = 12,000 / 10⁷ = 1.2 ms.
- **Propagation delay** = distance / signal speed (about 2 × 10⁸ m/s in cable). 2,000 km takes 10 ms.
- **Bandwidth–delay product** = rate × round-trip (or one-way) delay = the number of bits "in flight" on the link.
- **Store and forward:** a packet of L bits over k links of rate R takes k × L/R (ignoring propagation).
- **Splitting a message into N packets** pipelines the transfer: total time = (k + N − 1) × (L/N)/R instead of k × L/R.

**Worked example.** 1 MB over 3 links of 8 Mbps, one packet: 3 × 8,000,000 / 8,000,000 = 3 s. In 1,000 packets of 1,000 bytes each: each packet takes 1 ms per link; total (3 + 999) × 1 ms = 1.002 s.

### Throughput and units
End-to-end throughput is limited by the slowest link (the bottleneck). Watch units: 1 KB = 8,000 bits (or 8,192 in binary conventions; follow the question), 1 Mbps = 10⁶ bits/s, capital B is bytes and small b is bits.

## LAN technologies and Ethernet
### Medium access and CSMA/CD
Many stations share one medium. **CSMA/CD** (classic Ethernet): listen first (carrier sense); send if idle; if a collision is detected while sending, stop, send a jam signal, and retry after a random backoff.

### Minimum frame size and the collision window
A sender must still be transmitting when the collision signal returns, so transmission time ≥ 2 × propagation delay: **L/R ≥ 2d/v**, hence **minimum frame size L ≥ 2 · R · d / v**.

**Worked example.** 10 Mbps, one-way propagation 25.6 µs: minimum L = 2 × 25.6 µs × 10 Mbps = 512 bits = 64 bytes. This is why Ethernet's minimum frame is 64 bytes.

If the link rate doubles, the minimum frame size doubles (or the maximum cable length halves).

### Binary exponential backoff
After the i-th collision, a station picks a number K uniformly from {0, 1, …, 2^i − 1} (capped at i = 10) and waits K slot times. After 16 attempts it gives up.

**Worked example.** After the 3rd collision, K is one of 0 to 7: the expected wait is 3.5 slot times. The probability two stations that both collided for the first time choose the same K = 1/2.

### Collision domain
Stations that can collide with each other. A hub extends one collision domain; a switch gives each port its own.

## Error detection
### Parity and checksum
- **Single parity bit:** detects any odd number of bit errors, misses even numbers. Two-dimensional parity corrects a single-bit error.
- **Internet checksum:** add 16-bit words with end-around carry, take the one's complement. The receiver adds everything including the checksum; the result should be all ones.

### CRC
Pick a generator polynomial G of degree r (r + 1 bits). To compute the CRC for a message M: append r zeros, divide by G using XOR (no borrow), and the remainder is the r-bit CRC. The sender transmits M followed by the remainder. The receiver divides the whole frame by G; a zero remainder means no detected error.

**Worked example.** M = 1101011011, G = 10011 (r = 4). Append four zeros: 11010110110000. Divide by 10011 with XOR. The remainder is 1110, so the transmitted frame is 11010110111110.

**What CRC detects:** all single-bit errors if G has more than one term; all burst errors of length ≤ r; all odd numbers of errors if G has the factor (x + 1).

### Hamming distance
The Hamming distance between two codewords is the number of positions that differ. A code with minimum distance d **detects** up to d − 1 bit errors and **corrects** up to ⌊(d − 1)/2⌋.

## IP addressing and forwarding
### IPv4 and CIDR
An IPv4 address has 32 bits. **CIDR** writes a network as address/prefix-length, for example 192.168.10.0/26: the first 26 bits are the network and the last 6 bits are for hosts.

- Hosts per subnet = 2^(host bits) − 2 (minus the network and broadcast addresses).
- 192.168.10.0/26: 62 usable hosts, block size 64, so the subnets are .0, .64, .128, .192.
- **Subnet mask** for /26 = 255.255.255.192.
- **Network address** = IP AND mask. **Broadcast** = network with all host bits set to 1.

**Worked example.** 200.1.2.130/25: the mask is 255.255.255.128; 130 AND 128 = 128, so the network is 200.1.2.128, the broadcast is 200.1.2.255, and the usable range is .129 to .254.

### Forwarding and route aggregation
A router matches the destination against its table and uses the **longest prefix match**. **Aggregation** combines contiguous blocks: 10.0.0.0/24 and 10.0.1.0/24 merge into 10.0.0.0/23.

### Fragmentation
A link with MTU smaller than the packet forces fragmentation. Each fragment carries a copy of the header (20 bytes minimum) plus a data part; the **offset** field is in units of 8 bytes. Every fragment except the last carries a multiple of 8 bytes of data and the More Fragments flag set.

**Worked example.** A 4,000-byte datagram (20-byte header + 3,980 data) crossing an MTU of 1,500: maximum data per fragment = 1,480 (divisible by 8). Fragments: 1,480 (offset 0), 1,480 (offset 185), 1,020 (offset 370, last).

### NAT
Network address translation lets many private hosts share one public address by rewriting the source address and port and keeping a table of translations. Private ranges: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.

## Routing
### Distance vector
Each router keeps a table of the best known cost to every destination and periodically sends it to neighbours. On receiving a neighbour's vector, update by **Bellman–Ford**: D(x, y) = min over neighbours v of [c(x, v) + D(v, y)].

- Simple, low computation, but converges slowly and suffers **count to infinity**. Fixes: split horizon, poison reverse, a small maximum metric (RIP uses 16 as infinity).
- Updating after a link cost change: good news travels fast, bad news slowly.

### Link state
Each router sends its link costs to **all** routers (so everyone has the full map), then runs **Dijkstra** locally. Converges quickly, uses more memory and message traffic. OSPF is the standard example.

### Comparing, and hierarchy
| | Distance vector | Link state |
|---|---|---|
| Knowledge | neighbours' vectors | whole topology |
| Algorithm | Bellman–Ford | Dijkstra |
| Messages | to neighbours | to all routers |
| Problem | count to infinity | memory and message traffic |

Hierarchical routing splits the network into regions so tables stay small.

## Transport layer: TCP
### Connection, sequence and acknowledgement numbers
TCP is reliable, connection-oriented and byte-stream based. A connection starts with a **three-way handshake** (SYN, SYN-ACK, ACK) and ends with FIN segments. Sequence numbers count **bytes**. The acknowledgement number is the next byte expected (cumulative).

**Worked example.** A sender's first byte is numbered 1000 and it sends a 500-byte segment. The receiver's ACK is 1500.

### Flow control
The receiver advertises a **window** (rwnd) of the free buffer space. The sender never has more than min(cwnd, rwnd) unacknowledged bytes in flight.

### Congestion control
- **Slow start:** cwnd starts at 1 MSS and doubles every RTT (it grows by 1 MSS per ACK) until it reaches ssthresh.
- **Congestion avoidance:** cwnd grows by about 1 MSS per RTT (additive increase).
- **On a timeout:** ssthresh = cwnd/2 and cwnd = 1 MSS (back to slow start).
- **On three duplicate ACKs (fast retransmit and recovery):** ssthresh = cwnd/2 and cwnd = ssthresh (+3), then congestion avoidance.

**Worked example.** cwnd per RTT: 1, 2, 4, 8 (ssthresh = 8), 9, 10, 11 (timeout at 11). New ssthresh = 5 (⌊11/2⌋), cwnd = 1, then 2, 4, 5 (reaches ssthresh), 6, 7.

### Throughput and timeout
- Maximum throughput with window W and round-trip time RTT: W/RTT, never more than the link rate.
- **Utilisation** of a link = (window in bits / RTT) / link rate.
- **Timeout estimation:** EstimatedRTT = (1 − α)·EstimatedRTT + α·SampleRTT, with α = 0.125; the timeout is EstimatedRTT + 4 × DevRTT.
- **Sequence-number wrap-around:** with 32-bit sequence numbers it takes 2³² bytes sent before they repeat; at 1 Gbps this is about 34 s, so the lifetime of old segments matters.

## Application layer: DNS and HTTP
### DNS
DNS maps names to addresses through a hierarchy: root, top-level domain, authoritative servers. A **recursive** query asks the server to do all the work; an **iterative** query returns a referral to the next server. Resolvers **cache** answers for a time-to-live (TTL).

**Worked example (time).** With no caching, a lookup visits the local resolver (RTT₀), then each server in turn. Total DNS time = sum of the RTTs of all the servers contacted. A cached answer cuts the chain.

### HTTP
- **HTTP is stateless.** Cookies carry state between requests.
- **Non-persistent HTTP:** a new TCP connection per object, so each object costs 2 RTT (handshake plus request) plus transfer time. **Persistent:** the connection is reused. **Pipelining** sends several requests without waiting for each reply.
- Methods: GET (read), POST (send data), HEAD (headers only), PUT, DELETE. Status codes: 200 OK, 301 moved, 404 not found, 500 server error.

### Page-load time arithmetic
A page with a base file and N small objects, one RTT, negligible transfer time:
- **Non-persistent, no parallelism:** (1 + N) × 2 RTT.
- **Persistent without pipelining:** 2 RTT for the base + N × RTT for the objects.
- **Persistent with pipelining:** 2 RTT + 1 RTT.
- Add the DNS time at the start if the address is not cached.

**Caching and proxies:** a web cache serves repeated requests locally. The conditional GET (If-Modified-Since) lets the server answer 304 Not Modified without resending the object.

## Error detection
### CRC strength
With generator G of degree r, a CRC detects all burst errors of length ≤ r. It misses a burst of length r + 1 with probability 2^−(r−1) and longer bursts with probability 2^−r. A generator with the factor (x + 1) detects every odd number of bit errors. CRC-32 is used in Ethernet.

## IP addressing and forwarding
### Subnetting arithmetic
To split a /24 into 8 subnets, borrow 3 bits: /27, each with 32 addresses (30 usable). The subnet increment is 2^(host bits) in the interesting octet. Variable-length subnetting: allocate the largest subnet first, then fit smaller ones in the leftover space without overlap. Example: 192.168.1.0/24 into 100, 50 and 20 hosts: /25 (128), /26 (64), /27 (32).

## Transport layer: TCP
### TCP header fields
Source and destination ports (16 bits each), sequence number (32), acknowledgement number (32), header length, flags (SYN, ACK, FIN, RST, PSH, URG), window size (16), checksum, urgent pointer, options. The minimum header is 20 bytes. The 16-bit window field limits the window to 65,535 bytes unless the window-scale option is used.
