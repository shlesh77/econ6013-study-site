---
title: General equilibrium 2: Aggregate excess demand, Walras' law and Walrasian equilibrium
slug: 19-general-equilibrium-2-excess-demand
group: General equilibrium
order: 19
lecture: Lecture 19 (slides, November 12, 2026)
summary: Aggregate excess demand and its properties (continuity, homogeneity, Walras' law), the implication that one market clears when the others do, and the definition of a Walrasian equilibrium.
sources: Lecture 19 slides "General Equilibrium 2" (Econ 6013 AU26). Lecture 19 handout is a fill-in version and is not used as the teaching source. The concept check has a generated solution.
---

## 1. Simple explanation

**Aggregate excess demand** for good $k$ is what all consumers want to buy minus what they have in total: $z_k(p) = \sum_i x^i_k(p, p \cdot e^i) - \sum_i e^i_k$. A **Walrasian equilibrium** is a price vector $p^* \gg 0$ at which excess demand is zero in every market, so all markets clear at once. Walras' law says that the value of excess demand is always zero, so one market's imbalance is always matched by the others.

## 2. Why it matters

Walras' law is a constraint that links all markets. It means we need to check fewer market-clearing conditions: if $n - 1$ markets clear, the last one must also clear. The properties of excess demand (continuity and homogeneity) are what allow existence results to be proved.

## 3. Theorem or key result

:::theorem | Theorem 5.2 (properties of aggregate excess demand)
If each consumer's utility satisfies Assumption 5.1, then for all $p \gg 0$:
1. **Continuity:** $z(\cdot)$ is continuous at $p$.
2. **Homogeneity:** $z(\lambda p) = z(p)$ for all $\lambda > 0$.
3. **Walras' law:** $p \cdot z(p) = 0$.
:::

:::theorem | Proof sketch
- Continuity: individual demand is continuous in prices, and $z$ is a finite sum of demands minus endowments.
- Homogeneity: $x^i(\lambda p, \lambda p \cdot e^i) = x^i(p, p \cdot e^i)$, since demand depends on relative prices and income in the same ratio.
- Walras' law: with strongly increasing utility each consumer exhausts the budget, $p \cdot x^i = p \cdot e^i$. Summing over consumers and reversing the order of summation gives $p \cdot z(p) = 0$.
:::

:::theorem | Implications of Walras' law
In a two-good economy with $p \gg 0$, $p_1 z_1(p) = -p_2 z_2(p)$. If $z_1 > 0$ then $z_2 < 0$, so excess demand in one market is offset by excess supply in the other. If $z_1 = 0$ then $z_2 = 0$. More generally, if $n - 1$ markets clear, the remaining market must also clear.
:::

:::theorem | Theorem 5.4 (utility conditions imply the properties)
If each consumer's utility satisfies Assumption 5.1 and $\sum_i e^i \gg 0$, aggregate excess demand satisfies conditions 1 to 3 of Theorem 5.3 (continuity, homogeneity and Walras' law).
:::

:::theorem | Theorem 5.5 (existence of a Walrasian equilibrium)
If each consumer's utility satisfies Assumption 5.1 and $\sum_i e^i \gg 0$, there is at least one price vector $p^* \gg 0$ with $z(p^*) = 0$. Theorem 5.4 checks the conditions of Theorem 5.3, which guarantees existence.
:::

:::theorem | Definition 5.5 (Walrasian equilibrium)
A price vector $p^* \in \mathbb{R}^n_{++}$ is a Walrasian equilibrium if $z(p^*) = 0$. All markets clear simultaneously, and each consumer's demand is optimal at $p^*$ given its income $p^* \cdot e^i$.
:::

## 4. Assumptions

:::assumption | Assumption 5.1 (consumer utility)
Each consumer's utility $u_i$ is continuous, strongly increasing, and strictly quasiconcave on $\mathbb{R}^n_+$. Strong monotonicity makes each consumer exhaust its budget, which is what gives Walras' law.
:::

:::assumption | Strictly positive prices
Walras' law and homogeneity are stated for $p \gg 0$. Boundary prices need separate treatment.
:::

## 5. Example

:::example | Concept check: Walras' law (slides, generated solution)
Suppose a three-good economy has prices $p = (2, 3, 1)$ and aggregate excess demand $z(p) = (3, -1, z_3)$.

---solution (generated, please check)---
1. Walras' law gives $p \cdot z = 2(3) + 3(-1) + 1 \cdot z_3 = 0$. So $6 - 3 + z_3 = 0$ and $z_3 = -3$.
2. Goods 1 has excess demand, since $z_1 = 3 > 0$. Goods 2 and 3 have excess supply, since $z_2 = -1 < 0$ and $z_3 = -3 < 0$.
3. Yes. If markets 1 and 2 clear, then $z_1 = z_2 = 0$, and Walras' law forces $z_3 = 0$.
:::

## 6. Worksheet practice

No worksheet item is placed on this page.

## 7. Midterm practice

No midterm item in the provided files is labeled as Lecture 19 material.

## 8. Assignment / problem-set practice

Problem Set 5 (all four problems, with provided solutions) is placed on the [General equilibrium 4](21-general-equilibrium-4-welfare-production.html) page. Problem 2 of that set asks you to prove the First Welfare Theorem using Walras' law.

## 9. Quick review

- **Excess demand:** $z(p) = \sum_i x^i(p) - \sum_i e^i$.
- **Homogeneity:** $z(\lambda p) = z(p)$, so only relative prices matter.
- **Walras' law:** $p \cdot z(p) = 0$. With $n - 1$ markets cleared, the last one clears too.
- **Walrasian equilibrium:** $z(p^*) = 0$ with $p^* \gg 0$.
- **Common mistake:** checking every market when Walras' law makes one check redundant.
