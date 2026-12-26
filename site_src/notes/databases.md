# Notes: Databases

The syllabus: ER model, relational model (relational algebra, tuple calculus), SQL, integrity constraints, normal forms, file organisation and indexing (B and B+ trees), transactions and concurrency control.

## ER model and the relational model
{{stat DBMS|ER/relational model}} {{lesson er-relational-algebra}}
### Foundation
- **ER concepts:** entity, attribute (simple, composite, multivalued, derived), relationship, cardinality ratios (1:1, 1:N, M:N), participation (total or partial), weak entities.
- **Mapping to tables:** strong entity to table; M:N relationship to its own table; 1:N as a foreign key on the N side; multivalued attribute to its own table.
- **Keys:** superkey, candidate key, primary key, foreign key. **Integrity:** entity integrity (primary key not null), referential integrity (a foreign key matches an existing key or is null).
### Advancing
- **Number of superkeys:** with candidate key sets, count the attribute sets that contain at least one candidate key. For a relation with n attributes and a single candidate key of size k, there are 2^(n − k) superkeys.
- **Referential actions:** ON DELETE CASCADE, SET NULL or restrict; check what an insertion, deletion or update on either table does.
- **Minimum number of tables** for a given ER diagram (merge the relationship into the N side whenever possible).
- **Generalisation and specialisation:** ways to map a hierarchy to tables.

## Relational algebra and tuple calculus
{{stat DBMS|Relational algebra/calculus/SQL}} {{lesson er-relational-algebra}}
### Foundation
- **Operators:** select σ, project π, union, intersection, difference, Cartesian product, join ⋈, rename ρ, division ÷.
- **Sizes of results:** product |R||S|; selection at most |R|; natural join at most |R||S|; for a join on a key of S the result has at most |R| rows.
- **Tuple calculus:** { t | P(t) }, with existential and universal quantifiers.
### Advancing
- **Division:** the values of R associated with **all** values of S; expressible with projection, product and difference.
- **Outer joins** keep unmatched rows, filling the missing side with nulls.
- **Equivalences used in optimisation:** push selections down, combine cascading selections, join order affects intermediate sizes but not the result.
- **Expressive power:** relational algebra and safe tuple calculus are equivalent.
- **Typical questions:** the number of rows returned, which expression finds a given set, whether two expressions are equivalent.

## SQL
{{stat DBMS|Relational algebra/calculus/SQL}} {{lesson sql-normal-forms}}
### Foundation
- **Query form:** SELECT … FROM … WHERE … GROUP BY … HAVING … ORDER BY …; WHERE filters rows before grouping and HAVING filters groups.
- **Joins and subqueries:** inner and outer joins; IN, EXISTS, ANY/ALL; correlated subqueries.
- **Aggregates:** COUNT, SUM, AVG, MIN, MAX; they ignore NULLs (except COUNT(*)).
- **Updates and constraints:** INSERT, UPDATE, DELETE; PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK, NOT NULL; views.
### Advancing
- **NULL and three-valued logic:** any comparison with NULL is unknown; `x = NULL` never matches, use `IS NULL`; NOT IN with a NULL in the list returns no rows.
- **DISTINCT and set operators:** UNION removes duplicates, UNION ALL keeps them; COUNT(DISTINCT x) counts unique non-null values.
- **Division in SQL:** group by the candidate and compare COUNT(DISTINCT …) with the size of the divisor.
- **Evaluation order** (FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY) explains many surprising results; try small tables by hand.
- **Triggers, stored procedures and cursors** are less common.

## Functional dependencies and normal forms
{{stat DBMS|Normal forms/dependencies}} {{lesson sql-normal-forms}}
### Foundation
- **Functional dependency** X → Y: equal X values imply equal Y values. **Closure** X⁺: all attributes determined by X; use it to test keys and implied dependencies.
- **Armstrong's axioms:** reflexivity, augmentation, transitivity.
- **Candidate key:** a minimal set whose closure is all attributes.
- **Normal forms:** 1NF (atomic values), 2NF (no partial dependency of a non-prime attribute on part of a key), 3NF (for every X → A, X is a superkey or A is prime), BCNF (for every non-trivial X → A, X is a superkey).
### Advancing
- **Finding all candidate keys:** attributes that never appear on a right side must be in every key; attributes that appear only on right sides are in none; test combinations of the others.
- **Minimal cover:** split right sides, remove extraneous left-hand attributes, remove redundant dependencies.
- **Decomposition:** a decomposition should be **lossless** (the join returns the original; for two relations R₁ ∩ R₂ must be a key of one of them) and ideally **dependency preserving**. BCNF decomposition is always lossless but may lose dependencies; 3NF synthesis gives both.
- **Highest normal form** of a given relation: check BCNF, then 3NF, then 2NF. Every two-attribute relation is in BCNF.
- **4NF and multivalued dependencies** appear in a small number of questions.

