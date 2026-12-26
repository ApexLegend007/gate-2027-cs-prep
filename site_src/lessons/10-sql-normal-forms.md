<!-- short: SQL and normal forms -->
<!-- subject: Databases -->
<!-- subjectslug: databases -->
<!-- weight: about 2 marks each for SQL and normal forms, both in 7 of 8 past papers -->
# SQL, functional dependencies and normal forms

**Why it matters:** SQL/relational algebra and normal forms each appeared in 7 of 8 papers. The syllabus lists relational algebra, tuple calculus, SQL, integrity constraints, normal forms, and transactions.

## 1. Attribute closure and keys
Given functional dependencies (FDs), the **closure X⁺** is every attribute you can reach from X.

**Example.** R(A,B,C,D,E) with A → B, B → C, CD → E.
- A⁺ = {A, B, C}; D⁺ = {D}; (AD)⁺ = {A, B, C, D, E} = all attributes.
- A and D never appear on the right of any FD, so they are in **every** key. So **AD** is the only candidate key. (Computed by script.)

## 2. Normal forms
- **1NF:** attribute values are atomic.
- **2NF:** no non-prime attribute depends on **part** of a candidate key.
- **3NF:** for every FD X → A, X is a superkey **or** A is a prime attribute.
- **BCNF:** for every non-trivial FD X → A, X is a superkey.

In the example, A → B has A not a superkey, so R is not even in 2NF (B depends on part of the key AD). Decompose using the violating FD, e.g. R1(A,B,C) and R2(A,D,E); check the result is **lossless** (the common attribute A is a key of R1) and ask whether FDs are preserved.

## 3. SQL patterns that keep appearing
On Student(sid, name, dept) and Enroll(sid, cid, marks), with data:
Student: (1 Asha CS), (2 Ben CS), (3 Chen EE), (4 Dia EE). Enroll: (1 DB 80), (1 OS 70), (2 DB 60), (3 DB 90), (3 OS 50), (3 CN 70).

- `SELECT dept, COUNT(*) FROM Student GROUP BY dept;` → CS 2, EE 2.
- `SELECT s.name, AVG(e.marks) FROM Student s JOIN Enroll e ON s.sid = e.sid GROUP BY s.sid HAVING COUNT(*) >= 2;` → Asha 75.0, Chen 70.0.
- `SELECT name FROM Student s WHERE NOT EXISTS (SELECT * FROM Enroll e WHERE e.sid = s.sid);` → Dia.
(I ran these in SQLite to get the results.)

Key rules: WHERE filters rows **before** grouping; HAVING filters groups. `COUNT(*)` counts rows; `COUNT(col)` skips NULLs. Comparisons with NULL are never true.

## 4. Serializability
A schedule is **conflict serializable** if its precedence graph (edge Tᵢ → Tⱼ when an operation of Tᵢ conflicts with a **later** operation of Tⱼ on the same item, at least one a write) has **no cycle**.
**Example.** r1(x), w2(x), w1(x): r1 before w2 gives T1 → T2; w2 before w1 gives T2 → T1. The cycle means it is **not** conflict serializable.

## 5. B and B+ trees
Conventions differ, so use the **definition the question gives** (maximum keys per node, or order). In a B+ tree all keys appear in the leaves, and leaves are linked for range scans.

## 6. Traps
- Declaring a key without checking its closure covers all attributes.
- Forgetting that a BCNF decomposition may lose dependency preservation, while 3NF decomposition can always be lossless and dependency preserving.
- Using WHERE on aggregates (use HAVING).

## 7. Practice
1. For R(A,B,C) with A → B and B → C, find the candidate key and the highest normal form.
2. Is r1(x) w2(x) r2(y) w1(y) conflict serializable?

<details markdown="1"><summary>Answers</summary>

1. A⁺ = ABC so **A** is the key. B → C has B not a superkey and C non-prime, so 3NF fails: the highest is **2NF** (A is a single-attribute key, so there is no partial dependency).
2. r1(x) before w2(x): T1 → T2. r2(y) before w1(y): T2 → T1. A cycle, so **not** conflict serializable.
</details>
