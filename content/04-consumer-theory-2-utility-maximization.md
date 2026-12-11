---
title: Consumer theory 2: Utility maximization and Marshallian demand
slug: 04-consumer-theory-2-utility-maximization
group: Consumer theory
order: 4
lecture: Lecture 04 (slides and handout); Jehle and Reny Ch. 1.3 to 1.4
summary: The budget set, existence and uniqueness of the best affordable bundle, the Lagrangian first-order conditions, Marshallian demand, and the indirect utility function with Roy's identity.
sources: Lecture 04 slides and handout (Econ 6013 AU26). Worksheet 2, Problem 1 (parts a to c) and Problem Set 1, Problems 1 and 4 (solution file) are placed here. Midterm 1, Problem 1 (Hicksian demands and expenditure) is on the Consumer theory 3 page. The slide practice problem has a generated solution.
---

## 1. Simple explanation

Preferences alone do not decide what a consumer buys. The consumer also faces **prices** $p$ and **income** $y$. The consumer then chooses the most preferred bundle that is affordable.

- The **budget set** is $B = \{x \in \mathbb{R}^n_+ : p \cdot x \le y\}$. Here $p \cdot x = \sum_i p_i x_i$ is total spending.
- The consumer solves $\max_{x \in \mathbb{R}^n_+} u(x)$ subject to $p \cdot x \le y$.
- The solution $x^*$ is the **Marshallian demand**. It is written $x^* = x(p, y)$. It depends on prices and income.

Two things to check before solving: **does** a best bundle exist, and **is** it unique? Only then does it make sense to compute it.

## 2. Why it matters

Marshallian demand is the object that economists estimate and use in policy. Every comparative statics result in the course (how demand responds to a price or income change) starts here. The first-order conditions also give the rule that at an interior optimum the marginal rate of substitution equals the price ratio.

## 3. Theorem or key result

:::theorem | Existence of an optimal bundle (Weierstrass, applied to the budget set)
If the utility function is continuous and the budget set is non-empty and compact, a maximum exists. For $p \gg 0$ the budget set is closed and bounded, so it is compact, and it contains $0$.
:::

:::theorem | Uniqueness of the optimal bundle
If $u$ is strictly quasiconcave and the budget set is convex, the maximizer $x^*$ is unique. The proof sketch uses convexity of $B$: two maximizers would give a mixed bundle that is strictly better, which is impossible.
:::

:::theorem | The budget constraint binds (strict monotonicity)
If preferences are strictly monotonic and $y > 0$, the consumer spends all income: $p \cdot x^* = y$. Otherwise, some leftover money could buy more of a good and raise utility.
:::

:::theorem | Sufficiency of the first-order conditions (Theorem 1.4)
Suppose $u$ is continuous and quasiconcave on $\mathbb{R}^n_+$, and $(p, y) \gg 0$. If $u$ is differentiable at $x^*$ and $(x^*, \lambda^*) \gg 0$ solves
$$\frac{\partial u(x^*)}{\partial x_i} - \lambda^* p_i = 0, \quad i = 1, \dots, n, \qquad p \cdot x^* - y = 0,$$
then $x^*$ solves the consumer's problem.
:::

:::theorem | Differentiable demand (Theorem 1.5)
If $u$ is twice continuously differentiable, $\partial u(x^*) / \partial x_i > 0$ for some $i$, and the bordered Hessian has a non-zero determinant at $x^*$, then $x(p, y)$ is differentiable at $(p_0, y_0)$. This makes it meaningful to talk about slopes of demand curves.
:::

:::theorem | Tangency condition
At an interior optimum, the marginal rate of substitution equals the price ratio:
$$MRS_{jk} = \frac{\partial u / \partial x_j}{\partial u / \partial x_k} = \frac{p_j}{p_k}.$$
In a two-good picture, the indifference curve through $x^*$ is tangent to the budget line.
:::

