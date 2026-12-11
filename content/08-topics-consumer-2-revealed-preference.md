---
title: Topics in consumer theory 2: Revealed preference
slug: 08-topics-consumer-2-revealed-preference
group: Topics in consumer theory
order: 8
lecture: Lecture 08 (slides and handout); Jehle and Reny Ch. 2.3
summary: Revealed preference from observed choices, WARP, SARP and GARP, and Afriat's theorem, which links finite choice data to utility maximization.
sources: Lecture 08 slides (Econ 6013 AU26). Worksheet 4 (Problems 1 to 3, solution file) and Midterm 1, Problem 2 (30 points, with solutions) are placed here. Worksheet 4, Problem 1 has no written solution in the file, so its answer is generated and marked. The intransitive-cycle example from the slides has a generated solution.
---

## 1. Simple explanation

Preferences cannot be seen directly. **Choices can.** Revealed preference theory starts with what a consumer actually bought.

- If the consumer buys $x_0$ when $x_1$ was also affordable, then $x_0$ is **directly revealed preferred** to $x_1$. Write $x_0 R x_1$.
- Formally, $x_0 R x_1$ means $p_0 \cdot x_1 \le p_0 \cdot x_0$ and $x_0$ was chosen at $p_0$.

The key question is: **which observed choices could come from a consistent set of preferences?** A consumer who buys $x_0$ when $x_1$ was affordable, and later buys $x_1$ when $x_0$ was affordable, has contradicted themselves.

Samuelson (1947) showed that the predictions of ordinary consumer theory about observable behavior can be derived from a few simple assumptions about observed choices, without starting from utility.

## 2. Why it matters

Revealed preference lets an economist test whether data are consistent with utility maximization without first estimating a utility function. This is the basis of many empirical tests in consumer demand.

## 3. Theorem or key result

:::theorem | Weak Axiom of Revealed Preference (WARP, Definition 2.1)
A consumer's choices satisfy WARP if for every distinct pair $x_0$ (chosen at $p_0$) and $x_1$ (chosen at $p_1$),
$$p_0 \cdot x_1 \le p_0 \cdot x_0 \quad \Rightarrow \quad p_1 \cdot x_0 > p_1 \cdot x_1.$$
In words: if $x_0$ is revealed preferred to $x_1$, then $x_1$ is never revealed preferred to $x_0$.
:::

:::theorem | Strong Axiom of Revealed Preference (SARP)
If $x_0 R x_1$, $x_1 R x_2$, $\dots$, $x_{k-1} R x_k$, then $x_k$ is not revealed preferred to $x_0$. SARP rules out every cycle of revealed preference, including cycles with three or more bundles. SARP guarantees a complete and transitive preference relation that rationalizes the data.
:::

:::theorem | Generalized Axiom of Revealed Preference (GARP) and Afriat's theorem
A finite set of observed prices and quantities satisfies GARP **if and only if** there is a continuous, increasing and concave utility function that rationalizes the data. Testing GARP is the same as testing utility maximization. GARP is the version used in most empirical work because data sets are finite.
:::

:::theorem | Properties implied by WARP and budget balancedness
Suppose the choice function satisfies WARP and budget balancedness $p \cdot x(p, y) = y$. Then:
1. the demand is homogeneous of degree zero, $x(tp, ty) = x(p, y)$, because scaling prices and income does not change the budget set;
2. the Slutsky matrix is negative semidefinite;
3. with two goods, the Slutsky matrix is symmetric.

With more than two goods, WARP and budget balancedness do **not** imply symmetry or the absence of intransitive cycles. Those need SARP or the full utility-maximization hypothesis.
:::

## 4. Assumptions

:::assumption | Budget balancedness
Every observed choice spends all income: $p \cdot x = y$. Without this, the revealed-preference argument does not pin down a unique budget line.
:::

:::assumption | Strictly monotonic preferences (for the link to utility)
If utility maximization is to generate the observed choices, preferences must be strictly monotonic and convex. Then the chosen bundle is unique and exhausts the budget.
:::

:::assumption | Finite data (for GARP and Afriat)
With finitely many observations, preferences are only pinned down at the observed bundles. Many utility functions can explain the same data, and out-of-sample comparisons are not unique.
:::

## 5. Example

