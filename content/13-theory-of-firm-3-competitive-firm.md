---
title: Theory of the firm 3: The competitive firm, profit function and shutdown
slug: 13-theory-of-firm-3-competitive-firm
group: Theory of the firm
order: 13
lecture: Lecture 13 (slides); Jehle and Reny Ch. 3.5 and 3.6
summary: Profit maximization for a competitive firm, the profit function and Hotelling's lemma, short-run profit and the shutdown condition. Problem Set 3 (all four problems, with the provided solutions) is placed here.
sources: Lecture 13 slides "Theory of the Firm 3" (Econ 6013 AU26, October 13, 2026). Problem Set 3 (due October 15, 2026; complete exactly three of four problems; Problems 1 to 4 with the provided solution file). Concept checks have generated solutions.
---

## 1. Simple explanation

A **competitive firm** takes its output price $p$ and its input prices $w$ as given. It chooses how much to produce and which inputs to use, in order to maximize profit $\pi = p y - w \cdot x$ subject to $f(x) \ge y$. At an interior optimum, each input is paid its **marginal revenue product**, $p f_i(x^*) = w_i$. Output is chosen where price equals marginal cost. A firm that loses money may still produce, but only if price covers its average variable cost.

## 2. Why it matters

Profit maximization gives the firm's **supply** (how much it produces at each price) and its **input demand** (how much of each input it wants at each price). These are the building blocks of partial equilibrium and of general equilibrium. The shutdown rule explains why firms stop producing when prices fall too far.

## 3. Theorem or key result

:::theorem | Profit maximization (direct form)
$$\max_{x \ge 0, \, y \ge 0} \; py - w \cdot x \quad \text{s.t.} \quad f(x) \ge y.$$
For $p > 0$, $y = f(x)$ at an optimum, so the problem is $\max_{x \ge 0} \; p f(x) - w \cdot x$. The marginal product and marginal revenue product of input $i$ are $MP_i = f_i(x)$ and $MRP_i = p f_i(x)$. At an interior optimum, $MRP_i(x^*) = w_i$ for every $i$. Dividing two first-order conditions gives $MRTS_{ij}(x^*) = w_i / w_j$.
:::

:::theorem | Two-step approach
1. For each output $y$, find the minimum cost $c(w, y)$.
2. Choose output to maximize $\max_{y \ge 0} \{ p y - c(w, y) \}$.

At an interior optimum, $p = c_y(w, y^*)$, and the second-order condition is $c_{yy}(w, y^*) \ge 0$. The boundary $y = 0$ must also be compared.
:::

:::theorem | The profit function
Output supply is $y^* = y(p, w)$ and profit-maximizing input demand is $x^* = x(p, w)$. The profit function is
$$\pi(p, w) = \max_{x \ge 0, y \ge 0} \{ p y - w \cdot x : f(x) \ge y \} = \max_{y \ge 0} \{ p y - c(w, y) \}.$$
Unlike conditional input demand $x(w, y)$, profit-maximizing input demand depends on the output price, because the firm also chooses its output.
:::

:::theorem | Properties of the profit function (where well-defined and under the relevant regularity conditions)
- Continuous in prices.
- Nondecreasing in $p$; nonincreasing in $w$.
- Homogeneous of degree one in all prices: $\pi(tp, tw) = t \, \pi(p, w)$.
- Convex in $(p, w)$. Contrast: the cost function is concave in input prices.
:::

:::theorem | Hotelling's lemma (where differentiable and $f$ is strictly concave)
$$\frac{\partial \pi(p, w)}{\partial p} = y(p, w), \qquad -\frac{\partial \pi(p, w)}{\partial w_i} = x_i(p, w).$$
Differentiating with respect to the output price gives optimal output. Differentiating with respect to an input price gives the negative of optimal input demand.
:::

:::theorem | Properties of output supply and input demand
If the profit function is sufficiently differentiable, then $y(tp, tw) = y(p, w)$ and $x_i(tp, tw) = x_i(p, w)$ for $t > 0$. Own-price effects satisfy $\partial y / \partial p \ge 0$ and $\partial x_i / \partial w_i \le 0$. The substitution matrix of net-supply responses is symmetric and positive semidefinite.
:::

:::theorem | Short-run (restricted) profit
Partition inputs into variable inputs $x$ (price $w$) and fixed inputs $\bar{x}$ (price $\bar{w}$):
$$\pi^{SR}(p, w, \bar{w}; \bar{x}) = \max_{x \ge 0, \, y \ge 0} \{ p y - w \cdot x - \bar{w} \cdot \bar{x} : f(x, \bar{x}) \ge y \}.$$
Fixed inputs are not choice variables. Their expenditure is still part of total profit. Where differentiable, $\partial \pi^{SR} / \partial p = y^{SR}$ and $-\partial \pi^{SR} / \partial w_i = x_i^{SR}$.
:::

