## ER model and the relational model
### Entities, relationships and keys
An **entity** is a thing, with **attributes**. A **relationship** links entities. **Cardinality:** 1:1, 1:N, M:N. **Participation** is total (every entity takes part) or partial. A **weak entity** has no key of its own and depends on an owner entity.

- **Superkey:** any attribute set that determines all attributes. **Candidate key:** a minimal superkey. **Primary key:** the candidate key chosen. **Foreign key:** refers to a key of another table.
- **Number of superkeys:** a relation R(A₁…Aₙ) with a single candidate key of k attributes has 2^(n − k) superkeys.

### Mapping to tables
- Each strong entity becomes a table. An M:N relationship becomes its own table with both keys. A 1:N relationship adds a foreign key on the N side. A 1:1 relationship adds a foreign key to either side (the total-participation side is best).
- **Minimum number of tables:** merge 1:N and 1:1 relationships into entity tables; each M:N needs its own table.
- **Referential actions** on delete or update: CASCADE, SET NULL, SET DEFAULT, RESTRICT (or NO ACTION).

## Relational algebra and tuple calculus
### Operators and result sizes
- **σ** selection (rows), **π** projection (columns, removes duplicates), **×** Cartesian product, **⋈** join, **∪, ∩, −** set operations (need union-compatible relations), **ρ** rename, **÷** division.
- Result sizes: |σ| ≤ |R|. |R × S| = |R|·|S|. |R ∪ S| ranges from max(|R|, |S|) to |R| + |S|. A natural join of R and S is at most |R|·|S|, and if the join attribute is a key of S (and a foreign key in R) the result has at most |R| tuples.
- **Outer joins** keep the unmatched rows of one or both sides, filling with NULL.

### Division
R ÷ S gives the values of the attributes of R not in S that appear in R together with **every** tuple of S. "Students who took all courses" is a division.

**Worked example.** Enrolled(student, course) = {(a,c1), (a,c2), (b,c1)} and Courses = {c1, c2}. Enrolled ÷ Courses = {a}.

### Tuple calculus and equivalences
{t | P(t)} gives the tuples satisfying P. It must be **safe** (finite). Optimisation uses equivalences: push selections down, combine σ and × into a join, cascade projections.

## SQL
### Query structure and evaluation order
`SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY`. The logical order is FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. `WHERE` filters rows before grouping; `HAVING` filters groups after aggregation.

### Joins, subqueries and aggregates
- **INNER JOIN** keeps matching rows; **LEFT / RIGHT / FULL OUTER** keep unmatched ones from one or both sides.
- **IN, EXISTS, ANY, ALL** work with subqueries. A correlated subquery refers to the outer row.
- **Aggregates** COUNT, SUM, AVG, MIN, MAX ignore NULLs, except `COUNT(*)`, which counts rows.

### NULL and three-valued logic
Any comparison with NULL is **unknown**. `NULL = NULL` is unknown, not true. `WHERE` keeps only rows that are TRUE. Use `IS NULL`. `NOT IN` with a NULL in the subquery returns no rows.

**Worked example.** A table with a column holding 1, 2, NULL: `COUNT(*)` = 3, `COUNT(col)` = 2, `AVG(col)` = 1.5, and `SELECT ... WHERE col <> 1` returns only the row with 2.

### Set operators, constraints and updates
`UNION`, `INTERSECT`, `EXCEPT` remove duplicates unless `ALL` is used. Constraints: PRIMARY KEY, UNIQUE, NOT NULL, CHECK, FOREIGN KEY. **Triggers** run automatically on an event. **Stored procedures** are saved programs. **Cursors** fetch rows one at a time.

## Functional dependencies and normal forms
### FDs, closure and keys
X → Y means that equal X values imply equal Y values. **Armstrong's axioms:** reflexivity, augmentation, transitivity (plus union, decomposition and pseudo-transitivity derived).

**Attribute closure X⁺:** start with X; repeatedly add the right-hand side of any FD whose left side is already inside. X is a **superkey** if X⁺ is all attributes.

**Finding candidate keys:** attributes that appear on no right-hand side must be in every key. Start from those, check the closure, and add more only if needed.

**Worked example.** R(A, B, C, D) with A → B, B → C, C → D. A appears only on the left; A⁺ = {A, B, C, D}. A is the only candidate key.

### Normal forms
- **1NF:** atomic values. **2NF:** no partial dependency of a non-prime attribute on part of a key. **3NF:** for every X → A, X is a superkey or A is prime. **BCNF:** for every non-trivial X → A, X is a superkey.
- **BCNF ⇒ 3NF ⇒ 2NF ⇒ 1NF.** Every two-attribute relation is in BCNF.
- Highest normal form: check each FD; the weakest violated condition decides.