:::theorem | Indirect utility function and Roy's identity (Theorem 1.6)
The indirect utility function is $v(p, y) = u(x(p, y))$, the best attainable utility at $(p, y)$. If $u$ is continuous and strictly increasing, then $v$ is:
1. continuous on $\mathbb{R}^n_{++} \times \mathbb{R}_+$;
2. homogeneous of degree zero in $(p, y)$;
3. strictly increasing in $y$;
4. decreasing in $p$;
5. quasiconvex in $(p, y)$.

**Roy's identity:** if $v$ is differentiable and $\partial v / \partial y \neq 0$, then
$$x_i(p, y) = -\frac{\partial v(p, y) / \partial p_i}{\partial v(p, y) / \partial y}.$$
:::

## 4. Assumptions

:::assumption | Strictly positive prices $p \gg 0$
This keeps the budget set bounded in every good. If some price is zero, the consumer can buy unlimited amounts of that good, and the maximum may not exist (see PS1, Problem 4(d)).
:::

:::assumption | Continuity of $u$
Needed for the Weierstrass theorem, which gives existence.
:::

:::assumption | Strict quasiconcavity
Needed for uniqueness of $x^*$. Convex, strictly monotonic preferences deliver it.
:::

:::assumption | Strictly positive, interior solution
The Lagrange first-order conditions in Theorem 1.4 need $x^* \gg 0$. Boundary solutions require the Kuhn-Tucker conditions instead.
:::

## 5. Example

:::example | Example 1: Utility maximization with $u = x_1 x_2$ (slides practice, worked out)
Let $u(x_1, x_2) = x_1 x_2$, $p_1 = 2$, $p_2 = 4$, and $y = 120$.

**Step 1: Lagrangian.** $\mathcal{L} = x_1 x_2 + \lambda (120 - 2x_1 - 4x_2)$.

**Step 2: First-order conditions.**
$$\frac{\partial \mathcal{L}}{\partial x_1} = x_2 - 2\lambda = 0, \qquad \frac{\partial \mathcal{L}}{\partial x_2} = x_1 - 4\lambda = 0, \qquad 2x_1 + 4x_2 = 120.$$

**Step 3: Solve.** From the first two, $x_2 = 2\lambda$ and $x_1 = 4\lambda$, so $x_1 = 2x_2$. The budget gives $2(2x_2) + 4x_2 = 120$, so $8x_2 = 120$ and $x_2 = 15$. Then $x_1 = 30$ and $\lambda = 7.5$.

**Step 4: Check the tangency.** $MRS_{12} = x_2 / x_1 = 15/30 = 1/2$, and $p_1/p_2 = 2/4 = 1/2$. They match.

**Answer.** $x^* = (30, 15)$, with $\lambda^* = 7.5$.

**Worked solution (generated, please check).** The lecture slides pose this problem but do not show a solution in the provided files.
:::

:::example | Example 2: Existence versus uniqueness (lecture example)
With $u = x_1 + x_2$ and budget $x_1 + x_2 \le 10$, every bundle with $x_1 + x_2 = 10$ gives $u = 10$. The optimum is **not unique**, for example $(10, 0)$, $(8, 2)$, $(5, 5)$. This utility is not strictly quasiconcave, so Theorem on uniqueness does not apply.
:::

## 6. Worksheet practice

:::ws | Worksheet 2, Problem 1(a): Existence and uniqueness of the utility-maximization solution
Consider the Cobb-Douglas utility function $u(x_1, x_2) = x_1^{\alpha} x_2^{1-\alpha}$, $0 < \alpha < 1$, with $p \gg 0$ and $y > 0$. The budget set is $B(p, y) = \{(x_1, x_2) \in \mathbb{R}^2_+ : p_1 x_1 + p_2 x_2 \le y\}$.

Does the utility-maximization problem have a unique solution? Briefly justify your answer using properties of the utility function and the budget set.

