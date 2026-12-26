<!-- short: ER and relational algebra -->
<!-- subject: Databases -->
<!-- subjectslug: databases -->
<!-- weight: relational algebra, calculus and SQL about 2.0 marks per paper; ER and the relational model about 0.6 -->
# ER model, relational algebra and tuple calculus

**Why it matters:** relational algebra and SQL appeared in 7 of the 8 papers (2022–2026) and the ER/relational model in 5. The syllabus begins with "ER-model; relational model: relational algebra, tuple calculus, SQL; integrity constraints".

## 1. The ER model and mapping to tables
- **Entity** (a thing with attributes, identified by a key), **relationship** (an association), and **cardinality** (1:1, 1:N, M:N). A **weak entity** has no key of its own and depends on an owner entity (it uses the owner's key plus a partial key).
- **Mapping rules:**
  - each strong entity becomes a table;
  - an **M:N** relationship becomes its own table whose key combines both entity keys;
  - a **1:N** relationship is stored as a foreign key on the N side (no new table);
  - a **1:1** relationship is stored as a foreign key on either side;
  - a weak entity's table includes the owner's key.
- Integrity constraints: **primary key** (unique, not null), **foreign key** (refers to a key of another table), **entity** and **referential integrity**.

## 2. Relational algebra operators
| Operator | Meaning |
|---|---|
| σ (selection) | keep rows that satisfy a condition |
| π (projection) | keep some columns (and remove duplicate rows) |
| ∪, ∩, − | set operations (need the same columns) |
| × | cross product: every row with every row |
| ⋈ | join: a cross product followed by a selection |
| ρ | rename |
| ÷ | division: the values that go with **all** rows of the divisor |

## 3. Counting result sizes (checked in SQLite)
Let R(a, b) have rows (1,1), (2,1), (3,2), (4,3) and S(b, c) have rows (1,10), (2,20), (2,30), (5,50).
- Cross product R × S has 4 × 4 = **16** rows.
- The natural join on b has **4** rows: b = 1 matches 1 row of S for each of the two R rows (2 rows), b = 2 matches 2 rows of S (2 rows), and b = 3 matches nothing.
- The **left outer join** adds the R rows with no match, here the row with b = 3, giving **5** rows.
- For a join on a foreign key, the result has at most as many rows as the table holding the foreign key.
- **Selection** never increases the row count; **projection** never increases it either (duplicates are removed in algebra, not in SQL unless DISTINCT).

## 4. Division
Table T(student, course) lists (1,a), (1,b), (2,a), (3,a), (3,b), (3,c). Courses C = {a, b}. T ÷ C returns the students who took **every** course in C: students **1 and 3**. (In SQL this is a GROUP BY with HAVING COUNT(DISTINCT course) equal to the size of C; I ran it.)
Division can be written with the other operators: T ÷ C = π_student(T) − π_student((π_student(T) × C) − T).

## 5. Tuple relational calculus
A query is written { t | P(t) }, with a predicate P over tuple variables. "Names of employees earning more than 50" is { t.name | Employee(t) ∧ t.salary > 50 }. Use ∃ for "there is a matching tuple" and ∀ for "for all tuples". A query is **safe** if it returns only values that appear in the database; relational algebra and safe tuple calculus have the same expressive power.

## 6. Traps
- Forgetting that natural join joins on **all** columns with the same name.
- Treating outer join rows as unmatched rows being dropped.
- Writing a division as a plain join.
- Forgetting that projection removes duplicates in algebra.

## 7. Practice
1. |R| = 50 and |S| = 20. What is the largest possible number of rows in R × S, and in the natural join of R and S?
2. An M:N relationship between STUDENT and COURSE: how many tables does the ER diagram map to?

<details markdown="1"><summary>Answers</summary>

1. R × S always has **1000** rows. The natural join has at most 1000 rows too (if every pair matches); it is usually much smaller.
2. **3** tables: STUDENT, COURSE and one table for the relationship (key = student key + course key).
</details>
