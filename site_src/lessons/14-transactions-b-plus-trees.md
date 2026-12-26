<!-- short: Transactions and B+ trees -->
<!-- subject: Databases -->
<!-- subjectslug: databases -->
<!-- weight: transactions about 1.4 and indexing about 1.1 marks per paper, each in 6 of 8 past papers -->
# Transactions, serializability and B+ trees

**Why it matters:** transactions and concurrency control appeared in 6 of the 8 papers (2022–2026) and indexing in 6 as well. The syllabus lists "file organization, indexing (e.g., B and B+ trees)" and "transactions and concurrency control".

## 1. ACID
- **Atomicity:** all of a transaction or none of it. **Consistency:** a transaction takes the database from one valid state to another. **Isolation:** concurrent transactions behave as if run one after another. **Durability:** once committed, the effects survive a crash.

## 2. Conflict serializability
Two operations **conflict** if they belong to different transactions, touch the same item, and at least one is a write. Draw an edge Tᵢ → Tⱼ whenever an operation of Tᵢ conflicts with a **later** operation of Tⱼ. The schedule is conflict serializable **exactly when this precedence graph has no cycle**, and a topological order of the graph gives an equivalent serial order.

**Three examples (checked by a program):**
- r₁(x) r₂(x) w₁(x) w₂(x): edges T₁→T₂ (r₁ before w₂) and T₂→T₁ (r₂ before w₁). A cycle, so **not** conflict serializable.
- r₁(x) w₁(x) r₂(x) w₂(x) r₁(y) w₁(y): the only edge is T₁→T₂. No cycle, so it **is** serializable, equivalent to T₁ then T₂. (T₁'s later work on y does not matter because T₂ never touches y.)
- r₁(x) w₂(x) r₂(y) w₁(y): edges T₁→T₂ (on x) and T₂→T₁ (on y). A cycle, so **not** serializable.

## 3. Locking and recovery
- **Two-phase locking (2PL):** a transaction first only acquires locks (growing phase), then only releases them (shrinking phase). Every 2PL schedule is conflict serializable.
- **Strict 2PL** keeps write locks until commit, which also prevents cascading aborts. 2PL can still **deadlock**.
- A schedule is **recoverable** if no transaction commits before the transaction whose data it read has committed; **cascadeless** if transactions read only committed data.
- **Timestamp ordering:** each transaction gets a timestamp; an operation that arrives "too late" for an item aborts its transaction.
- Conflict serializable ⊂ view serializable, so a schedule can be view serializable without being conflict serializable (this needs blind writes).

## 4. B+ trees: capacity numbers
Conventions differ between textbooks, so use the definition **the question states** (maximum keys per node, or maximum pointers). In a B+ tree all data pointers are in the leaves, and the leaves are linked for range queries.

**Example (computed).** A node fills one 4096-byte block. A key takes 12 bytes and a block pointer 8 bytes. An internal node with k keys holds k + 1 pointers, so we need 8(k + 1) + 12k ≤ 4096, which gives 20k ≤ 4088 and **k = 204**. The **fan-out** is 205. A tree with a root, one internal level and a leaf level can have at most 205 × 205 = **42,025** leaves.

**Height.** Suppose 10 million records, 100 records per leaf, fan-out 205. Leaves: 10,000,000 / 100 = 100,000. The level above needs ⌈100,000 / 205⌉ = 488 nodes, the next ⌈488 / 205⌉ = 3, and then 1 root. That is **4 levels** (3 internal levels plus the leaves), so finding a record takes 4 block reads.

**Insertion:** put the key in the right leaf; if the leaf overflows, split it and copy the middle key up to the parent; if the parent overflows, split it too, pushing the middle key up (not copying). The tree grows in height only when the root splits.

## 5. Traps
- Adding an edge for read–read pairs (they do not conflict).
- Drawing edges in the wrong direction (earlier operation → later operation).
- Concluding "not serializable" from a single bad ordering instead of checking for a cycle.
- Mixing "order of a B+ tree" conventions: read what the question defines.

## 6. Practice
1. Is r₁(x) r₂(y) w₁(y) w₂(x) conflict serializable?
2. A node holds 1024 bytes; keys take 8 bytes and pointers 4 bytes. What is the largest number of keys in an internal node? (Hint: 4(k + 1) + 8k ≤ 1024.)

<details markdown="1"><summary>Answers</summary>

1. r₁(x) comes before w₂(x), so T₁→T₂. r₂(y) comes before w₁(y), so T₂→T₁. The two edges form a cycle: **not** conflict serializable.
2. 12k + 4 ≤ 1024 gives k ≤ 85, so **85** keys.
</details>
