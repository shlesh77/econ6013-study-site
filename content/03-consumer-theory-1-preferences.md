---
title: Consumer theory 1: Preferences and utility
slug: 03-consumer-theory-1-preferences
group: Consumer theory
order: 3
lecture: Lecture 03 (slides and handout); Jehle and Reny Ch. 1.1 to 1.2
summary: The four building blocks of choice, the axioms of rational preferences, and when a utility function exists and is unique up to monotonic transforms.
sources: Lecture 03 slides and handout (Econ 6013 AU26), with Chapter 1.1 to 1.2 of Jehle and Reny as the reading. Problem Set 1, Problem 2 (solution file) and the slide practice problem are placed here. Problem Set 1, Problem 2 is worked from the provided solution file.
---

## 1. Simple explanation

A consumer must choose one bundle of goods. Economists do not measure happiness directly. Instead they model **choices**, and they start from a small set of rules about how a rational person compares bundles.

A **consumption bundle** is a list $x = (x_1, \dots, x_n)$ where $x_i \ge 0$ is the number of units of good $i$. For two goods, $(3, 2)$ means 3 units of Good 1 and 2 units of Good 2.

Three sets describe what the consumer can do:

- The **consumption set** $X$: all bundles the consumer can conceive of. Usually $X = \mathbb{R}^n_+$.
- The **feasible set** $B \subset X$: the bundles that are both conceivable and actually obtainable.
- The **preference relation** $\succsim$: a rule for comparing any two bundles. Here $x_1 \succsim x_2$ means "$x_1$ is at least as good as $x_2$."

From $\succsim$ we get two derived relations:
- **Strict preference:** $x_1 \succ x_2$ means $x_1 \succsim x_2$ and not $x_2 \succsim x_1$.
- **Indifference:** $x_1 \sim x_2$ means $x_1 \succsim x_2$ and $x_2 \succsim x_1$.

## 2. Why it matters

Once preferences are written as a utility function $u$, the consumer's problem becomes a numerical optimization problem. A utility function assigns numbers so that a bigger number means a better bundle: $u(A) > u(B)$ if and only if $A \succ B$. Every later page (demand, cost, production) depends on this step.

## 3. Theorem or key result

:::theorem | Axioms of rational choice (Axioms 1 to 5)
- **Axiom 1, completeness.** For all $x_1, x_2 \in X$, either $x_1 \succsim x_2$ or $x_2 \succsim x_1$. The consumer can compare any two bundles.
- **Axiom 2, transitivity.** If $x_1 \succsim x_2$ and $x_2 \succsim x_3$, then $x_1 \succsim x_3$. Comparisons link together consistently.
- **Axiom 3, continuity.** The sets $\succsim(x) = \{x' : x' \succsim x\}$ and $\precsim(x) = \{x' : x \succsim x'\}$ are closed. Sudden preference reversals do not occur.
- **Axiom 4', local non-satiation.** For every $x_0$ and every $\varepsilon > 0$, some $x$ within $\varepsilon$ of $x_0$ satisfies $x \succ x_0$.
- **Axiom 4, strict monotonicity.** If $x_0 \ge x_1$ then $x_0 \succsim x_1$; if $x_0 \gg x_1$ then $x_0 \succ x_1$.
- **Axiom 5', convexity.** If $x_1 \succsim x_0$, then $t x_1 + (1-t) x_0 \succsim x_0$ for all $t \in [0,1]$.
- **Axiom 5, strict convexity.** If $x_1 \neq x_0$ and $x_1 \succsim x_0$, then $t x_1 + (1-t) x_0 \succ x_0$ for all $t \in (0,1)$.
:::

:::theorem | Existence of a utility function (Theorem 1.1)
If $\succsim$ is complete, transitive, continuous and strictly monotonic, there is a continuous, real-valued $u : \mathbb{R}^n_+ \to \mathbb{R}$ that represents $\succsim$. That is, $u(x_0) \ge u(x_1) \iff x_0 \succsim x_1$.
:::

