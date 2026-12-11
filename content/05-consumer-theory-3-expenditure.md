---
title: Consumer theory 3: Expenditure minimization and duality
slug: 05-consumer-theory-3-expenditure
group: Consumer theory
order: 5
lecture: Lecture 05 (slides and handout); Jehle and Reny Ch. 1.4
summary: The expenditure function, Hicksian demand, Shephard's lemma, the link between indirect utility and expenditure, and the duality between Marshallian and Hicksian demand.
sources: Lecture 05 slides and handout (Econ 6013 AU26). Midterm 1, Problem 1 (full) and Worksheet 2, Problem 2 (properties table) and Problem 1(d) are placed here. Problem Set 1, Problem 3 (Cobb-Douglas duality) is placed here. The slide practice problem has a generated solution.
---

## 1. Simple explanation

Utility maximization asks: **given income, what is the highest utility?** Expenditure minimization asks the reverse: **given a target utility level, what is the smallest income that reaches it?**

- The **expenditure function** $e(p, \bar{u})$ is the cheapest cost of reaching utility $\bar{u}$ at prices $p$:
$$e(p, \bar{u}) = \min_{x} \ p \cdot x \quad \text{subject to} \quad u(x) \ge \bar{u}.$$
- The **Hicksian (compensated) demand** $x^h(p, \bar{u})$ is the bundle that solves this cost-minimization problem. It holds utility fixed.
- The **Marshallian demand** $x(p, y)$ holds income fixed. The two demands answer different questions, and the difference between them is the income effect (see the next pages).

Think of an isoexpenditure line $p_1 x_1 + p_2 x_2 = e$. The cheapest line that still touches the indifference curve $\bar{u}$ gives $e(p, \bar{u})$, and the touching point is the Hicksian bundle.

## 2. Why it matters

Duality lets us solve **one** problem and recover the other. Once we have $v(p, y)$, we can get $e(p, \bar{u})$, and once we have $e$, Shephard's lemma gives Hicksian demand directly. Estimation and welfare analysis (for example, measuring how much income compensates a price rise) use the expenditure function.

## 3. Theorem or key result

:::theorem | Properties of the expenditure function (Theorem 1.7)
If $u$ is continuous and strictly increasing, $e(p, \bar{u})$ satisfies:
1. $e = 0$ at the lowest utility level in the range of $u$.
2. $e$ is continuous on its domain $\mathbb{R}^n_{++} \times U$.
3. For all $p \gg 0$, $e$ is strictly increasing and unbounded above in $\bar{u}$.
4. $e$ is increasing in $p$.
5. $e$ is homogeneous of degree 1 in $p$.
6. $e$ is concave in $p$.

If $u$ is strictly concave in addition, Shephard's lemma holds:
7. $\displaystyle \frac{\partial e(p, \bar{u})}{\partial p_i} = x^h_i(p, \bar{u})$, for $p \gg 0$ and $i = 1, \dots, n$.
:::

:::theorem | Relation between $v$ and $e$ (Theorem 1.8)
For continuous, strictly increasing $u$, and for all $p \gg 0$, $y \ge 0$, $\bar{u}$ in the range of $u$:
$$e(p, v(p, y)) = y \qquad \text{and} \qquad v(p, e(p, \bar{u})) = \bar{u}.$$
So we do not need to solve two separate constrained problems.
:::

:::theorem | Duality between Marshallian and Hicksian demand (Theorem 1.9)
For $p \gg 0$, $y \ge 0$, $\bar{u}$ in the range of $u$:
$$x_i(p, y) = x^h_i\big(p, v(p, y)\big) \qquad \text{and} \qquad x^h_i(p, \bar{u}) = x_i\big(p, e(p, \bar{u})\big).$$
If $x^*$ solves utility maximization at $(p, y)$, it solves expenditure minimization at $(p, \bar{u})$ with $\bar{u} = u(x^*)$, and conversely.
:::

