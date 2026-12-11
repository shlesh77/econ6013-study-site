---
title: General equilibrium 1: Exchange economies, the Edgeworth box and the contract curve
slug: 18-general-equilibrium-1-edgeworth
group: General equilibrium
order: 18
lecture: Lecture 18 (slides, November 5, 2026)
summary: Pure exchange with two consumers and two goods, feasible allocations, the Edgeworth box, indifference maps and the contract curve.
sources: Lecture 18 slides "General Equilibrium 1" (Econ 6013 AU26). Lecture 18 handout is a fill-in version and is not used as the teaching source. The concept check has a generated solution.
---

## 1. Simple explanation

**General equilibrium** studies several markets at the same time. This page starts with the simplest case, an **exchange economy**. There is no production, so the total amount of each good is fixed. Consumers have endowments and preferences, and they may trade. The **Edgeworth box** draws both consumers' bundles in one rectangle, so every point in the box is a feasible allocation. The **contract curve** is the set of allocations at which no trade can make one consumer better off without hurting the other.

## 2. Why it matters

Partial equilibrium looks at one market at a time. General equilibrium asks whether all markets can clear together, and which outcomes trade can reach. The Edgeworth box is the simplest picture of this. It also shows why the competitive allocation is efficient and why efficient allocations can be reached through trade.

## 3. Theorem or key result

:::theorem | Setting
- Two consumers $i = 1, 2$ and two goods $x_1, x_2$.
- Consumer $i$ has endowment $e^i = (e^i_1, e^i_2) \ge 0$.
- Aggregate endowment $\bar{e} = e^1 + e^2$. There is no production, so total goods are fixed.
:::

:::theorem | Feasibility
An allocation is $x = (x^1, x^2)$. It is feasible if $x^1_k + x^2_k = e^1_k + e^2_k$ for $k = 1, 2$. So one consumer's bundle determines the other's: $x^2 = \bar{e} - x^1$.
:::

:::theorem | Contract curve (Pareto set)
An allocation is Pareto efficient when no feasible reallocation makes one consumer better off without making the other worse off. Inside the box, this requires the two consumers' indifference curves through the point to be tangent. The set of tangency points is the **contract curve**. Off the contract curve, the indifference curves cross, and a mutually beneficial trade exists.
:::

## 4. Assumptions

:::assumption | Preferences
Preferences are continuous, and indifference curves are convex toward each consumer's origin (convex preferences). Consumer 1's indifference map increases to the north-east. Consumer 2's increases to the south-west.
:::

:::assumption | No production
Total resources are fixed. Production is introduced in Lecture 21.
:::

## 5. Example

:::example | Concept check: Feasibility (slides, generated solution)
Two consumers have endowments $e^1 = (4, 6)$ and $e^2 = (6, 4)$. Suppose consumer 1 receives $x^1 = (7, 3)$.

---solution (generated, please check)---
1. The aggregate endowment is $(10, 10)$. So consumer 2 must receive $x^2 = (10, 10) - (7, 3) = (3, 7)$.
2. The allocation $x^1 = (7, 3)$, $x^2 = (4, 7)$ is not feasible, since the good-1 total is $7 + 4 = 11 \neq 10$.
3. No. Feasibility only says the allocation uses the available goods. It does not say each consumer prefers the allocation to the endowment. That is a separate condition, called individual rationality.
:::

## 6. Worksheet practice

No worksheet item is placed on this page. Worksheet 10 (Edgeworth box with Cobb-Douglas utilities) is on the [General equilibrium 3](20-general-equilibrium-3-walrasian.html) page.

## 7. Midterm practice

No midterm item in the provided files is labeled as Lecture 18 material.

## 8. Assignment / problem-set practice

Problem Set 5 (all four problems, with provided solutions) is placed on the [General equilibrium 4](21-general-equilibrium-4-welfare-production.html) page.

## 9. Quick review

- **Feasible:** total use equals total endowment for each good.
- **Edgeworth box:** the width and height are the aggregate endowments.
- **Contract curve:** the points where the two indifference curves are tangent. Off this curve, trade can help both consumers.
- **Common mistake:** confusing feasibility with Pareto efficiency. A feasible allocation may still leave gains from trade.