:::theorem | Shutdown condition
For short-run total cost $STC(y) = TVC(y) + TFC$, the firm compares producing $y > 0$ with shutting down. Producing gives $\pi(y) = py - TVC(y) - TFC$, and shutting down gives $\pi(0) = -TFC$. So producing is preferred when $p y - TVC(y) \ge 0$, that is, when $p \ge AVC(y)$. The shutdown price is
$$p_{SD} = \min_{y > 0} AVC(y).$$
If $p < p_{SD}$, the optimal output is $y = 0$. If $p > p_{SD}$, the firm can profitably operate relative to shutting down. An interior operating optimum satisfies $p = MC(y^*)$.
:::

## 4. Assumptions

:::assumption | Competitive markets
The firm takes both the output price $p$ and the input prices $w$ as given.
:::

:::assumption | Differentiability and concavity
Hotelling's lemma needs the profit function to be differentiable, which holds when $f$ is strictly concave (as the slides state). Without this, the derivative formulas may not apply.
:::

:::assumption | Finite maximum
A finite maximum is not guaranteed. Under global increasing returns to scale, a bundle with positive profit can be scaled up to earn more, so profit has no finite maximum.
:::

## 5. Example

:::example | Example 1: Profit maximization with a quadratic cost (concept check from the slides, generated solution)
Suppose $c(y) = y^2 + 4y$ and $p = 12$.

---solution (generated, please check)---
1. $\pi(y) = 12 y - (y^2 + 4y) = 8y - y^2$.
2. The first-order condition is $8 - 2y = 0$, so $y^* = 4$. The second-order condition holds since $\pi'' = -2 < 0$.
3. Maximum profit is $\pi(4) = 32 - 16 = 16$.
:::

:::example | Example 2: Hotelling's lemma (concept check from the slides, generated solution)
Let $\pi(p, w) = \dfrac{p^2}{4w}$, with $p, w > 0$.

---solution (generated, please check)---
1. $y(p, w) = \dfrac{\partial \pi}{\partial p} = \dfrac{p}{2w}$.
2. $x(p, w) = -\dfrac{\partial \pi}{\partial w} = \dfrac{p^2}{4w^2}$.
3. An increase in $p$ raises output supply, since $\partial y / \partial p = 1/(2w) > 0$.
:::

:::example | Example 3: Shutdown decision (concept check from the slides, generated solution)
A firm has $TVC(y) = y^2 + 4y$, $TFC = 20$, and $p = 10$.

---solution (generated, please check)---
1. $MC(y) = 2y + 4 = 10$ gives $y = 3$.
2. Profit at $y = 3$ is $30 - (9 + 12) - 20 = -11$. Profit from shutting down is $-TFC = -20$.
3. The firm should produce, since $-11 > -20$. A negative profit does not by itself imply shutdown. The firm still covers its variable cost, $AVC(3) = 7 < 10$, so it contributes to paying its fixed cost.
:::

## 6. Worksheet practice

No worksheet item is placed on this page. Worksheet 6 and Worksheet 7 are on the [Theory of the firm 1](11-theory-of-firm-1-production.html) page.

## 7. Midterm practice

No midterm item in the provided files is labeled as Lecture 13 material.

## 8. Assignment / problem-set practice

Complete exactly three of the four problems. Each problem is worth 20 points.

:::ps | Problem Set 3, Problem 1 (due October 15, 2026)
**Problem 1.** Consider the production function $f(x_1, x_2, x_3) = \left(2 x_1^{1/3} + 3 x_2^{1/3}\right)^3 x_3^{1/2}$, with $x_1, x_2, x_3 > 0$.
(a) Compute $f_1$ and $f_2$, and derive $MRTS_{12}$.
(b) Does $MRTS_{12}$ depend on $x_3$? What does this imply about weak separability of $\{x_1, x_2\}$ from $x_3$?
(c) Let $r = x_2 / x_1$. Express $MRTS_{12}$ as a function of $r$ and derive $\sigma_{12}$.
(d) Determine whether $f$ is homogeneous. If so, find its degree and classify global returns to scale.
(e) Compute the elasticity of scale $\mu(x) = \sum_{i=1}^3 f_i(x) x_i / f(x)$. Compare with part (d).

---solution---
(a) Let $A = 2x_1^{1/3} + 3x_2^{1/3}$, so $f = A^3 x_3^{1/2}$. Then $f_1 = 2A^2 x_1^{-2/3} x_3^{1/2}$ and $f_2 = 3A^2 x_2^{-2/3} x_3^{1/2}$. So $MRTS_{12} = \dfrac{2}{3}\left(\dfrac{x_2}{x_1}\right)^{2/3}$.

(b) $MRTS_{12}$ does not depend on $x_3$, so $\partial MRTS_{12} / \partial x_3 = 0$. Therefore $\{x_1, x_2\}$ is weakly separable from $x_3$.

