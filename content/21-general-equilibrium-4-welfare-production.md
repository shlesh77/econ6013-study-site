---
title: General equilibrium 4: Welfare theorems and economies with production
slug: 21-general-equilibrium-4-welfare-production
group: General equilibrium
order: 21
lecture: Lecture 21 (slides, November 19, 2026)
summary: The Second Welfare Theorem and its proof, the start of production economies (producers, production sets, profit), and the Robinson Crusoe economy. Problem Set 5 (all four problems, with provided solutions) is placed here.
sources: Lecture 21 slides "General Equilibrium 4" (Econ 6013 AU26). Problem Set 5 (due December 1, 2026; complete exactly three of four problems) with the provided solution file. Problem 2 of Problem Set 5 asks for the First Welfare Theorem, which is proved in the solution. The concept checks have generated solutions.
---

## 1. Simple explanation

The **Second Welfare Theorem** says that any Pareto-efficient allocation can be reached as a Walrasian equilibrium, if endowments are first redistributed. The **First Welfare Theorem** (from Problem Set 5, Problem 2) goes the other way: every Walrasian equilibrium is Pareto efficient. In a **production economy**, firms turn inputs into outputs and maximize profit at market prices. Consumers own the firms and receive the profits. The **Robinson Crusoe** economy is a one-person example where the same efficient allocation is reached by a planner and by a market.

## 2. Why it matters

These results connect market outcomes and efficiency. They say that markets can deliver any efficient outcome, with the right initial distribution, and that a market outcome is efficient on its own. They also explain why policy that changes endowments, not just prices, can be used to reach a desired outcome.

## 3. Theorem or key result

:::theorem | Theorem 5.8 (Second Welfare Theorem)
Consider an exchange economy $(u_i, e_i)_{i \in I}$ with aggregate endowment $\sum_i e_i \gg 0$, and with each $u_i$ satisfying Assumption 5.1. Let $\bar{x}$ be a Pareto-efficient allocation. If endowments are redistributed so that each consumer's new endowment is $\bar{x}^i$, then $\bar{x}$ is a Walrasian equilibrium allocation of the redistributed economy.
:::

:::theorem | Proof outline of the Second Welfare Theorem
1. $\bar{x}$ is feasible, so $\sum_i \bar{x}^i = \sum_i e_i \gg 0$.
2. Redistribute endowments to $e^*_i = \bar{x}^i$. By the existence result (Theorem 5.5 in the slides), the redistributed economy has a Walrasian equilibrium allocation $\hat{x}$.
3. Each consumer can afford $\bar{x}^i$ at the new endowment, so $u_i(\hat{x}^i) \ge u_i(\bar{x}^i)$ for all $i$.
4. Both allocations are feasible, and $\bar{x}$ is Pareto efficient, so $u_i(\hat{x}^i) = u_i(\bar{x}^i)$ for all $i$.
5. If $\hat{x}^i \neq \bar{x}^i$, strict quasiconcavity gives $u_i\left(\tfrac{\hat{x}^i + \bar{x}^i}{2}\right) > u_i(\hat{x}^i)$. The midpoint is affordable, which contradicts utility maximization. So $\hat{x} = \bar{x}$.
:::

:::theorem | First Welfare Theorem (Problem Set 5, Problem 2)
Every Walrasian equilibrium allocation is Pareto efficient.

Key steps: (i) at strictly positive prices, local nonsatiation makes each consumer exhaust its budget, so Walras' law holds, $p \cdot z(p) = 0$. (ii) If a bundle $x^i$ is strictly preferred to $\hat{x}^i$, then $p \cdot x^i > p \cdot \hat{x}^i$ (Lemma 5.2). (iii) Suppose a feasible $\tilde{x}$ Pareto-dominates the equilibrium allocation $x^*$. Then $p^* \cdot \sum_i \tilde{x}^i > p^* \cdot \sum_i x^{i*}$, but feasibility and market clearing give $\sum_i \tilde{x}^i \le \sum_i e^i = \sum_i x^{i*}$, a contradiction.
:::