:::theorem | Roy's identity and Shephard's lemma (recovering demand)
- **Roy's identity** (from $v$): $x_i(p, y) = -\dfrac{\partial v / \partial p_i}{\partial v / \partial y}$.
- **Shephard's lemma** (from $e$): $x^h_i(p, \bar{u}) = \dfrac{\partial e(p, \bar{u})}{\partial p_i}$.
:::

## 4. Assumptions

:::assumption | Strictly increasing utility
Ensures that the cost-minimizing bundle meets the utility target exactly, so the constraint $u(x) \ge \bar{u}$ binds. It also makes $e$ strictly increasing in $\bar{u}$, so the two functions can be inverted.
:::

:::assumption | Strict positivity of prices
Keeps the expenditure function continuous and differentiable in the interior of the price space. Shephard's lemma is stated for $p \gg 0$.
:::

:::assumption | Strict concavity (for Shephard's lemma)
Strict concavity makes the Hicksian demand a single bundle, so the expenditure function is differentiable. Without it, the derivative may not exist.
:::

## 5. Example

:::example | Example 1: CES expenditure function and Hicksian demand (lecture)
For the CES form $u = (x_1^{\rho} + x_2^{\rho})^{1/\rho}$, the Hicksian demands satisfy
$$x^h_i(p, \bar{u}) = \bar{u} \left(p_1^{r} + p_2^{r}\right)^{(1/r) - 1} p_i^{\,r - 1}, \quad i = 1, 2,$$
and the matching Marshallian demands are $x_i(p, y) = \dfrac{y\, p_i^{\,r-1}}{p_1^{r} + p_2^{r}}$. Check: Shephard's lemma applied to $e(p, \bar{u}) = \bar{u}\,(p_1^r + p_2^r)^{1/r}$ gives $\partial e / \partial p_i = \bar{u}(p_1^r + p_2^r)^{1/r - 1} p_i^{r-1}$, the same as $x^h_i$.
:::

:::example | Example 2: Why expenditure is concave in prices (lecture argument)
If a price vector is an average of two others, $p'' = t p + (1-t) p'$, the consumer can buy the same bundle that was optimal at $p$ or $p'$. The cost of that bundle at $p''$ is the average of its cost at $p$ and at $p'$. Minimum expenditure cannot be larger than this average, so $e(p'', \bar{u}) \le t e(p, \bar{u}) + (1-t) e(p', \bar{u})$.
:::


:::example | Example 3: Slide practice problem, expenditure minimization with $u = x_1^{1/2} x_2^{1/2}$ (lecture 05)
A consumer has utility $u(x_1, x_2) = x_1^{1/2} x_2^{1/2}$. Given prices $p \gg 0$ and target utility $\bar{u} > 0$:
1. Set up the expenditure-minimization problem.
2. Find the Hicksian demands $x^h_1(p, \bar{u})$ and $x^h_2(p, \bar{u})$.
3. Derive the expenditure function $e(p, \bar{u})$.
4. Verify Shephard's lemma for Good 1.

---solution (generated, please check)---
1. $\min_{x_1, x_2 \ge 0} p_1 x_1 + p_2 x_2$ subject to $x_1^{1/2} x_2^{1/2} \ge \bar{u}$.
2. The tangency condition is $\dfrac{x_2}{x_1} = \dfrac{p_1}{p_2}$, so $x_2 = \dfrac{p_1}{p_2} x_1$. Substituting into the constraint: $x_1 \sqrt{p_1/p_2} = \bar{u}$, which gives $x^h_1 = \bar{u}\sqrt{p_2/p_1}$. Then $x^h_2 = \dfrac{p_1}{p_2} x^h_1 = \bar{u}\sqrt{p_1/p_2}$.
3. $e = p_1 x^h_1 + p_2 x^h_2 = \bar{u}\sqrt{p_1 p_2} + \bar{u}\sqrt{p_1 p_2} = 2\bar{u}\sqrt{p_1 p_2}$.
4. $\dfrac{\partial e}{\partial p_1} = 2\bar{u} \cdot \dfrac{1}{2}\sqrt{p_2/p_1} = \bar{u}\sqrt{p_2/p_1} = x^h_1$. Shephard's lemma holds.
:::

