---
title: Math tools 2: Topology, convexity and fixed points
slug: 02-math-topology-convexity-fixed-points
group: Mathematical tools
order: 2
lecture: Lecture 02 (slides and handout)
summary: Open, closed, bounded and compact sets, continuity and the Weierstrass theorem, convex and concave functions, the Hessian test, and Brouwer's fixed-point theorem.
sources: Lecture 02 slides and handout (Econ 6013 AU26). Worksheet 1 (solutions file) is the only practice set for this lecture. Its problem statements are partly missing in the provided solution file, so Problem 3 is marked for review below.
---

## 1. Simple explanation

Economics asks two questions before it asks anything else: **does a best choice exist?** and **does a balance (equilibrium) exist?** This lecture gives the tools that answer these questions.

- **Open** set: every point has a small ball around it that stays inside the set. Example: $(0, 1)$.
- **Closed** set: it contains all of its limit points (its boundary). Example: $[0, 1]$.
- **Bounded** set: it fits inside some big ball. Example: $[0, 10]$ is bounded, $[0, \infty)$ is not.
- **Compact** set: closed **and** bounded (in $\mathbb{R}^n$). Example: $[0, 1]$ is compact; $(0,1)$ and $[0,\infty)$ are not.
- **Continuous** function: small changes in the input give small changes in the output. No jumps.

Convexity is about shape. A set is **convex** if the straight line between any two of its points stays inside the set. A **convex combination** of $x_1$ and $x_2$ is $z = t x_1 + (1 - t) x_2$ with $0 \le t \le 1$. In economics, it means a consumer can mix two feasible bundles and still stay feasible.

## 2. Why it matters

- **Existence.** If the objective is continuous and the feasible set is compact, a maximum exists.
- **Characterization.** If the feasible set is convex and the objective is concave, every local maximum is also a global maximum. If the objective is **strictly** concave, the optimum is unique.
- **Equilibrium.** A **fixed point** $x^* = f(x^*)$ is a point where the system no longer wants to move. Nash equilibria and competitive equilibria are fixed points of best-response or price-adjustment maps.

The slides summarize the chain as **Existence $\Rightarrow$ Characterization $\Rightarrow$ Uniqueness.**

## 3. Theorem or key result

:::theorem | Weierstrass theorem (theorem A1.10): existence of extreme values
Let $f : S \to \mathbb{R}$ be continuous, where $S$ is a non-empty compact subset of $\mathbb{R}^n$. Then there exist $x^*, \tilde{x} \in S$ such that
$$f(\tilde{x}) \le f(x) \le f(x^*) \quad \text{for all } x \in S.$$
:::

:::theorem | Theorem of the maximum (theorem A2.21, informal version on slides 19 and 21)
Let $v(a) = \max_{x \in X(a)} f(x, a)$ with a parameter $a$. Under compactness and continuity, the value function $v(a)$ is **continuous**. If the maximizer is unique, the maximizer $x(a)$ is also continuous. Many important economic functions are value functions: the indirect utility, expenditure, cost and profit functions.
:::

:::theorem | Second derivatives and curvature
If $f$ is twice continuously differentiable:
- if the Hessian $H(x)$ is **positive semidefinite** ($H \succeq 0$), then $f$ is **convex**;
- if $H(x)$ is **negative semidefinite** ($H \preceq 0$), then $f$ is **concave**.

A matrix $A$ is negative definite if $z^\top A z < 0$ for every $z \neq 0$. It is positive definite if $z^\top A z > 0$ for every $z \neq 0$.
:::

:::theorem | Concavity and the maximum
If $X$ is convex and $f$ is concave, every local maximum of $f$ on $X$ is a global maximum. If $f$ is strictly concave, the global maximum is unique.
:::

:::theorem | Brouwer fixed-point theorem (theorem A1.11)
Let $S \subset \mathbb{R}^n$ be non-empty, compact and convex. Let $f : S \to S$ be continuous. Then there is at least one $x^* \in S$ with $x^* = f(x^*)$.
:::

## 4. Assumptions

:::assumption | Compactness (for Weierstrass)
The feasible set must be **closed and bounded**. Without boundedness, the optimum may run off to infinity (for example, $f(x) = x$ on $[0, \infty)$ has no maximum). Without closedness, the optimum may be a limit point that is not in the set (for example, $f(x) = x$ on $(0, 1)$ has no maximum).
:::

:::assumption | Continuity of the objective
Small changes in $x$ must give small changes in $f(x)$. A jump can remove the maximum.
:::

:::assumption | Convexity (for uniqueness and characterization)
The feasible set must be convex, and the objective must be concave. Without these, a local maximum need not be the global one.
:::

:::assumption | Brouwer's four conditions
The set $S$ must be **non-empty**, **compact**, and **convex**; the map $f$ must be **continuous** and must send $S$ into $S$ ($f : S \to S$). Brouwer proves existence only. It does not say how to find the fixed point and does not say the fixed point is unique.
:::

## 5. Example