:::theorem | Producers and production sets
There are $J$ firms, and firm $j$ chooses a production plan $y^j \in \mathbb{R}^n$. For good $k$: $y^j_k < 0$ means input, $y^j_k > 0$ means output, and $y^j_k = 0$ means neither. The production possibility set $Y^j$ contains all technologically feasible plans. Firms maximize profit at market prices, and consumers own shares of firm profit.
:::

## 4. Assumptions

:::assumption | Strictly positive aggregate endowment
$\sum_i e_i \gg 0$ is needed so that a Walrasian equilibrium can be defined with strictly positive prices.
:::

:::assumption | Convexity
Strict quasiconcavity of preferences is used in the proof of the Second Welfare Theorem. Convexity of production sets matters for the second theorem in production economies.
:::

:::assumption | Local nonsatiation
The First Welfare Theorem needs local nonsatiation, which ensures consumers spend all their income. Strict convexity is not needed for the First Welfare Theorem.
:::

## 5. Example

:::example | Concept check: Second Welfare Theorem (generated solution)
Question: Why must endowments be redistributed to reach a Pareto-efficient allocation as a Walrasian equilibrium?

---solution (generated, please check)---
A competitive equilibrium depends on each consumer's wealth, which is the value of its endowment at market prices. An efficient allocation may be reachable only if the endowment is changed. Redistributing endowments changes wealth, which changes demand, so the market can then support the efficient allocation as its equilibrium.
:::

## 6. Worksheet practice

No worksheet item is placed on this page.

## 7. Midterm practice

No midterm item in the provided files is labeled as Lecture 21 material.

## 8. Assignment / problem-set practice

Complete exactly three of the four problems. Each problem is worth 20 points.

:::ps | Problem Set 5, Problem 1 (due December 1, 2026)
**Problem 1.** Pure exchange economy with consumers A and B and goods $x$ and $y$. Utilities $U_A = x_A^{1/2} y_A^{1/2}$ and $U_B = x_B^{1/2} y_B^{1/2}$. Endowments $e_A = (3, 1)$ and $e_B = (1, 3)$.
(a) Draw the Edgeworth box, the endowment point, and both indifference curves through it.
(b) Find the set of Pareto-efficient allocations, including boundary allocations. Draw the contract curve.
(c) Derive both demand functions, and find the Walrasian price ratio $p_x / p_y$ and equilibrium allocation.
(d) Verify that the equilibrium allocation is Pareto efficient.
(e) Determine whether both consumers gain from trade.

---solution---
**(a)** The aggregate endowment is $(4, 4)$, so the box is $4 \times 4$. The endowment point is $(3, 1)$ for consumer A, equivalently $(1, 3)$ for consumer B. Each consumer's utility at the endowment is $\sqrt{3}$, so the indifference curves are $x_A y_A = 3$ and $x_B y_B = 3$.

**(b)** $MRS_A = y_A / x_A$ and $MRS_B = y_B / x_B$. Equality with feasibility ($x_B = 4 - x_A$, $y_B = 4 - y_A$) gives $y_A = x_A$. The corners $(0,0)$ and $(4,4)$ are also efficient. The contract curve is $\{(x_A, y_A) : y_A = x_A,\ 0 \le x_A \le 4\}$.

**(c)** Set $p_y = 1$ and $p_x = p$. Incomes are $m_A = 3p + 1$ and $m_B = p + 3$. Each consumer spends half its income on each good, so $x_A = \dfrac{3p+1}{2p}$, $y_A = \dfrac{3p+1}{2}$, $x_B = \dfrac{p+3}{2p}$, and $y_B = \dfrac{p+3}{2}$. Market clearing for $x$ gives $\dfrac{3p+1}{2p} + \dfrac{p+3}{2p} = 4$, so $p^* = 1$. The equilibrium is $(x_A, y_A) = (2, 2)$ and $(x_B, y_B) = (2, 2)$.