## 6. Worksheet practice

:::ws | Worksheet 2, Problem 1(d): Shephard's lemma for Cobb-Douglas
Suppose the expenditure function is $e(p, \bar{u}) = \dfrac{\bar{u}\, p_1^{\alpha} p_2^{1-\alpha}}{\alpha^{\alpha}(1-\alpha)^{1-\alpha}}$. Use Shephard's lemma to recover $x^h_1(p, \bar{u})$.

---solution---
By Shephard's lemma, $x^h_1(p, \bar{u}) = \dfrac{\partial e}{\partial p_1}$. Differentiating,
$$x^h_1(p, \bar{u}) = \frac{\alpha \bar{u}\, p_1^{\alpha-1} p_2^{1-\alpha}}{\alpha^{\alpha}(1-\alpha)^{1-\alpha}} = \bar{u} \left(\frac{\alpha\, p_2}{(1-\alpha)\, p_1}\right)^{1-\alpha}.$$
:::

:::ws | Worksheet 2, Problem 2: Properties of $v$ and $e$
Assume $u(x)$ is continuous and strictly increasing on $\mathbb{R}^n_+$. Choose the properties that correspond to the indirect utility function and to the expenditure function. Some properties may be used more than once, and some may not be used.

1. Homogeneous of degree zero in $(p, y)$
2. Homogeneous of degree one in $p$
3. Continuous on its domain
4. Concave in $p$
5. Increasing in $p$
6. Quasiconvex in $(p, y)$
7. Nonincreasing in $p$
8. Strictly increasing in $y$
9. For every $p \gg 0$, strictly increasing and unbounded above in $u$

---solution---
| Function | Properties |
|---|---|
| Indirect utility function $v(p, y)$ | 1, 3, 6, 7, 8 |
| Expenditure function $e(p, u)$ | 2, 3, 4, 5, 9 |
:::

:::mid | Midterm 1, Problem 1: Cobb-Douglas utility, Hicksian demand and expenditure (60 points)
Consider the Cobb-Douglas utility function $u(x_1, x_2) = x_1^{\alpha} x_2^{1-\alpha}$, $0 < \alpha < 1$, with $p \gg 0$ and target utility level $\bar{u} > 0$.

(a) (10 points) Does this utility function represent convex preferences? Briefly justify your answer.
(b) (20 points) Derive the Hicksian demands $h_1(p, \bar{u})$ and $h_2(p, \bar{u})$.
(c) (20 points) Using your Hicksian demands from part (b), derive the expenditure function $e(p, \bar{u})$.
(d) (10 points) Using your expenditure function from part (c), apply Shephard's lemma to recover the Hicksian demand for Good 1. Verify that it agrees with your answer in part (b).

---solution---
**(a)** Yes. For $0 < \alpha < 1$ the Cobb-Douglas utility is quasiconcave (strictly quasiconcave on $\mathbb{R}^2_{++}$). Its upper contour sets are convex, so the preferences are convex. Equivalently, if $u(x) \ge \bar{u}$ and $u(z) \ge \bar{u}$, then $u(tx + (1-t)z) \ge \bar{u}$ for all $t \in [0,1]$.

