# Score, normalisation and qualifying marks

**Source:** section 8 of the [official brochure](https://gate2027ib.iitm.ac.in/GATE2027-IB.pdf). The brochure gives the formulas; the numbers in the worked example are **made up** to show how the formula behaves.

## Marks, normalised marks, score
- For a paper held in **one** session, your actual marks are used.
- For a paper held in **several sessions** (like CS), raw marks are converted to **normalised marks**. The method assumes candidates in each session have the same distribution of ability, which the brochure says is reasonable because the numbers are large and sessions are assigned randomly.
- The normalised mark for a candidate in session *i* is:

  `M̂ = ((M̄t_g − Mq_g) / (M̄t_i − Mq_i)) × (M_ij − Mq_i) + Mq_g`

  where M̄t is the average marks of the **top 0.1%** of candidates (overall for the g terms, within the session for the i terms), and Mq is the **mean plus standard deviation** of marks (overall for g, within the session for i).

## GATE score
`GATE score = Sq + (St − Sq) × (M − Mq) / (M̄t − Mq)`

- M: your marks (normalised if the paper has several sessions)
- Mq: qualifying marks for the General category in that paper
- M̄t: mean marks of the **top 0.1% or top 10 candidates, whichever is more**
- Sq = **350** (the score at the General qualifying mark) and St = **900** (the score at M̄t)

**Made-up example:** if Mq = 30, M̄t = 90 and your normalised mark M = 60, the score is 350 + 550 × (60 − 30) / (90 − 30) = **625**. Real values of Mq and M̄t are only known after the exam.

## Qualifying marks
- **General:** `max(25, min(40, μ + σ))`, where μ and σ are the mean and standard deviation of marks of all candidates who appeared in the paper. So it can never be below 25 or above 40.
- **OBC-NCL / EWS:** 9/10 of the General qualifying marks.
- **SC / ST / PwD:** 2/3 of the General qualifying marks.

**Last year, officially.** The [GATE 2026 cut-off page](https://gate2026.iitg.ac.in/cut-off.html) lists for the CS paper: **259,922 candidates registered and 211,020 appeared**, with qualifying marks of **30 (General), 27 (OBC-NCL/EWS) and 20 (SC/ST/PwD)**. These fit the ratios above (27 = 0.9 × 30 and 20 = 2/3 × 30). Where the formula gave less than 25, the General cut-off was 25 (for example 25 for Aerospace and Chemical), which shows the lower limit at work. Remember that the marks are decided after each exam.

## Results and scorecards
- Results: **19 March 2027** (liable to change), announced on the GATE website; qualified candidates download scorecards.
- After the free download period, a scorecard costs **₹500 per paper**. From **1 January 2028**, scorecards will no longer be issued for GATE 2027.
- A GATE 2027 scorecard is **valid for three years** from the result date. No hard copies are issued.

## What this means for you
- The cutoff moves with how hard the paper was, within 25 to 40 marks. Do not rely on a fixed number.
- Qualifying is not the same as being admitted. See [After GATE](after-gate.html).