:::theorem | Invariance to positive monotonic transforms (Theorem 1.2)
If $u$ represents $\succsim$, then $v$ also represents $\succsim$ **if and only if** $v(x) = f(u(x))$ for some strictly increasing function $f$. Utility numbers carry ordinal information only.
:::

:::theorem | Properties of preferences and utility (Theorem 1.3)
Let $\succsim$ be represented by $u$.
1. $u$ is strictly increasing if and only if $\succsim$ is strictly monotonic.
2. $u$ is quasiconcave if and only if $\succsim$ is convex.
3. $u$ is strictly quasiconcave if and only if $\succsim$ is strictly convex.
:::

:::theorem | Marginal utility and the MRS
The **marginal utility** of good $i$ is $MU_i = \partial u(x) / \partial x_i$. For two goods, the **marginal rate of substitution** is the absolute slope of the indifference curve, $MRS_{12} = MU_1 / MU_2$.
:::

## 4. Assumptions

:::assumption | Completeness and transitivity
These two axioms allow the consumer to rank any finite list of bundles. Without them there is no ranking that a utility number can represent.
:::

:::assumption | Continuity
This guarantees that the "at least as good as" sets are closed. It is what makes a continuous utility function possible (Theorem 1.1).
:::

:::assumption | Strict monotonicity
More of every good is strictly better. The indifference curves then slope down and do not bend upward.
:::

:::assumption | Convexity
Balanced bundles are preferred to extreme ones. This is the reason indifference curves bow toward the origin. It is the source of the **diminishing MRS**.
:::

## 5. Example

:::example | Example 1: Comparing bundles with a utility function (PS1, Problem 2 setup)
The utility function is $u(x_1, x_2) = \min\{x_1, 2x_2\}$.

**Indifference curves.** For a level $\bar{u} \ge 0$, the indifference set is $\min\{x_1, 2x_2\} = \bar{u}$. This needs $x_1 \ge \bar{u}$ and $2x_2 \ge \bar{u}$, with at least one equality. So each indifference curve is **L-shaped** with its kink at $(\bar{u}, \bar{u}/2)$. For example, $\bar{u} = 1$ has its kink at $(1, 1/2)$, and $\bar{u} = 2$ has its kink at $(2, 1)$.

**Monotonic?** Yes. If $x \ge y$ then $x_1 \ge y_1$ and $2x_2 \ge 2y_2$, so $\min\{x_1, 2x_2\} \ge \min\{y_1, 2y_2\}$. It is not strictly increasing in each good separately, since $u(1,1) = 1 = u(1,2)$.

**Concave?** Yes. For $t \in [0,1]$, $t x_1 + (1-t) y_1 \ge t u(x) + (1-t) u(y)$ and $2(t x_2 + (1-t) y_2) \ge t u(x) + (1-t) u(y)$. Therefore $u(tx + (1-t)y) \ge t u(x) + (1-t) u(y)$.

**Strictly concave?** No. With $x = (1,1)$ and $y = (2,2)$, the midpoint gives $u = 3/2$, which equals the average $\tfrac{1}{2}(1) + \tfrac{1}{2}(2) = 3/2$. The strict inequality fails.

**Quasiconcave?** Yes, because every concave function is quasiconcave. It can also be checked directly from the definition.

**Strictly quasiconcave?** No. With $x = (1,1)$ and $y = (1,2)$, both have $u = 1$, and every mix $t x + (1-t) y$ keeps first coordinate 1, so $u = 1$ again. The inequality is not strict.

**Convex preferences?** Yes, since $u$ is quasiconcave (Theorem 1.3). **Strictly convex?** No: $x = (1,1)$ and $y = (1,2)$ are indifferent, and their mixes are also indifferent, not strictly preferred.
:::


:::example | Example 2: Slide practice problem, preferences and utility (lecture 03)
Consider $u(x_1, x_2) = x_1^{1/2} x_2^{1/2}$ on $\mathbb{R}^2_+$.
1. Compare the bundles $A = (4, 9)$ and $B = (6, 6)$. Which is preferred?
2. Does $v(x_1, x_2) = \ln u(x_1, x_2)$ represent the same preferences? Explain.
3. Is the utility function strictly increasing?
4. Is the utility function quasiconcave?
5. Find the marginal rate of substitution $MRS_{12}(x_1, x_2)$.