**(b)** The expenditure-minimization problem is $\min_{x_1, x_2 \ge 0} p_1 x_1 + p_2 x_2$ subject to $x_1^{\alpha} x_2^{1-\alpha} \ge \bar{u}$. Utility is strictly increasing, so the constraint binds. The Lagrangian is $\mathcal{L} = p_1 x_1 + p_2 x_2 + \lambda[\bar{u} - x_1^{\alpha} x_2^{1-\alpha}]$. The first-order conditions are
$$p_1 = \lambda \alpha x_1^{\alpha - 1} x_2^{1-\alpha}, \qquad p_2 = \lambda (1-\alpha) x_1^{\alpha} x_2^{-\alpha}.$$
Dividing gives $\dfrac{p_1}{p_2} = \dfrac{\alpha}{1-\alpha}\dfrac{x_2}{x_1}$, so $x_2 = \dfrac{1-\alpha}{\alpha}\dfrac{p_1}{p_2} x_1$. Substituting into $x_1^{\alpha} x_2^{1-\alpha} = \bar{u}$:
$$x_1 = \bar{u}\left(\frac{\alpha}{1-\alpha}\frac{p_2}{p_1}\right)^{1-\alpha}, \qquad \text{so} \qquad h_1(p, \bar{u}) = \bar{u}\left(\frac{\alpha}{1-\alpha}\right)^{1-\alpha}\left(\frac{p_2}{p_1}\right)^{1-\alpha}.$$
Similarly,
$$h_2(p, \bar{u}) = \bar{u}\left(\frac{1-\alpha}{\alpha}\right)^{\alpha}\left(\frac{p_1}{p_2}\right)^{\alpha}.$$

**(c)** The expenditure function is $e(p, \bar{u}) = p_1 h_1 + p_2 h_2$. Using the results above,
$$p_1 h_1 = \bar{u}\left(\frac{\alpha}{1-\alpha}\right)^{1-\alpha} p_1^{\alpha} p_2^{1-\alpha}, \qquad p_2 h_2 = \bar{u}\left(\frac{1-\alpha}{\alpha}\right)^{\alpha} p_1^{\alpha} p_2^{1-\alpha}.$$
Adding and simplifying,
$$e(p, \bar{u}) = \bar{u}\, p_1^{\alpha} p_2^{1-\alpha}\left[\left(\frac{\alpha}{1-\alpha}\right)^{1-\alpha} + \left(\frac{1-\alpha}{\alpha}\right)^{\alpha}\right] = \frac{\bar{u}\, p_1^{\alpha} p_2^{1-\alpha}}{\alpha^{\alpha}(1-\alpha)^{1-\alpha}}.$$

**(d)** By Shephard's lemma, $h_1(p, \bar{u}) = \dfrac{\partial e}{\partial p_1}$. With $e = \dfrac{\bar{u}\, p_1^{\alpha} p_2^{1-\alpha}}{\alpha^{\alpha}(1-\alpha)^{1-\alpha}}$,
$$\frac{\partial e}{\partial p_1} = \frac{\alpha \bar{u}\, p_1^{\alpha-1} p_2^{1-\alpha}}{\alpha^{\alpha}(1-\alpha)^{1-\alpha}} = \bar{u}\left(\frac{\alpha}{1-\alpha}\right)^{1-\alpha}\left(\frac{p_2}{p_1}\right)^{1-\alpha} = h_1(p, \bar{u}).$$
This agrees with part (b).
:::

:::ps | Problem Set 1, Problem 3: Cobb-Douglas demand, duality and Roy's identity
Consider $u(x_1, x_2) = x_1^{1/3} x_2^{2/3}$, where $x_1 > 0$ and $x_2 > 0$, with budget constraint $p_1 x_1 + p_2 x_2 \le y$, $p_1, p_2, y > 0$.

(a) Derive the Marshallian demand functions.
(b) Derive the indirect utility function.
(c) Use Roy's identity to recover the Marshallian demand for Good 1. Verify that it coincides with your demand from (a).
(d) Derive the expenditure function.
(e) Use Shephard's lemma to recover the Hicksian demand for Good 1.
(f) Verify the duality identity $e(p, v(p, y)) = y$.

---solution---
**(a)** The budget binds. The first-order conditions are $\tfrac{1}{3} x_1^{-2/3} x_2^{2/3} = \lambda p_1$ and $\tfrac{2}{3} x_1^{1/3} x_2^{-1/3} = \lambda p_2$. Their ratio gives $p_2 x_2 = 2 p_1 x_1$. With the budget, $p_1 x_1 + 2p_1 x_1 = y$, so
$$x_1(p, y) = \frac{y}{3 p_1}, \qquad x_2(p, y) = \frac{2y}{3 p_2}.$$