:::example | Example 1: Checking WARP for two observations (lecture example, also Worksheet 4, Problem 2)
Observed: $p_0 = (1, 3)$, $x_0 = (4, 2)$, $p_1 = (3, 5)$, $x_1 = (3, 1)$.
1. At $p_0$: $p_0 \cdot x_1 = 6 < 10 = p_0 \cdot x_0$. So $x_1$ was affordable when $x_0$ was chosen, and $x_0 R x_1$.
2. WARP requires $p_1 \cdot x_0 > p_1 \cdot x_1$. Check: $p_1 \cdot x_0 = 22 > 14 = p_1 \cdot x_1$.
So WARP holds.
:::

:::example | Example 2: A WARP violation (lecture example, generated solution)
Observed: $p_0 = (1, 2)$, $x_0 = (1, 2)$, $p_1 = (2, 1)$, $x_1 = (2, 1)$.

---solution (generated, please check)---
1. At $p_0$: $p_0 \cdot x_1 = 4 \le 5 = p_0 \cdot x_0$. So $x_0 R x_1$.
2. WARP requires $p_1 \cdot x_0 > p_1 \cdot x_1$. But $p_1 \cdot x_0 = 4$ and $p_1 \cdot x_1 = 5$. The inequality $4 > 5$ fails.
**WARP is violated.** The consumer chose $x_1$ at $p_1$ while $x_0$ was affordable, and chose $x_0$ at $p_0$ while $x_1$ was affordable.
:::

:::example | Example 3: WARP holds but SARP fails (lecture example, generated solution)
Three observations, all with the same wealth \$16:
- $p_A = (1, 2, 1)$, $x_A = (2, 4, 6)$
- $p_B = (2, 1, 1)$, $x_B = (4, 6, 2)$
- $p_C = (1, 1, 2)$, $x_C = (6, 2, 4)$

---solution (generated, please check)---
Check which bundles were affordable at which prices (cost is $p \cdot x$, compared with \$16):
- $p_A \cdot x_B = 18 > 16$: not affordable, so no $A R B$.
- $p_B \cdot x_A = 14 \le 16$: $x_A$ was affordable at $p_B$, so $B R A$.
- $p_B \cdot x_C = 18 > 16$: no $B R C$.
- $p_C \cdot x_B = 14 \le 16$: $C R B$.
- $p_C \cdot x_A = 18 > 16$: no $C R A$.
- $p_A \cdot x_C = 14 \le 16$: $A R C$.

No pair is revealed preferred in both directions, so **WARP holds**. But the three relations form the cycle $A R C$, $C R B$, $B R A$. This violates **SARP**, so the data cannot come from transitive preferences.
:::

:::example | Example 4: Why out-of-sample comparisons are not unique (lecture example)
A consumer buys $x = (1, 1)$ at prices $p = (2, 1)$ with income $3$. The slides give $v(x) = x_1 (x_2 + 1)$, which rationalizes this choice: at $(1,1)$ the MRS is $(x_2+1)/x_1 = 2 = p_1/p_2$. The slides say a second utility function also rationalizes the single observation, and that the two are not monotonic transforms of each other, so they can rank unobserved bundles differently. (The formula for that second function is not legible in the provided file.) Finite data cannot settle every out-of-sample comparison.
:::

## 6. Worksheet practice

:::ws | Worksheet 4, Problem 1: Constructing utility from an expenditure function
If a function $E : \mathbb{R}^n_{++} \times \mathbb{R}_+ \to \mathbb{R}_+$ satisfies the seven properties of an expenditure function, then the utility function constructed from $E$ is increasing, unbounded above, and quasiconcave.

Is this statement true?

---solution (generated, please check)---
**True.** This is Theorem 2.1 of the lecture: if $E$ has the expenditure-function properties in Theorem 1.7, the derived function $u(x) = \max\{\bar{u} \ge 0 : x \in A(\bar{u})\}$ is increasing, unbounded above and quasiconcave. The worksheet file gives no written solution for this problem.
:::

:::ws | Worksheet 4, Problem 2: WARP check
The consumer buys bundle $x_i$ at prices $p_i$, $i = 0, 1$. State whether these choices satisfy WARP.
$p_0 = (1, 3)$, $x_0 = (4, 2)$; $p_1 = (3, 5)$, $x_1 = (3, 1)$.