:::example | Example 1: Fixed point of a linear map (class example)
For $f(x) = \tfrac{1}{2} x + 1$, a fixed point satisfies $x = \tfrac{1}{2} x + 1$. So $\tfrac{1}{2} x = 1$ and $x^* = 2$. On a graph, the fixed point is where the curve $f(x)$ crosses the 45-degree line $y = x$.
:::

:::example | Example 2: Hessian test for $f(x_1, x_2) = x_1^2 + 2x_1 x_2 + x_2^2$ (Worksheet 1, Problem 2)
First derivatives: $\partial f / \partial x_1 = 2x_1 + 2x_2$ and $\partial f / \partial x_2 = 2x_1 + 2x_2$. The Hessian is
$$H(x) = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix}.$$
For any $z = (z_1, z_2)^\top$:
$$z^\top H z = 2z_1^2 + 4 z_1 z_2 + 2 z_2^2 = 2 (z_1 + z_2)^2 \ge 0.$$
So $H \succeq 0$ everywhere, and $f$ is **convex**.

## 6. Worksheet practice


:::
:::ws | Worksheet 1, Problem 1: Existence on different feasible sets
A consumer solves $\max_{x \in X} u(x)$ where $u$ is continuous. By the Weierstrass theorem, a continuous function attains a maximum on a non-empty compact set.

1. For each feasible set $X$, say whether it is compact and name the violated assumption (if any): $[0, 1]$, $(0, 1)$, $[0, \infty)$.
2. Why do economists often assume that the feasible set is compact?

---solution---
1. $[0, 1]$: yes, compact; no assumption is violated.
   $(0, 1)$: not closed, so not compact.
   $[0, \infty)$: not bounded, so not compact.
2. Economists often assume the feasible set is compact because, together with a continuous objective, compactness guarantees that an optimum exists: continuous objective $+$ compact feasible set $\Rightarrow$ existence of an optimum.
:::

:::ws | Worksheet 1, Problem 2: Hessian and curvature
Consider $f(x_1, x_2) = x_1^2 + 2x_1 x_2 + x_2^2$.
1. Compute the first derivatives and the Hessian matrix.
2. For $z = (z_1, z_2)^\top$, compute $z^\top H(x) z$. Is $H(x)$ positive semidefinite?
3. Is $f$ convex?

---solution---
1. $\partial f / \partial x_1 = 2x_1 + 2x_2$ and $\partial f / \partial x_2 = 2x_1 + 2x_2$, so $H(x) = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix}$.
2. $z^\top H z = 2z_1^2 + 4z_1 z_2 + 2z_2^2 = 2(z_1 + z_2)^2 \ge 0$ for every $z \in \mathbb{R}^2$, so $H(x) \succeq 0$.
3. Since $H$ is positive semidefinite everywhere, $f$ is convex.
:::

:::ws | Worksheet 1, Problem 3: Fixed point as an economic equilibrium (review flag)
Two firms choose quantities $q_1$ and $q_2$. The best-response functions are $q_1 = 3 - \tfrac{1}{2} q_2$ and $q_2 = 3 - \tfrac{1}{2} q_1$.
1. Write the best-response mapping $T(q)$ with $q = (q_1, q_2)^\top$, and state the fixed-point condition $q = T(q)$.
2. Find the fixed point $q^*$.
3. Explain why the fixed point is an economic equilibrium.

**Review flag:** the problem statement is not fully legible in the provided solution file. The best-response functions above are the ones the solution uses. Please check the original wording against the worksheet.

---solution---
1. $T(q) = \begin{pmatrix} 3 - \tfrac{1}{2} q_2 \\ 3 - \tfrac{1}{2} q_1 \end{pmatrix}$, and the fixed-point condition is $q = T(q)$.
2. $q_1^* = 3 - \tfrac{1}{2} q_2^*$ and $q_2^* = 3 - \tfrac{1}{2} q_1^*$. By symmetry $q_1^* = q_2^* = q^*$, so $q^* = 3 - \tfrac{1}{2} q^*$. Then $\tfrac{3}{2} q^* = 3$, giving $q^* = 2$. The fixed point is $q^* = (2, 2)^\top$.
3. At $(2, 2)$ each firm's quantity is a best response to the other firm's quantity, so neither firm wants to change. That is the definition of a Nash equilibrium.
:::

## 9. Quick review

- **Compact** $=$ closed and bounded (in $\mathbb{R}^n$). Compact plus continuous gives a maximum (Weierstrass).
- **Convex** set: the line between any two points stays in the set. **Concave** $f$: the chord lies on or below the graph.
- **Hessian test:** $H \succeq 0$ means convex; $H \preceq 0$ means concave. Diagonal entries show own curvature; off-diagonal entries show interaction.
- **Concave $f$ on a convex set:** local max $=$ global max. **Strictly** concave: unique max.
- **Quasiconcave:** upper contour sets are convex; $f(tx + (1-t)y) \ge \min\{f(x), f(y)\}$. This is weaker than concavity.
- **Fixed point:** $x^* = f(x^*)$. Brouwer gives existence only, not uniqueness.
- **Common mistake:** saying a fixed point is unique because Brouwer applies. Brouwer gives at least one.