## Indexing and file organisation
{{stat DBMS|Indexing/file organization (B/B+)}} {{lesson transactions-b-plus-trees}}
### Foundation
- **Records per block** = ⌊block size / record size⌋; blocks for a file = ⌈records / records per block⌉.
- **Index types:** primary (on the ordered key), clustering, secondary; dense (an entry per record) vs sparse (an entry per block).
- **B+ tree:** balanced, all data pointers in the leaves, leaves linked for range scans; internal nodes only guide the search.
### Advancing
- **Order of a B+ tree** depends on the textbook: with p pointers per internal node and key size k, block size B, pointer size P: (p − 1)k + pP ≤ B. Always compute from the stated block size, not from a memorised formula.
- **Node limits:** an internal node (non-root) has at least ⌈p/2⌉ children; a leaf holds at least ⌈(p − 1)/2⌉ keys (with the standard convention).
- **Height and the number of keys** reachable: the maximum keys for a tree of height h follow from the fan-out; a search costs h + 1 block accesses.
- **Insertion and deletion:** split a full node and push the middle key up; on deletion borrow or merge if a node underflows. Draw the tree after each operation.
- **Index sizes:** number of index blocks = ⌈entries / entries per block⌉, repeated for each level of a multilevel index.
- **Hashing as a file organisation** (static and extendible hashing) is less common.

## Transactions and concurrency control
{{stat DBMS|Transactions/concurrency control}} {{lesson transactions-b-plus-trees}}
### Foundation
- **ACID:** atomicity, consistency, isolation, durability.
- **Schedules:** serial, serializable. A schedule is **conflict serializable** iff its precedence graph (an edge Tᵢ → Tⱼ for each conflicting operation pair where Tᵢ comes first) has no cycle. Conflicts: read–write, write–read, write–write on the same item.
- **Locking:** shared and exclusive locks; **two-phase locking (2PL)** has a growing phase and a shrinking phase and guarantees conflict serializability.
### Advancing
- **Strict 2PL and rigorous 2PL** hold exclusive (or all) locks until commit and avoid cascading aborts.
- **View serializability** is more general than conflict serializability; checking it is NP-complete.
- **Recoverability:** a schedule is recoverable if a transaction commits only after every transaction it read from has committed; cascadeless schedules read only committed data; strict schedules also forbid overwriting uncommitted data.
- **Deadlocks in 2PL** are detected with a wait-for graph.
- **Timestamp ordering:** a transaction's read or write is rejected if it conflicts with a younger operation (use the read and write timestamps of the item).
- **Number of serial orders or serializable schedules:** n! serial schedules for n transactions; counting the conflict-equivalent ones needs the precedence graph's topological orders.
- **Logging and recovery:** write-ahead logging, undo and redo, checkpoints.

## Practice questions with answers
**ER and relational model, algebra, SQL**
1. An M:N relationship between STUDENT and COURSE: how many tables result?
2. R(A, B, C, D) has A as its only candidate key. How many superkeys?
3. A column Score holds the values 1, NULL, 3. What do COUNT(\*), COUNT(Score) and AVG(Score) return?
4. What does `SELECT * FROM T WHERE x NOT IN (1, NULL)` return when T has rows with x = 2 and x = 3?
5. R has 10 rows; its foreign key column refers to the primary key of S. How many rows can R ⋈ S have, at most?

**Normal forms**
6. R(A, B, C, D) with A → B, B → C, C → D. What is the candidate key and the highest normal form?
7. R(A, B, C, D, E) with AB → C, C → D, D → E. What is the candidate key?
8. R(A, B, C) is split into (A, B) and (B, C) with B → C. Is the split lossless?

**Indexing**
9. Block 1024 bytes, key 8 bytes, pointer 8 bytes: the largest order p of a B+ tree internal node?
10. 10,000 records of 100 bytes in 1024-byte blocks (unspanned): how many blocks?

**Transactions**
11. Is r₁(x) w₂(x) w₁(x) conflict serializable?
12. How many serial schedules exist for 4 transactions?

<details markdown="1"><summary>Answers</summary>

1. **3**: both entity tables and one for the relationship.
2. 2³ = **8** (A plus any subset of the other three).
3. **3, 2, 2** (COUNT(\*) counts rows; COUNT and AVG skip NULL, and the average is (1 + 3)/2).
4. **No rows**: with a NULL in the list, x NOT IN (1, NULL) is never true.
5. **10**.
6. Key **A**. B → C has a non-key left side with a non-prime right side, so it fails 3NF; there is no partial dependency, so the highest form is **2NF**.
7. (AB)⁺ = ABCDE, so the key is **AB**.
8. **Yes**: the common attribute B determines C, so it is a key of the second relation.
9. (p − 1) × 8 + p × 8 ≤ 1024, so 16p ≤ 1032 and p = **64**.
10. 1024 / 100 gives 10 records per block, so 10,000 / 10 = **1000** blocks.
11. T1 → T2 (r₁ before w₂) and T2 → T1 (w₂ before w₁) make a cycle: **not** conflict serializable.
12. 4! = **24**.
</details>
