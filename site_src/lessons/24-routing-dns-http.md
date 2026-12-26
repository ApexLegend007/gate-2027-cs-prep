<!-- short: Routing, DNS and HTTP -->
<!-- subject: Computer Networks -->
<!-- subjectslug: networks -->
<!-- weight: routing about 0.5, DNS and HTTP about 0.5 marks per paper (3 of 8 papers each) -->
# Distance-vector and link-state routing, DNS and HTTP

**Why it matters:** the 2027 syllabus names "distance vector and link state routing" and "DNS and HTTP". They appear less often than IP or TCP, but they are cheap marks once you know the arithmetic.

## 1. Distance-vector routing (Bellman–Ford)
Each router keeps a table of the best known distance to every destination and periodically sends it to its neighbours. A router updates its entry for destination d with min over neighbours n of [cost(to n) + n's distance to d]. Tables converge after at most (number of routers − 1) rounds.

**Example (computed).** Four routers A, B, C, D with link costs A–B 1, B–C 2, C–D 1, A–D 7. A's best route to D is A–B–C–D with cost 1 + 2 + 1 = **4**, better than the direct link of cost 7; A's cost to C is **3**. Initially A knows only D (7) and B (1); after the neighbours' tables arrive, it learns the cheaper route.
- **Count to infinity:** after a link failure, routers can keep raising their estimates in steps. Remedies: set a small maximum (RIP uses 16 as infinity), **split horizon**, poisoned reverse.

## 2. Link-state routing (Dijkstra)
Each router floods information about its **own** links to all routers, so everyone has the whole map, and each runs Dijkstra's algorithm locally. It converges faster than distance vector and is not prone to count-to-infinity, but it needs more memory and message traffic. OSPF is a link-state protocol; RIP is distance vector.

| | Distance vector | Link state |
|---|---|---|
| Information shared | my whole table | my own link costs |
| Shared with | neighbours only | everybody (flooding) |
| Algorithm | Bellman–Ford | Dijkstra |
| Problem | slow convergence, count to infinity | more state and traffic |

## 3. DNS
DNS maps names to addresses. A resolver finds an address by asking the **root** servers, then the **top-level domain** (TLD) servers, then the domain's **authoritative** server. In **iterative** resolution the resolver contacts each server itself; in **recursive** resolution the server asked does the work for it.
**Time example.** A local resolver is 5 ms from the client and must ask the root (30 ms away), then the TLD server (20 ms), then the authoritative server (10 ms). The time for one uncached lookup is about 5 + 30 + 20 + 10 = **65 ms** (ignoring processing). Cached answers skip steps.

## 4. HTTP and page-load time
HTTP runs over TCP. Opening a TCP connection costs **1 round-trip time (RTT)**; each request and response costs another RTT (ignoring transmission time). For a page with 1 base file and 5 embedded objects (6 objects in all):
- **Non-persistent connections** (a new connection for each object, one after another): each object costs 2 RTT, so **12 RTT**.
- **Persistent, no pipelining** (one connection, one request at a time): 1 RTT to connect plus 1 RTT per object: 1 + 6 = **7 RTT**.
- **Persistent with pipelining** (requests sent without waiting): 1 RTT to connect, 1 RTT for the base file, and 1 RTT for all 5 objects together: **3 RTT**.
HTTP/1.1 uses persistent connections by default. HTTP is stateless; **cookies** add state. A GET request asks for data; POST sends data.

## 5. Traps
- Adding the TCP handshake to every object even when the connection is persistent.
- Forgetting the base file must arrive before the embedded objects can be requested.
- Mixing up which protocol is distance vector (RIP) and which is link state (OSPF).
- Treating DNS caching as always on: a question says "no records cached" when it wants the full chain.

## 6. Practice
1. A page has 1 base file and 9 objects. With non-persistent HTTP, one object at a time, how many RTTs (ignoring transmission time)?
2. How many rounds can a distance-vector network of 8 routers take, at most, to converge?
3. Which algorithm does each router in OSPF run?

<details markdown="1"><summary>Answers</summary>

1. 10 objects × 2 RTT = **20 RTT**.
2. At most 8 − 1 = **7** rounds.
3. **Dijkstra's** shortest-path algorithm.
</details>
