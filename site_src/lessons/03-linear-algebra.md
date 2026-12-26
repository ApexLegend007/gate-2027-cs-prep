<!-- short: Linear algebra -->
<!-- subject: Engineering Mathematics -->
<!-- subjectslug: maths -->
<!-- weight: about 2.9 marks per paper, in all 8 past papers -->
# Linear algebra: rank, determinant, eigenvalues, linear systems

**Why it matters:** linear algebra appeared in all 8 papers from 2022 to 2026. The syllabus lists matrices, determinants, systems of linear equations, eigenvalues and eigenvectors, and LU decomposition.

## 1. Facts that answer most questions
For an n × n matrix A:
- **det(A) = product of eigenvalues**, and **trace(A) = sum of eigenvalues**.
- det(kA) = kⁿ det(A).
- A is invertible ⇔ det(A) ≠ 0 ⇔ rank(A) = n ⇔ 0 is **not** an eigenvalue.
- Eigenvalues of Aᵏ are the kth powers of A's eigenvalues; eigenvalues of A⁻¹ are the reciprocals.
- det(AB) = det(A) det(B) and det(Aᵀ) = det(A).

## 2. Rank
Rank = number of linearly independent rows (equal to the number of independent columns). Row-reduce and count nonzero rows.

**Example.** For [[1,2,3],[4,5,6],[7,8,9]], row 3 = 2 × row 2 − row 1, so rank = **2** and det = 0. Check: I computed this with a script.

## 3. Systems Ax = b
- If rank(A) = rank([A | b]) = n: **unique** solution.
- If rank(A) = rank([A | b]) < n: **infinitely many** solutions.
- If rank(A) < rank([A | b]): **no** solution.

**Example.** x + y = 2 and 2x + 2y = 5: rank(A) = 1 but rank([A | b]) = 2, so no solution.

## 4. Eigenvalues of a 2 × 2 matrix
Solve λ² − (trace) λ + (det) = 0.
**Example.** A = [[2,1],[1,2]]: trace 4, det 3, so λ = 3 and 1. Then A³ has eigenvalues 27 and 1.

## 5. LU decomposition in one line
Write A = LU with L lower triangular (1s on the diagonal) and U upper triangular. To solve Ax = b: solve Ly = b by forward substitution, then Ux = y by back substitution.

## 6. Traps
- Singular matrix does **not** mean "no solution"; it means the system has no unique solution.
- The product-of-eigenvalues shortcut works for any square matrix, even when the eigenvalues are complex or repeated.
- For triangular matrices the eigenvalues are the diagonal entries.

## 7. Practice
1. Eigenvalues of [[4,1],[2,3]]?
2. A is 3 × 3 with det(A) = 5. What is det(3A)?
3. Rank of [[1,2,3],[2,4,6],[1,0,1]]?

<details markdown="1"><summary>Answers</summary>

1. Trace 7, det 10, so **5 and 2**.
2. 3³ × 5 = **135**.
3. Row 2 = 2 × row 1, and row 3 is not a multiple of row 1, so rank **2**.
</details>
