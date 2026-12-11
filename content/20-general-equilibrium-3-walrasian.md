---
title: General equilibrium 3: Walrasian equilibrium allocations in the Edgeworth box
slug: 20-general-equilibrium-3-walrasian
group: General equilibrium
order: 20
lecture: Lecture 20 (slides, November 17, 2026)
summary: Walrasian equilibrium in the Edgeworth box, the tangency condition with relative prices, Walrasian equilibrium allocations (feasible, and utility-maximizing within each budget), Lemma 5.2 on cheaper bundles, and the core property. Worksheet 10 with its provided solution is placed here.
sources: Lecture 20 slides "General Equilibrium 3" (Econ 6013 AU26). Worksheet 10 (pure-exchange economy with Cobb-Douglas utilities, with its provided solution). The concept checks, if any, have generated solutions.
---

## 1. Simple explanation

A **Walrasian equilibrium** has a price vector at which every consumer picks its best affordable bundle and the chosen bundles add up to the total endowment. In the Edgeworth box, this means both consumers face the same budget line through the endowment point, and their demands sit on that line. At an interior equilibrium with differentiable preferences, both consumers' marginal rates of substitution equal the relative price.

## 2. Why it matters

The Walrasian equilibrium is the decentralized outcome. Each consumer only uses market prices and its own endowment, yet the result is feasible and clears the market. Under the conditions of Theorem 5.6, the outcome is also efficient and in the core, so no group of consumers can do better by trading among themselves.

## 3. Theorem or key result

:::theorem | Walrasian equilibrium in the Edgeworth box
At an interior equilibrium with differentiable preferences,
$$MRS^1_{12} = MRS^2_{12} = \frac{p^*_1}{p^*_2}.$$
Both consumers choose on the same budget line, and their demanded bundles add up to the endowment: $x^1 + x^2 = e^1 + e^2$.
:::

:::theorem | Theorem 5.6 (Walrasian equilibrium allocations, WEAs)
Let $p^*$ be a Walrasian equilibrium for an economy with endowments $e$, and let $x(p^*) = (x^1(p^*, p^* \cdot e^1), \dots, x^I(p^*, p^* \cdot e^I))$ be the demanded bundles. Then $x(p^*)$ is a Walrasian equilibrium allocation (WEA). It is feasible, and each consumer receives its most preferred bundle in its budget set.
:::

:::theorem | Lemma 5.1
A WEA is feasible: $x(p^*) \in F(e)$.
:::

:::theorem | Lemma 5.2 (cheaper bundles)
Suppose $u_i$ is strictly increasing and consumer $i$'s demand at prices $p \ge 0$ is $\hat{x}^i$.
(i) If $u_i(x^i) > u_i(\hat{x}^i)$, then $p \cdot x^i > p \cdot \hat{x}^i$.
(ii) If $u_i(x^i) \ge u_i(\hat{x}^i)$, then $p \cdot x^i \ge p \cdot \hat{x}^i$.
In words, a bundle that is strictly better than the optimal bundle must cost more.
:::

:::theorem | Theorem 5.6 (core and competitive equilibria)
If each consumer's utility $u_i$ is strictly increasing on $\mathbb{R}^n_+$, then every Walrasian equilibrium allocation is in the core, $W(e) \subseteq C(e)$. No coalition can make all its members weakly better off, with at least one strictly better off, using only its own endowments. Such a reallocation would violate the coalition's aggregate budget.
:::

:::theorem | Definition 5.7 (the set of WEAs)
$W(e)$ is the set of Walrasian equilibrium allocations for endowments $e$. It can contain more than one allocation, and every allocation in it is feasible.
:::

## 4. Assumptions

:::assumption | Normalization
Prices can be normalized, for example $p_1 = 1$, because multiplying all prices by the same positive constant does not change demand.
:::

:::assumption | Local nonsatiation and strict monotonicity
These are used in Lemma 5.2. Without them, a cheaper bundle may not exist that is weakly better, and the lemma can fail.
:::

## 5. Example

:::example | Walrasian equilibrium in the Edgeworth box (slides, summary)
In the box, the budget line through the endowment point has slope $-p_1/p_2$. At equilibrium the consumers' indifference curves are tangent to this line at their demanded bundles. Both consumers' demanded bundles add up to the total endowment, so the two tangency points coincide in the box.
:::

## 6. Worksheet practice

:::ws | Worksheet 10: Walrasian equilibrium with Cobb-Douglas utilities
Consider a pure-exchange economy with two consumers ($i = 1, 2$) and two goods ($l = 1, 2$). The endowments are $e^1 = (1, 2)$ and $e^2 = (2, 1)$. Both consumers have utility $u_i(x^i) = (x^i_1)^{1/3} (x^i_2)^{2/3}$.
(a) Draw the Edgeworth box and mark the endowment point. What are its dimensions?
(b) The Pareto set is $x^1_2 = x^1_1$. Explain why this is the contract curve, and whether the initial endowment is Pareto efficient.
(c) Normalize $p_1 = 1$ and let $p_2 = p$. Find each consumer's income from its endowment.
(d) Use the Marshallian demands $x^i_1 = m_i / (3p_1)$ and $x^i_2 = 2m_i / (3p_2)$ and market clearing for good 1 to find the equilibrium relative price. Then find the Walrasian equilibrium allocation.

---solution---
**(a)** The aggregate endowment is $e^1 + e^2 = (3, 3)$, so the box is $3 \times 3$. Consumer 1's origin is the bottom-left corner. The endowment point is $e^1 = (1, 2)$ measured from that corner, which is $e^2 = (2, 1)$ measured from consumer 2's origin at the top-right.

**(b)** At an interior efficient allocation, the marginal rates of substitution are equal. For this utility, $MRS^i = x^i_2 / (2 x^i_1)$. Equality gives $x^1_2 / x^1_1 = (3 - x^1_2)/(3 - x^1_1)$, which simplifies to $x^1_2 = x^1_1$. This is the contract curve. The endowment $(1, 2)$ has $x^1_2 = 2 \neq 1 = x^1_1$, so it is not efficient.

**(c)** Consumer 1's income is $m_1 = 1 \cdot 1 + p \cdot 2 = 1 + 2p$. Consumer 2's income is $m_2 = 1 \cdot 2 + p \cdot 1 = 2 + p$.

**(d)** Market clearing for good 1 is $\dfrac{1 + 2p}{3} + \dfrac{2 + p}{3} = 3$, so $1 + p = 3$ and $p = 2$. The relative price is $p_1 / p_2 = 1/2$. Incomes are $m_1 = 5$ and $m_2 = 4$. Consumer 1 demands $(5/3, 5/3)$ and consumer 2 demands $(4/3, 4/3)$. Both goods clear, and the allocation satisfies $x^1_2 = x^1_1$, so it lies on the contract curve.
:::

## 7. Midterm practice

No midterm item in the provided files is labeled as Lecture 20 material.

## 8. Assignment / problem-set practice

Problem Set 5 (all four problems, with provided solutions) is placed on the [General equilibrium 4](21-general-equilibrium-4-welfare-production.html) page.

## 9. Quick review

- **Walrasian equilibrium in the box:** $MRS^1 = MRS^2 = p_1/p_2$, with demands adding up to the endowment.
- **WEA:** feasible, and each consumer gets its best affordable bundle.
- **Lemma 5.2:** a strictly better bundle must cost more than the optimal one.
- **Core:** if utilities are strictly increasing, every WEA is in the core (Theorem 5.6).
- **Common mistake:** writing the market-clearing condition with the wrong price. Check which price multiplies which demand.