---solution (generated, please check)---
1. $u(A) = \sqrt{4}\sqrt{9} = 2 \cdot 3 = 6$ and $u(B) = \sqrt{6}\sqrt{6} = 6$. The consumer is **indifferent**: $A \sim B$.
2. Yes. $\ln$ is strictly increasing on positive numbers, so $v = f(u)$ with $f = \ln$ is a strictly increasing transform of $u$. By Theorem 1.2, $v$ represents the same preferences.
3. Yes. $\partial u / \partial x_1 = \tfrac{1}{2}(x_2 / x_1)^{1/2} > 0$ and $\partial u / \partial x_2 = \tfrac{1}{2}(x_1 / x_2)^{1/2} > 0$ for every bundle with $x_1, x_2 > 0$.
4. Yes. Cobb-Douglas exponents that sum to 1 give a concave function, and every concave function is quasiconcave.
5. $MRS_{12} = \dfrac{MU_1}{MU_2} = \dfrac{\tfrac{1}{2}(x_2/x_1)^{1/2}}{\tfrac{1}{2}(x_1/x_2)^{1/2}} = \dfrac{x_2}{x_1}$.
:::

## 8. Assignment / problem-set practice

:::ps | Problem Set 1, Problem 2: Properties of $\min\{x_1, 2x_2\}$
Consider the utility function $u(x_1, x_2) = \min\{x_1, 2x_2\}$.
(a) Draw several indifference curves.
(b) Determine whether the utility function is monotonic, concave, strictly concave, quasiconcave, and strictly quasiconcave. For each property, either prove it or provide a counterexample.
(c) Does this utility function represent convex preferences? Does it represent strictly convex preferences? Justify your answers.
(d) Suppose the feasible set is convex. Can every local maximum be a global maximum? If yes, explain why. If not, identify an additional assumption under which the statement would be true.

---solution---
**(a)** The indifference curves are L-shaped, with kinks at $(\bar{u}, \bar{u}/2)$, as in Example 1 above.

**(b)** Monotonic: yes (see Example 1). Concave: yes. Strictly concave: no, by the counterexample $x = (1,1)$, $y = (2,2)$, $t = 1/2$. Quasiconcave: yes. A direct proof: let $m = \min\{u(x), u(y)\}$. Then $x_1, 2x_2, y_1, 2y_2 \ge m$, so $z = tx + (1-t)y$ has $z_1 \ge m$ and $2z_2 \ge m$, hence $u(z) \ge m$. Strictly quasiconcave: no, by the counterexample $x = (1,1)$, $y = (1,2)$.

**(c)** Because $u$ is quasiconcave, its upper contour sets are convex, so the preferences are **convex**. They are **not strictly convex**, because $x = (1,1) \sim y = (1,2)$ and every mix is also indifferent.

**(d)** Yes. Suppose $x^*$ is a local maximum but $y$ is feasible with $u(y) > u(x^*)$. The mix $x_t = (1-t) x^* + t y$ is feasible by convexity of the feasible set. Concavity gives $u(x_t) \ge (1-t) u(x^*) + t u(y) > u(x^*)$ for every $t > 0$. For small $t$, $x_t$ is arbitrarily close to $x^*$, contradicting local maximality. So every local maximum is a global maximum.
:::

## 9. Quick review

- Four building blocks: consumption set $X$, bundle $x$, feasible set $B$, preference relation $\succsim$.
- Axioms: **completeness, transitivity, continuity, monotonicity, convexity**. These give a continuous utility function (Theorem 1.1).
- Utility is **ordinal**: any strictly increasing transform $f(u)$ gives the same preferences.
- Convex preferences $\iff$ quasiconcave $u$. Strictly convex $\iff$ strictly quasiconcave $u$.
- **Common mistake:** concluding that a function is strictly concave because it is concave. $\min\{x_1, 2x_2\}$ is concave but not strictly concave.