---solution---
Under $p_0$, $x_1$ was affordable, so $x_0$ is revealed preferred to $x_1$: $p_0 \cdot x_1 = 6 < 10 = p_0 \cdot x_0$.
Under $p_1$, $x_0$ was not affordable: $p_1 \cdot x_0 = 22 > p_1 \cdot x_1 = 14$.
So these choices satisfy WARP ($p_1 \cdot x_1 \le p_0 \cdot x_0 \Rightarrow p_1 \cdot x_0 > p_1 \cdot x_1$).
:::

:::ws | Worksheet 4, Problem 3: A two-good demand system
Consider the demand system $x_1(p, y) = \dfrac{\alpha y}{p_1}$ and $x_2(p, y) = \dfrac{(1-\alpha) y}{p_2}$, where $0 < \alpha < 1$.
(a) Show that the demand system satisfies budget balancedness.
(b) Calculate the off-diagonal elements of the Slutsky matrix, $s_{12}$ and $s_{21}$. Is the Slutsky matrix symmetric?
(c) Based on the integrability theorem, what else must be verified before we can conclude that this demand system is generated by utility maximization?

---solution---
(a) $p_1 x_1 + p_2 x_2 = \alpha y + (1-\alpha) y = y$.
(b) The Slutsky term is $s_{ij} = \dfrac{\partial x_i}{\partial p_j} + x_j \dfrac{\partial x_i}{\partial y}$. Since $\partial x_1 / \partial p_2 = 0$ and $\partial x_1 / \partial y = \alpha / p_1$,
$$s_{12} = x_2 \cdot \frac{\alpha}{p_1} = \frac{(1-\alpha) y}{p_2} \cdot \frac{\alpha}{p_1} = \frac{\alpha(1-\alpha) y}{p_1 p_2}.$$
Similarly $s_{21} = \dfrac{\alpha(1-\alpha) y}{p_1 p_2}$. So $s_{12} = s_{21}$ and the Slutsky matrix is symmetric.
(c) We must also verify that the Slutsky matrix is **negative semidefinite**. Together with budget balancedness and symmetry, this gives the conditions required by the integrability theorem.
:::

## 7. Midterm practice

:::mid | Midterm 1, Problem 2 (30 points): Revealed preference and WARP
A consumer chooses bundles of three goods, $x = (x_1, x_2, x_3)$. In observation $t$ the consumer faces prices $p^t$ and chooses bundle $x^t$, for $t = 1, 2, 3$.

| Observation | Prices $p^t$ | Chosen bundle $x^t$ |
|---|---|---|
| 1 | $(2, 1, 3)$ | $(2, 1, 1)$ |
| 2 | $(3, 2, 1)$ | $(1, 2, 1)$ |
| 3 | $(1, 3, 2)$ | $(1, 1, 2)$ |

Assume that in each observation the consumer spends all income on the chosen bundle.

(a) (5 points) Compute the consumer's income in each observation.
(b) (15 points) Do these choices satisfy the Weak Axiom of Revealed Preference (WARP)? Explain carefully.
(c) (10 points) State the revealed-preference relationships implied by the observations. Are these relationships consistent with transitive preferences? Explain.

---solution---
**(a)** $y_1 = p^1 \cdot x^1 = 4 + 1 + 3 = 8$; $y_2 = p^2 \cdot x^2 = 3 + 4 + 1 = 8$; $y_3 = p^3 \cdot x^3 = 1 + 3 + 4 = 8$. So $y_1 = y_2 = y_3 = 8$.

**(b)** Yes, the observations satisfy WARP. Compare observations pairwise.
- Observations 1 and 2: $p^1 \cdot x^2 = 7 < 8 = p^1 \cdot x^1$, so $x^2$ was affordable when $x^1$ was chosen. WARP requires $p^2 \cdot x^1 > p^2 \cdot x^2$. Indeed $p^2 \cdot x^1 = 9 > 8$.
- Observations 2 and 3: $p^2 \cdot x^3 = 7 < 8 = p^2 \cdot x^2$. WARP requires $p^3 \cdot x^2 > p^3 \cdot x^3$. Indeed $p^3 \cdot x^2 = 9 > 8$.
- Observations 3 and 1: $p^3 \cdot x^1 = 7 < 8 = p^3 \cdot x^3$. WARP requires $p^1 \cdot x^3 > p^1 \cdot x^1$. Indeed $p^1 \cdot x^3 = 9 > 8$.
No two-observation reversal occurs, so WARP holds.