**(d)** $y_A = x_A = 2$, so the equilibrium lies on the contract curve and is Pareto efficient.

**(e)** At the endowment, $U_A = U_B = \sqrt{3} \approx 1.732$. At the equilibrium, $U_A = U_B = 2$. Since $2 > \sqrt{3}$, both consumers are strictly better off after trade.

:::

:::ps | Problem Set 5, Problem 2 (due December 1, 2026)
**Problem 2.** Pure exchange economy with $I$ consumers and $n$ goods. Preferences are locally nonsatiated, and a Walrasian equilibrium $(p^*, x^*)$ exists.
(a) State Walras' law. Show aggregate excess demand has zero value at any strictly positive price.
(b) Show that if $u_i(x^i) > u_i(\hat{x}^i)$ at the optimal bundle $\hat{x}^i$, then $p \cdot x^i > p \cdot \hat{x}^i$.
(c) Using (b), prove the First Welfare Theorem.
(d) Is strict convexity of preferences necessary? Explain the role of local nonsatiation.

---solution---
**(a)** With local nonsatiation, each consumer spends its whole budget: $p \cdot x^i(p) = p \cdot e^i$. Summing gives $p \cdot \sum_i (x^i(p) - e^i) = 0$. So $p \cdot z(p) = 0$.

**(b)** Suppose instead $p \cdot x^i \le p \cdot \hat{x}^i$. Since $\hat{x}^i$ is affordable, $p \cdot x^i \le m_i$, so $x^i$ is affordable and strictly better. This contradicts optimality of $\hat{x}^i$.

**(c)** Suppose $x^*$ is not Pareto efficient. Then some feasible $\tilde{x}$ makes every consumer at least as well off and one strictly better off. By local nonsatiation and utility maximization, $p^* \cdot \tilde{x}^i \ge p^* \cdot x^{i*}$ for all $i$, with strict inequality for the consumer who is better off, by (b). Summing, $p^* \cdot \sum_i \tilde{x}^i > p^* \cdot \sum_i x^{i*}$. But feasibility gives $\sum_i \tilde{x}^i \le \sum_i e^i = \sum_i x^{i*}$, and $p^* \ge 0$, a contradiction.

**(d)** No. The proof uses utility maximization, feasibility and local nonsatiation, not convexity. Local nonsatiation ensures that consumers do not leave purchasing power unspent. Convexity matters more for existence of equilibrium and for the Second Welfare Theorem.

:::

:::ps | Problem Set 5, Problem 3 (due December 1, 2026)
**Problem 3.** One representative consumer with $U(x, y) = x^{1/2} y^{1/2}$ and endowment of 6 units of $x$. The consumer owns a competitive firm that makes $y = 6z - z^2$, $0 \le z \le 3$, where $z$ is the input of $x$. Normalize $p_x = 1$ and let $p$ be the price of $y$.
(a) Formulate the firm's profit problem. Derive input demand $z(p)$ and output $y(p)$.
(b) Derive the profit function $\pi(p)$.
(c) Formulate the consumer's problem including profit income. Derive demands.
(d) Find the Walrasian equilibrium price, consumption, and production.
(e) Verify both markets clear.

---solution---
**(a)** The firm maximizes $p(6z - z^2) - z$ over $0 \le z \le 3$. The interior condition is $p(6 - 2z) = 1$, so $z = 3 - \dfrac{1}{2p}$. The solution is $z(p) = 0$ for $0 < p \le 1/6$, $z(p) = 3 - \tfrac{1}{2p}$ for $p > 1/6$. Output is $y(p) = 9 - \dfrac{1}{4p^2}$ for $p > 1/6$.

**(b)** $\pi(p) = 9p - 3 + \dfrac{1}{4p}$ for $p > 1/6$, and $\pi = 0$ otherwise.