---solution---
The budget set is non-empty and compact because $p \gg 0$ and $y > 0$. The utility function is continuous, so an optimum exists by the Weierstrass theorem. Any optimum must be interior, because a bundle on either axis gives zero utility while an interior feasible bundle gives strictly positive utility. Cobb-Douglas utility is strictly quasiconcave on $\mathbb{R}^2_{++}$ for $0 < \alpha < 1$, and the budget set is convex. So the maximizer is unique.
:::

:::ws | Worksheet 2, Problem 1(b): Marshallian demands
Derive the Marshallian demands $x_1(p, y)$ and $x_2(p, y)$ for the Cobb-Douglas utility in Problem 1(a).

---solution---
Utility is strictly increasing, so the budget binds: $p_1 x_1 + p_2 x_2 = y$. The Lagrangian is $\mathcal{L} = x_1^{\alpha} x_2^{1-\alpha} + \lambda (y - p_1 x_1 - p_2 x_2)$. The first-order conditions are
$$\alpha x_1^{\alpha - 1} x_2^{1-\alpha} = \lambda p_1, \qquad (1-\alpha) x_1^{\alpha} x_2^{-\alpha} = \lambda p_2.$$
Dividing the first by the second gives $\dfrac{\alpha}{1-\alpha}\dfrac{x_2}{x_1} = \dfrac{p_1}{p_2}$, so $x_2 = \dfrac{1-\alpha}{\alpha}\dfrac{p_1}{p_2} x_1$. Substituting into the budget gives $p_1 x_1 = \alpha y$. Therefore
$$x_1(p, y) = \frac{\alpha y}{p_1}, \qquad x_2(p, y) = \frac{(1-\alpha) y}{p_2}.$$
*(Note: the solution file writes the same demands. Cobb-Douglas spends the fraction $\alpha$ of income on Good 1.)*
:::

:::ws | Worksheet 2, Problem 1(c): Indirect utility function
Using the Marshallian demands from Problem 1(b), derive the indirect utility function $v(p, y)$.

---solution---
Substitute the demands into the utility function:
$$v(p, y) = \left(\frac{\alpha y}{p_1}\right)^{\alpha} \left(\frac{(1-\alpha) y}{p_2}\right)^{1-\alpha} = \alpha^{\alpha}(1-\alpha)^{1-\alpha} \frac{y}{p_1^{\alpha} p_2^{1-\alpha}}.$$
:::

## 8. Assignment / problem-set practice

:::ps | Problem Set 1, Problem 1: Existence and uniqueness of optimal solutions
For each of the optimization problems below, discuss the existence and uniqueness of an optimal solution. State the theorem(s) that justify your conclusion. If the theorems covered in class do not establish existence or uniqueness, identify the missing assumption and decide whether the conclusion follows from the structure of the problem.

(a) $\max_{x \in [0,1]} x^2$. (b) $\max_{x \in (0,1)} x^2$. (c) $\max_{x \in \mathbb{R}^2_{++}} \ln x_1 + \ln x_2$ subject to $p_1 x_1 + p_2 x_2 \le y$, where $p_1, p_2, y > 0$. (d) $\max_{x \in \mathbb{R}^2_+} \min\{x_1, 2x_2\}$ subject to $p_1 x_1 + p_2 x_2 \le y$, where $p_1, p_2, y > 0$.

---solution---
**(a)** $[0,1]$ is non-empty and compact, and $x^2$ is continuous, so a maximum exists by Weierstrass. $x^2$ is strictly increasing on $[0,1]$, so the unique maximizer is $x^* = 1$. Uniqueness comes from strict monotonicity here, not from strict concavity: $x^2$ is strictly convex, not strictly concave.

**(b)** $x^2$ is continuous, but $(0,1)$ is not compact because it is not closed. For every $x \in (0,1)$ there is $\tilde{x} \in (x, 1)$ with $\tilde{x}^2 > x^2$. The supremum $1$ is not attained, since $1 \notin (0,1)$. **No optimum exists.** The missing hypothesis is compactness.

