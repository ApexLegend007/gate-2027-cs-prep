<!-- subject: Programming & Data Structures -->
<!-- weight: about 5 marks per paper (past papers 2022–2026) -->
# Lesson 1: C pointers and "what is the output?" questions

**Why it matters:** C output-tracing questions appeared in all 8 papers from 2022 to 2026, about 5 marks a paper on average. You can learn them without memorising anything, because they all use the same few ideas.

## 1. The memory picture (the only model you need)
Think of memory as a long row of numbered boxes (addresses). A variable is a name for a box. A **pointer** is a box that holds another box's address.

- `&x` means "the address of x".
- `*p` means "the thing p points to".
- `int *p = &x;` makes `p` hold x's address, so `*p` and `x` are the same box.

## 2. Pointer arithmetic moves in whole elements
`p + 1` moves forward by one **element**, not one byte. For an `int *`, that is `sizeof(int)` bytes (usually 4). That is why `a[i]` is the same as `*(a + i)`.

## 3. Worked example
```c
int a[5] = {10, 20, 30, 40, 50};
int *p = a;                    // p points to a[0]
printf("%d\n", *(p + 2));      // 30
p++;                           // p now points to a[1]
printf("%d\n", *p);            // 20
printf("%d\n", p[2]);          // p[2] is a[1+2] = a[3] = 40
printf("%d\n", (int)(&a[4] - p));  // distance in elements: 4 - 1 = 3
```
Output: `30`, `20`, `40`, `3`. (I compiled and ran this to check.)

## 4. Swapping pointers is not swapping values
```c
int x = 5, y = 7;
int *px = &x, *py = &y;
int *t = px; px = py; py = t;     // only the pointers swap
// x is still 5, y is still 7, but *px is 7 and *py is 5
```
Output of `printf("%d %d %d %d", x, y, *px, *py)` is `5 7 7 5`.

## 5. Recursion: trace with a table
```c
int f(int n) { if (n <= 1) return 1; return n * f(n-1) + f(n-2); }
```
Fill from the bottom: f(0)=1, f(1)=1, f(2)=2·1+1=3, f(3)=3·3+1=10, f(4)=4·10+3=**43**.

## 6. `sizeof` and arrays
For `int b[3]`, `sizeof(b)` is 12 and `sizeof(b)/sizeof(b[0])` is 3 on a machine with 4-byte ints. Inside a function, an array parameter is really a pointer, so `sizeof` gives the pointer size instead.

## 7. Traps that cost marks
- Reading `p[2]` as `a[2]` when `p` was moved earlier.
- Forgetting that `static` variables keep their value between calls.
- Order of evaluation: in `printf("%d %d", g(), g())` the order of the two calls is **unspecified** in C, so a well-posed question will not depend on it.
- Integer division truncates (`7/2` is 3) and `%` takes the sign of the dividend.
- Undefined behaviour (reading past an array, using a freed pointer): if the question says "undefined", that is the answer.

## 8. Practice (answers below; try first)
1. After `int a[4]={2,4,6,8}; int *p=a+1; p++;`, what is `*p + p[-1]`?
2. For `int x=3; int *p=&x; *p = *p * 2 + 1;` what is `x`?
3. What does `f(5)` return if `int f(int n){ if(n==0) return 0; return n + f(n-1); }`?
4. With 4-byte `int`, if `p` holds address 1000 and is `int *`, what does `p+3` hold?

<details><summary>Answers</summary>

1. `p` points to a[1], then a[2]. `*p` = 6, `p[-1]` = a[1] = 4, so **10**.
2. `*p*2+1` = 7, so **x = 7**.
3. 5+4+3+2+1+0 = **15**.
4. 1000 + 3×4 = **1012**.
</details>

## 9. Next
Do 10 previous-year C-output questions from the official papers, writing the memory picture for each. Then move on to [Lesson 2](02-ipv4-cidr.html).