(c) With $r = x_2/x_1$, $MRTS_{12} = \tfrac{2}{3} r^{2/3}$. So $\dfrac{d \ln MRTS_{12}}{d \ln r} = \dfrac{2}{3}$ and $\sigma_{12} = \dfrac{d \ln r}{d \ln MRTS_{12}} = \dfrac{3}{2}$.

(d) For $t > 0$, $f(tx) = \left[t^{1/3}(2x_1^{1/3} + 3x_2^{1/3})\right]^3 (t x_3)^{1/2} = t^{3/2} f(x)$. So $f$ is homogeneous of degree $\tfrac{3}{2}$. Since $\tfrac{3}{2} > 1$, the technology has **increasing returns to scale**.

(e) The output elasticity of input 1 is $\mu_1 = \dfrac{2 x_1^{1/3}}{2 x_1^{1/3} + 3 x_2^{1/3}}$, and of input 2 is $\mu_2 = \dfrac{3 x_2^{1/3}}{2 x_1^{1/3} + 3 x_2^{1/3}}$, so $\mu_1 + \mu_2 = 1$. For input 3, $\mu_3 = \tfrac{1}{2}$. So $\mu(x) = \tfrac{3}{2} > 1$, which is locally increasing returns and agrees with part (d).

:::

:::ps | Problem Set 3, Problem 2 (due October 15, 2026)
**Problem 2.** A firm has production function $f(x_1, x_2) = x_1^{1/3} x_2^{1/2}$ and faces strictly positive input prices $w_1$ and $w_2$.
(a) For $y > 0$, write the cost-minimization problem.
(b) Assuming an interior solution, derive $x_1(w, y)$ and $x_2(w, y)$.
(c) Derive the cost function $c(w, y)$.
(d) Use Shephard's lemma to recover one conditional input demand from $c$.
(e) Is $f$ homothetic? Use your cost function to verify the relationship between output and cost implied by homogeneity.

---solution---
(a) $\min_{x_1, x_2 \ge 0} w_1 x_1 + w_2 x_2$ s.t. $x_1^{1/3} x_2^{1/2} = y$ (the constraint binds since $f$ is strictly increasing).

(b) The first-order conditions give $w_1 / w_2 = \tfrac{2}{3} \, x_2 / x_1$, so $x_2 = \tfrac{3}{2} \dfrac{w_1}{w_2} x_1$. Substituting into the constraint, $x_1^{5/6} \left(\tfrac{3 w_1}{2 w_2}\right)^{1/2} = y$. Hence
$$x_1(w, y) = y^{6/5} \left(\frac{2 w_2}{3 w_1}\right)^{3/5}, \qquad x_2(w, y) = y^{6/5} \left(\frac{3 w_1}{2 w_2}\right)^{2/5}.$$

(c) From $w_2 x_2 = \tfrac{3}{2} w_1 x_1$, cost is $c = w_1 x_1 + w_2 x_2 = \tfrac{5}{2} w_1 x_1$. So
$$c(w, y) = \tfrac{5}{2} \left(\tfrac{2}{3}\right)^{3/5} y^{6/5} w_1^{2/5} w_2^{3/5}.$$

(d) $\dfrac{\partial c}{\partial w_1} = \tfrac{5}{2} \cdot \tfrac{2}{5} \left(\tfrac{2}{3}\right)^{3/5} y^{6/5} w_1^{-3/5} w_2^{3/5} = y^{6/5} \left(\dfrac{2 w_2}{3 w_1}\right)^{3/5} = x_1(w, y)$.

(e) $f$ is homogeneous of degree $\tfrac{1}{3} + \tfrac{1}{2} = \tfrac{5}{6}$, so it is homothetic. Then $c(w, y) = y^{6/5} c(w, 1)$, which matches the formula in (c).

:::

:::ps | Problem Set 3, Problem 3 (due October 15, 2026)
**Problem 3.** Suppose $x_1(w_1, w_2, y) = \dfrac{3y}{4} \sqrt{\dfrac{w_2}{w_1}}$ and $x_2(w_1, w_2, y) = \dfrac{3y}{4} \sqrt{\dfrac{w_1}{w_2}}$ are proposed as conditional input demands.
(a) Show that each is homogeneous of degree zero in input prices.
(b) Compute the substitution matrix $D_w x(w, y)$.
(c) Is it symmetric? Why does symmetry matter for the existence of a cost function?
(d) Show that it is negative semidefinite.
(e) Compute $w \cdot x(w, y)$. Is it strictly increasing in $y$?
(f) Can these functions be generated by cost-minimizing behavior? Explain using the Integrability Theorem.

---solution---
(a) Replacing $(w_1, w_2)$ by $(tw_1, tw_2)$ leaves the ratio $w_2/w_1$ unchanged, so both demands are unchanged.