### Minimal cover and decomposition
A **minimal cover** has single-attribute right sides, no extraneous left-side attributes, and no redundant FD. A good decomposition is **lossless** (the join gives back the original: R₁ ∩ R₂ must be a key of R₁ or of R₂) and ideally **dependency preserving**. 3NF always has a lossless, dependency-preserving decomposition; BCNF is lossless but may lose dependencies. **4NF** removes non-trivial multivalued dependencies.

## Indexing and file organisation
### Blocks and index types
- **Blocking factor** = ⌊block size / record size⌋. Blocks needed = ⌈records / blocking factor⌉.
- **Dense index:** an entry for every record. **Sparse index:** one entry per block. **Primary index:** on the ordered key; **clustering:** on an ordered non-key; **secondary:** on an unordered field (dense).
- Binary search on a sorted file with b blocks costs ⌈log₂ b⌉ block accesses.

### B and B+ trees
A **B+ tree** keeps all data pointers in the leaves, linked in order; internal nodes hold only keys.
- **Order p:** an internal node holds up to p pointers and p − 1 keys. A leaf holds up to p − 1 keys (convention varies; read the question).
- **Minimum:** an internal node (non-root) has at least ⌈p/2⌉ pointers.
- **Height h, order p:** a B+ tree can index up to roughly p^h leaves-worth of keys; to find the height, count how many keys fit by level.

**Worked example.** Block 1,024 bytes, key 8 bytes, pointer 8 bytes: p satisfies 8(p − 1) + 8p ≤ 1,024, so p ≤ 64.5, so p = 64.

### Insertion, deletion and hashing
Insert into the proper leaf. If it overflows, split and push a key up. Delete from the leaf; if it underflows, borrow from a sibling or merge. **Hashing** gives O(1) lookup for equality but cannot do range queries. **Extendible hashing** doubles a directory when a bucket overflows.

## Transactions and concurrency control
### ACID
**A**tomicity (all or nothing), **C**onsistency, **I**solation, **D**urability.

### Schedules and serializability
A schedule is **conflict serializable** if its **precedence graph** has no cycle. Two operations conflict if they are on the same item, from different transactions, and at least one is a write. Build the graph: an edge Tᵢ → Tⱼ for each conflict where Tᵢ's operation comes first. A topological order gives an equivalent serial schedule.

**View serializability** is weaker (a larger class): every conflict-serializable schedule is view-serializable, but not the other way round. Schedules with blind writes can be view- but not conflict-serializable.

### Locking
**Shared (S) and exclusive (X)** locks. **Two-phase locking (2PL):** a growing phase then a shrinking phase; no lock after the first unlock. 2PL ensures conflict serializability but can deadlock. **Strict 2PL** holds exclusive locks until commit, preventing cascading rollbacks. **Rigorous 2PL** holds all locks until commit.

### Recoverability and timestamps
- **Recoverable:** a transaction commits only after every transaction it read from has committed. **Cascadeless:** transactions read only committed data. **Strict:** also no overwriting of uncommitted data.
- **Timestamp ordering:** each transaction gets a timestamp; an operation arriving "too late" causes a rollback; no deadlocks.
- **Number of schedules:** interleaving transactions with m and n operations gives C(m + n, m) schedules; a serial schedule count for n transactions is n!.
- **Logging and recovery:** write-ahead log; undo uncommitted transactions and redo committed ones after a crash.

## ER model and the relational model
### ER concepts
Attributes can be simple or composite, single-valued or multivalued, stored or derived. A multivalued attribute becomes its own table. A relationship can have attributes. Participation and cardinality constraints are shown on the diagram. Keys: each entity set needs a key, except weak entity sets, which use the owner's key plus a partial key.

### Generalisation and specialisation
Specialisation splits an entity set into subclasses (Employee into Manager and Engineer); generalisation merges similar sets into a superclass. Constraints: **disjoint** or **overlapping**, **total** or **partial**. Mapping options: one table per subclass with the superclass key, one table for everything with a type column, or tables only for subclasses.

## Relational algebra and tuple calculus
### Expressive power
Relational algebra and safe tuple relational calculus have the same expressive power (Codd's theorem). Basic operators: select, project, union, difference, Cartesian product (rename too); the others (join, intersection, division) can be derived. Plain relational algebra cannot compute transitive closure or aggregates.

### Typical questions
Write a query for "students who took all courses" (division), "employees who earn more than all in a dept", "pairs with a common attribute" (rename and join); estimate result sizes; say which expressions are equivalent; find the minimum and maximum number of tuples in a join.

## SQL
### Division in SQL
"Find students who took every course" is done with a double NOT EXISTS: select a student such that there does not exist a course for which there does not exist an enrolment of that student. Another way: GROUP BY student HAVING COUNT(DISTINCT course) = (SELECT COUNT(*) FROM courses).

## Functional dependencies and normal forms
### 1NF
A relation is in first normal form if every attribute holds a single atomic value and there are no repeating groups. A table with a phone-numbers column holding several numbers violates it. Fix by splitting into rows or a separate table. Every relation in the relational model is in 1NF by definition; the interesting normal forms are 2NF and beyond.