**(b)** Substituting into $u$:
$$v(p, y) = \left(\frac{y}{3p_1}\right)^{1/3}\left(\frac{2y}{3p_2}\right)^{2/3} = \frac{2^{2/3}}{3}\, \frac{y}{p_1^{1/3} p_2^{2/3}}.$$

**(c)** $v = \dfrac{2^{2/3}}{3}\, y\, p_1^{-1/3} p_2^{-2/3}$. So $\dfrac{\partial v}{\partial p_1} = -\dfrac{2^{2/3}}{9}\, y\, p_1^{-4/3} p_2^{-2/3}$ and $\dfrac{\partial v}{\partial y} = \dfrac{2^{2/3}}{3}\, p_1^{-1/3} p_2^{-2/3}$. Roy's identity gives
$$x_1 = -\frac{-\tfrac{2^{2/3}}{9} y\, p_1^{-4/3} p_2^{-2/3}}{\tfrac{2^{2/3}}{3} p_1^{-1/3} p_2^{-2/3}} = \frac{y}{3 p_1},$$
which matches part (a).

**(d)** Minimize $p_1 x_1 + p_2 x_2$ subject to $x_1^{1/3} x_2^{2/3} \ge u$. The tangency condition is $x_2 = \dfrac{2 p_1}{p_2} x_1$. Substituting into the constraint gives $x_1 \left(\dfrac{2p_1}{p_2}\right)^{2/3} = u$, so
$$h_1(p, u) = u\left(\frac{p_2}{2p_1}\right)^{2/3}, \qquad h_2(p, u) = \frac{2p_1}{p_2} h_1 = u\left(\frac{2p_1}{p_2}\right)^{1/3}.$$
Then $e(p, u) = p_1 h_1 + p_2 h_2 = u\left[p_1^{1/3} p_2^{2/3} 2^{-2/3} + p_1^{1/3} p_2^{2/3} 2^{1/3}\right] = \dfrac{3}{2^{2/3}}\, u\, p_1^{1/3} p_2^{2/3}$, because $2^{-2/3} + 2^{1/3} = 2^{-2/3}(1 + 2) = 3 \cdot 2^{-2/3}$.

**(e)** By Shephard's lemma, $x^h_1 = \dfrac{\partial e}{\partial p_1} = \dfrac{3}{2^{2/3}} \cdot \dfrac{1}{3}\, u\, p_1^{-2/3} p_2^{2/3} = u\, 2^{-2/3} p_1^{-2/3} p_2^{2/3}$. This equals $h_1 = u\left(\dfrac{p_2}{2p_1}\right)^{2/3}$ from part (d).

**(f)** From part (b), $v(p, y) = \dfrac{2^{2/3}}{3}\, y\, p_1^{-1/3} p_2^{-2/3}$. Substituting into $e$:
$$e(p, v(p, y)) = \frac{3}{2^{2/3}} \cdot \frac{2^{2/3}}{3}\, y\, p_1^{-1/3} p_2^{-2/3} \, p_1^{1/3} p_2^{2/3} = y.$$
:::

## 7. Quick review

- $e(p, \bar{u}) = \min p \cdot x$ s.t. $u(x) \ge \bar{u}$. It is homogeneous of degree 1 in $p$, concave in $p$, and increasing in $p$ and $\bar{u}$.
- **Shephard's lemma:** $x^h_i = \partial e / \partial p_i$.
- **Roy's identity:** $x_i = -(\partial v / \partial p_i)/(\partial v / \partial y)$.
- **Duality:** $e(p, v(p,y)) = y$ and $v(p, e(p, \bar{u})) = \bar{u}$. Also $x_i(p, y) = x^h_i(p, v(p,y))$.
- **Common mistake:** confusing the Marshallian bundle (income fixed) with the Hicksian bundle (utility fixed).