**(c)** The observations imply $x^1 \succ^R x^2$ (since $x^2$ was affordable when $x^1$ was chosen), $x^2 \succ^R x^3$, and $x^3 \succ^R x^1$. This gives the cycle $x^1 \succ^R x^2 \succ^R x^3 \succ^R x^1$. If preferences were transitive, $x^1 \succ x^2$ and $x^2 \succ x^3$ would imply $x^1 \succ x^3$. But the third observation implies $x^3 \succ x^1$. So the revealed-preference relations are **not** consistent with transitive preferences. The cycle violates SARP even though WARP holds.
:::

## 8. Assignment / problem-set practice

:::ps | Problem Set 2, Problem 2: Three observations, a cycle and WARP
A consumer chooses bundle $x_i$ at prices $p_i$, $i = 1, 2, 3$:
$p_1 = (1, 1, 2)$, $x_1 = (5, 19, 9)$; $\quad p_2 = (1, 1, 1)$, $x_2 = (12, 12, 12)$; $\quad p_3 = (1, 2, 1)$, $x_3 = (27, 11, 1)$.

(a) For each observation $i$, calculate $p_i \cdot x_i$ and $p_i \cdot x_j$ for $j \ne i$. Determine which of the other observed bundles were affordable at prices $p_i$.
(b) Identify all direct revealed preference relations among $x_1, x_2, x_3$.
(c) Do these choices satisfy WARP? Explain.
(d) Are the revealed preference relations consistent with transitivity? If not, identify the revealed preference cycle.
(e) Explain why satisfying WARP is not sufficient, with three or more observations, to guarantee rationalization by a transitive preference relation.

---solution---
**(a)** Observation 1: $p_1 \cdot x_1 = 5 + 19 + 18 = 42$. $p_1 \cdot x_2 = 48 > 42$, so $x_2$ was not affordable. $p_1 \cdot x_3 = 40 < 42$, so $x_3$ was affordable.
Observation 2: $p_2 \cdot x_2 = 36$. $p_2 \cdot x_1 = 33 < 36$, so $x_1$ was affordable. $p_2 \cdot x_3 = 39 > 36$, so $x_3$ was not affordable.
Observation 3: $p_3 \cdot x_3 = 50$. $p_3 \cdot x_1 = 52 > 50$, so $x_1$ was not affordable. $p_3 \cdot x_2 = 48 < 50$, so $x_2$ was affordable.

**(b)** Because $x_1$ was chosen when $x_3$ was affordable, $x_1 R x_3$. Because $x_2$ was chosen when $x_1$ was affordable, $x_2 R x_1$. Because $x_3$ was chosen when $x_2$ was affordable, $x_3 R x_2$.

**(c)** Yes, the data satisfy WARP. For the pair $(x_1, x_3)$, $x_3$ was affordable at $p_1$, but $p_3 \cdot x_1 = 52 > 50 = p_3 \cdot x_3$, so there is no reversal. The same check holds for the other pairs: $p_1 \cdot x_2 > p_1 \cdot x_1$, and $p_2 \cdot x_3 > p_2 \cdot x_2$ and $p_3 \cdot x_2 < p_3 \cdot x_3$ are not reversals of each other.

**(d)** The relations form the cycle $x_1 R x_3$, $x_3 R x_2$, $x_2 R x_1$. Under local nonsatiation, these imply strict revealed preference, $x_1 \succ x_3 \succ x_2 \succ x_1$. Transitive preferences cannot generate this, so the relations are **not** transitive.

**(e)** WARP rules out only two-observation reversals. Here no pair of bundles reverses, yet three observations form a cycle. WARP does not rule out longer cycles. SARP, or GARP under the usual nonsatiation assumptions, is needed to rule them out.
:::

## 9. Quick review

- $x_0 R x_1$ if $x_1$ was affordable when $x_0$ was chosen: $p_0 \cdot x_1 \le p_0 \cdot x_0$.
- **WARP** rules out two-bundle reversals. **SARP** rules out all cycles. **GARP** is the finite-data version.
- Afriat: GARP holds $\iff$ a concave, increasing utility rationalizes the data.
- WARP and budget balancedness give homogeneity, negative semidefinite Slutsky, and (two goods) symmetry.
- **Common mistake:** concluding that WARP is enough to guarantee transitive preferences. With three or more goods, a cycle can pass WARP and still fail SARP.