**(c)** The consumer maximizes $x^{1/2} y^{1/2}$ subject to $x + py \le m(p) = 6 + \pi(p)$. Cobb-Douglas demands are $x^d = m/2$ and $y^d = m/(2p)$. For $p > 1/6$, $m(p) = 3 + 9p + \tfrac{1}{4p}$.

**(d)** Good-$x$ market clearing is $x^d(p) + z(p) = 6$. This gives $12p^2 - 4p - 1 = 0$, so $p^* = 1/2$. Then $z^* = 2$, $y^* = 8$, $\pi^* = 2$, $m^* = 8$, $x^* = 4$, and $y^d = 8$.

**(e)** Good $x$: $x^* + z^* = 4 + 2 = 6$. Good $y$: $y^d = 8 = y^s$. Both markets clear.

:::

:::ps | Problem Set 5, Problem 4 (due December 1, 2026)
**Problem 4.** Robinson Crusoe has 16 hours, split between labor $L$ and leisure $\ell$, with $L + \ell = 16$. He produces coconuts $c = 4\sqrt{L}$. Preferences are $U(c, \ell) = c^{1/2} \ell^{1/2}$.
(a) Formulate Crusoe's problem and derive his marginal rate of substitution between leisure and consumption.
(b) Find the efficient allocation of labor, leisure, and coconuts.
(c) Let $p$ be the coconut price and $w$ the wage. The firm maximizes profit, and Crusoe owns it. Derive labor demand.
(d) Write Crusoe's budget constraint as a consumer, and derive his demands.
(e) Find the competitive equilibrium relative price $w/p$, and verify that the equilibrium coincides with the efficient allocation. Explain the intuition.

---solution---
**(a)** Crusoe maximizes $c^{1/2} \ell^{1/2}$ subject to $c \le 4\sqrt{L}$ and $L + \ell = 16$. The marginal rate of substitution is $MRS_{\ell c} = c / \ell$.

**(b)** Maximizing $c\ell = 4\sqrt{L}(16 - L)$ has first-order condition $2(16 - L)/\sqrt{L} - 4\sqrt{L} = 0$, so $L^* = 16/3$, $\ell^* = 32/3$, and $c^* = 16/\sqrt{3}$.

**(c)** The firm maximizes $4p\sqrt{L} - wL$. The condition $2p/\sqrt{L} = w$ gives $L^d = 4p^2/w^2$. Output is $c^s = 8p/w$ and profit is $\pi = 4p^2/w$.

**(d)** Total income is $m = 16w + \pi(p, w)$. Cobb-Douglas demands are $c^d = m/(2p)$ and $\ell^d = m/(2w)$.

**(e)** Let $r = w/p$. Then $L^d = 4/r^2$, $\pi = 4p/r$, $m = p(16r + 4/r)$, and $\ell^d = 8 + 2/r^2$. Labor clearing, $4/r^2 + 8 + 2/r^2 = 16$, gives $r^2 = 3/4$, so $w/p = \sqrt{3}/2$. At this price, $L = 16/3$, $\ell = 32/3$, and $c = 16/\sqrt{3}$, which is the efficient allocation in (b). The wage-to-price ratio equals the marginal product of labor and the marginal rate of substitution, so the decentralized choices match the planner's.
:::


## 9. Quick review

- **Second Welfare Theorem:** any Pareto-efficient allocation is a Walrasian equilibrium after a suitable redistribution of endowments.
- **First Welfare Theorem:** every Walrasian equilibrium is Pareto efficient. It needs local nonsatiation, not strict convexity.
- **Production:** firms maximize profit at market prices. Consumers own the firms.
- **Robinson Crusoe:** efficiency requires $MRS_{\ell c} = MP_L$, and the competitive wage-to-price ratio delivers it.
- **Common mistake:** forgetting that profit is part of consumer income in a production economy.
