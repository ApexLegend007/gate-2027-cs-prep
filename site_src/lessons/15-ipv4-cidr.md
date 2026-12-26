<!-- short: IPv4 and CIDR -->
<!-- subject: Computer Networks -->
<!-- subjectslug: networks -->
<!-- weight: about 2.6 marks per paper, appeared in all 8 past papers -->
# IPv4 addresses, CIDR, forwarding and fragmentation

**Why it matters:** IP addressing questions appeared in every paper from 2022 to 2026, and the 2027 syllabus keeps IPv4 fragmentation, CIDR and NAT. (ARP, DHCP and ICMP were removed in 2027, so skip them.)

## 1. An address is 32 bits
`192.168.10.77` is four bytes. A **prefix length** `/n` says the first *n* bits name the network and the rest name the host.

- Block size = 2^(32−n) addresses.
- Usable hosts = 2^(32−n) − 2 (the first address is the network, the last is the broadcast).
- Mask for `/26` = 255.255.255.192.

## 2. Find the network and broadcast (the "block" trick)
Find the octet where the prefix ends and compute the block size in that octet.

**Example:** `192.168.10.77/26`. The host part is 6 bits, so the block size in the last octet is 64. Blocks start at 0, 64, 128, 192. 77 is in [64, 127], so:
- network = 192.168.10.64
- broadcast = 192.168.10.127
- usable hosts: .65 to .126, which is 62.

**Example:** mask `255.255.240.0` is `/20`, so 2^12 = 4096 addresses and 4094 usable hosts.

## 3. Aggregating blocks (CIDR)
Two adjacent blocks of equal size merge into one block with a prefix one bit shorter, **only if** the first one starts on the correct boundary.
`200.1.0.0/24` + `200.1.1.0/24` → `200.1.0.0/23`. (The third octet values 0 and 1 differ only in the last bit.)

## 4. Forwarding: longest prefix match
A router picks the matching table entry with the **longest** prefix.

| Entry | Next hop |
|---|---|
| 10.0.0.0/8 | A |
| 10.1.0.0/16 | B |
| 10.1.2.0/24 | C |
| 0.0.0.0/0 (default) | D |

Destination 10.1.2.9 matches all three of the first rows, and the longest is /24, so **C**. 10.1.9.9 → **B**. 10.9.9.9 → **A**. 11.0.0.1 → **D**.

## 5. Fragmentation
Header is 20 bytes (no options). Each fragment's data length (except the last) must be a **multiple of 8**, because the offset field counts 8-byte units.

**Example:** a 4000-byte datagram (so 3980 bytes of data), MTU 1500.
- Max data per fragment: 1500 − 20 = 1480, and 1480 is a multiple of 8. ✔
- Fragments carry 1480, 1480 and 1020 bytes of data.
- Total lengths: 1500, 1500, 1040.
- Offsets (units of 8 bytes): 0, 185, 370. More-fragments flag: 1, 1, 0.

(I checked these numbers by computing them with a script.)

## 6. NAT in one paragraph
A NAT box rewrites the **source address and port** of outgoing packets (and the checksum), and keeps a table to reverse it for replies. Any router, NAT or not, also decreases the TTL and updates the header checksum, so "which fields change" questions need care.

## 7. Traps
- Forgetting the −2 for usable hosts.
- Splitting data using 1500 instead of 1480 (the MTU includes the header).
- Offsets are in 8-byte units, not bytes.
- Subnetting the wrong octet: always find where the prefix ends first.

## 8. Practice
1. Network and broadcast of `172.16.37.200/21`, and the number of usable hosts?
2. How many /26 subnets fit in a /22?
3. A 2020-byte datagram (20-byte header) must cross a link with MTU 820. Give the fragment total lengths and offsets.

<details markdown="1"><summary>Answers</summary>

1. /21 leaves 11 host bits, so the third octet block size is 8: 37 lies in [32, 39]. Network **172.16.32.0**, broadcast **172.16.39.255**, usable hosts 2^11 − 2 = **2046**.
2. 2^(26−22) = **16**.
3. Data = 2000. Max per fragment 800 (a multiple of 8). Fragments: 800, 800, 400 bytes of data → total lengths **820, 820, 420**, offsets **0, 100, 200**.
</details>