(b) $\dfrac{\partial x_1}{\partial w_1} = -\dfrac{3y}{8} \dfrac{\sqrt{w_2}}{w_1^{3/2}}$, $\dfrac{\partial x_1}{\partial w_2} = \dfrac{3y}{8\sqrt{w_1 w_2}}$, $\dfrac{\partial x_2}{\partial w_1} = \dfrac{3y}{8\sqrt{w_1 w_2}}$, $\dfrac{\partial x_2}{\partial w_2} = -\dfrac{3y}{8} \dfrac{\sqrt{w_1}}{w_2^{3/2}}$.

(c) The off-diagonal entries are equal, so the matrix is symmetric. If $c$ is twice continuously differentiable, Shephard's lemma gives $\partial x_i / \partial w_j = \partial^2 c / \partial w_j \partial w_i$, and equality of mixed partials requires symmetry.

(d) Write $S = \dfrac{3y}{8\sqrt{w_1 w_2}} \begin{pmatrix} -w_2/w_1 & 1 \\ 1 & -w_1/w_2 \end{pmatrix}$. For any $z$,
$$z^\top S z = -\frac{3y}{8\sqrt{w_1 w_2}} \left(\sqrt{\tfrac{w_2}{w_1}} z_1 - \sqrt{\tfrac{w_1}{w_2}} z_2\right)^2 \le 0.$$

(e) $w \cdot x = \tfrac{3y}{4}\sqrt{w_1 w_2} + \tfrac{3y}{4}\sqrt{w_1 w_2} = \tfrac{3y}{2}\sqrt{w_1 w_2}$, which is strictly increasing in $y$.

(f) All conditions hold: degree-zero homogeneity, symmetry, negative semidefiniteness, and $w \cdot x$ strictly increasing in $y$. By Theorem 3.6 these demands can be generated by cost-minimizing behavior.

:::

:::ps | Problem Set 3, Problem 4 (due October 15, 2026)
**Problem 4.** A competitive firm has short-run total cost $STC(y) = y^3 - 4y^2 + 8y + 24$, $y \ge 0$. The fixed cost is 24.
(a) Find total variable cost, marginal cost, and average variable cost.
(b) Find the shutdown price $p_{SD} = \min_{y > 0} AVC(y)$.
(c) Suppose $p = 8$. Find all positive outputs with $p = MC(y)$.
(d) Determine which candidate, if any, maximizes short-run profit. Compare with shutdown.
(e) Suppose instead that $\pi(p, w) = \dfrac{p^2}{12 w}$, with $p, w > 0$. Use Hotelling's lemma to derive output supply and input demand.
(f) Verify that these are homogeneous of degree zero in $(p, w)$.

---solution---
(a) $TVC = y^3 - 4y^2 + 8y$, $MC = 3y^2 - 8y + 8$, and $AVC = y^2 - 4y + 8$.

(b) $AVC'(y) = 2y - 4 = 0$ gives $y = 2$, so $p_{SD} = AVC(2) = 4$.

(c) $8 = 3y^2 - 8y + 8$ gives $y(3y - 8) = 0$, so the positive solution is $y^* = \tfrac{8}{3}$.

(d) $\pi''(y) = -(6y - 8)$. At $y = \tfrac{8}{3}$, $\pi'' = -8 < 0$, so it is a local maximum. Profit from producing is $\pi(\tfrac{8}{3}) = \tfrac{576}{27} - \tfrac{968}{27} = -\tfrac{392}{27}$. Shutting down gives $\pi(0) = -24$. Since $-\tfrac{392}{27} > -24$, the firm produces $y^* = \tfrac{8}{3}$. This matches $p = 8 > 4 = p_{SD}$.

(e) $y(p, w) = \dfrac{\partial \pi}{\partial p} = \dfrac{p}{6w}$, and $x(p, w) = -\dfrac{\partial \pi}{\partial w} = \dfrac{p^2}{12 w^2}$.

(f) $y(tp, tw) = \dfrac{tp}{6tw} = y(p, w)$ and $x(tp, tw) = \dfrac{t^2 p^2}{12 t^2 w^2} = x(p, w)$.
:::


## 9. Quick review

- **Competitive profit maximization:** $p f_i(x^*) = w_i$ for each input. Output is chosen where $p = MC$.
- **Profit function:** homogeneous of degree one and convex in $(p, w)$. Hotelling: $\partial \pi / \partial p = y$, and $-\partial \pi / \partial w_i = x_i$.
- **Short run:** fixed inputs are not chosen but their cost is still paid.
- **Shutdown:** produce only if $p \ge AVC(y)$. The shutdown price is $p_{SD} = \min AVC$.
- **Common mistake:** shutting down because profit is negative. Compare with $-TFC$ instead.