**(c)** Utility is strictly increasing, so $p_1 x_1 + p_2 x_2 = y$. The Lagrangian gives $1/x_1 = \lambda p_1$ and $1/x_2 = \lambda p_2$, so $p_1 x_1 = p_2 x_2$. With the budget, $x_1^* = \dfrac{y}{2p_1}$ and $x_2^* = \dfrac{y}{2p_2}$. The problem is posed on the open set $\mathbb{R}^2_{++}$, so the Weierstrass theorem does not apply directly. Existence follows from the fact that utility goes to $-\infty$ as either good approaches zero, so the optimum is interior. $\ln x_1 + \ln x_2$ is strictly concave on $\mathbb{R}^2_{++}$ and the feasible set is convex, so the optimum is unique: $x^* = \left(\dfrac{y}{2p_1}, \dfrac{y}{2p_2}\right)$.

**(d)** The budget set is non-empty, closed and bounded, hence compact. $\min\{x_1, 2x_2\}$ is continuous, so a maximum exists. At the optimum $x_1 = 2x_2$, otherwise a small change would raise utility and save money. Then $p_1(2x_2) + p_2 x_2 = y$ gives $x_2^* = \dfrac{y}{2p_1 + p_2}$ and $x_1^* = \dfrac{2y}{2p_1 + p_2}$. The utility is concave but not strictly concave, so the strict-concavity theorem does not apply. The solution is still unique because $x_1 = 2x_2$ and the budget together determine one bundle.
:::

:::ps | Problem Set 1, Problem 4: True or false statements about existence and differentiability
For each statement, determine whether it is true or false. If true, prove it by citing the appropriate theorem and verifying its assumptions. If false, give a counterexample or explain why it fails.

(a) If the utility function is continuous, a utility-maximization problem always has an optimal solution.
(b) If the utility function is continuous and the feasible set is compact, an optimal bundle exists.
(c) If the feasible set is convex and the utility function is strictly concave, there is a unique optimal bundle.
(d) If the utility function is continuous and strictly increasing, the indirect utility function is continuous even when some prices are zero.
(e) If the utility function is continuous and strictly increasing, and the expenditure function is differentiable in prices, Hicksian demand can be recovered from the expenditure function.

---solution---
**(a) False.** Take $\max_{x \in (0,1)} u(x)$ with $u(x) = x$. $u$ is continuous, but $(0,1)$ is not compact, and no maximum is attained. Continuity alone is not enough; compactness of the feasible set is also needed.

**(b) True.** A continuous function on a non-empty compact set attains its maximum (Weierstrass).

**(c) False.** Convexity and strict concavity give at most one optimum. They do not guarantee that one exists. Take $\max_{x \in (0,1)} \ln x$. The set $(0,1)$ is convex and $\ln x$ is strictly concave, but $\sup = 0$ is not attained. Existence needs continuity and compactness, which is a separate assumption.

**(d) False.** The usual continuity result for $v$ requires $p \gg 0$. Take $u(x_1, x_2) = x_1 + x_2$, $p_1 = 0$, $p_2 > 0$, and $y > 0$. The budget is $p_2 x_2 \le y$, which puts no upper bound on $x_1$. Since $u$ is strictly increasing in $x_1$, utility is unbounded, and $v$ is not a finite, well-defined function at this price vector. Strict positivity of prices keeps the budget set bounded.

**(e) True.** By Shephard's lemma, $\partial e(p, u) / \partial p_i = x^h_i(p, u)$. So $x^h(p, u) = \nabla_p e(p, u)$.
:::

## 9. Quick review

- **Budget set** $B = \{x \ge 0 : p \cdot x \le y\}$. With $p \gg 0$, it is compact and non-empty.
- **Existence** needs continuity and compactness (Weierstrass). **Uniqueness** needs strict quasiconcavity and a convex budget.
- At an interior optimum: $\partial u / \partial x_i = \lambda p_i$, so $MRS_{jk} = p_j / p_k$.
- **Roy's identity:** $x_i = -(\partial v / \partial p_i) / (\partial v / \partial y)$.
- **Common mistake:** claiming that strict concavity alone guarantees an optimum. It does not; it only helps with uniqueness.
