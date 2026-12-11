---
title: Theory of the firm 1: Production technology, substitution and returns to scale
slug: 11-theory-of-firm-1-production
group: Theory of the firm
order: 11
lecture: Lecture 11 (slides and handout); Jehle and Reny Ch. 3.1 to 3.2
summary: Production functions, marginal products and the MRTS, separability, the elasticity of substitution and the CES form, homogeneous functions, and returns to scale.
sources: Lecture 11 slides (Econ 6013 AU26). Worksheet 6 (Problem 1, CES) and Worksheet 7 (the consumer and producer comparison table, and Problem 2) are placed here. The concept checks in the slides have generated solutions.
---

## 1. Simple explanation

A firm turns inputs into output. Its **technology** says which input combinations are feasible. For a single output, a **production function** $y = f(x)$ gives the largest output that can be made from the input vector $x = (x_1, \dots, x_n)$. It describes what is technically possible, before any input or output prices are considered.

Three ideas describe how inputs fit together:

- The **marginal product** of input $i$ is $MP_i = \partial f / \partial x_i = f_i(x)$. It is how much output rises when input $i$ rises by a small amount, holding the other inputs fixed.
- An **isoquant** $Q(y) = \{x : f(x) = y\}$ is the set of input bundles that give the same output. It plays the role of an indifference curve.
- The **marginal rate of technical substitution** $MRTS_{12}$ is the rate at which input 2 can be exchanged for input 1 while output is held fixed. It is the absolute slope of the isoquant.

## 2. Why it matters

The firm chooses inputs to produce output at the lowest cost, or to maximize profit. Both decisions depend on how easily inputs can replace each other (the MRTS and the elasticity of substitution), and on how output changes when all inputs grow together (returns to scale).

## 3. Theorem or key result

:::assumption | Assumption 3.1 (properties of the production function)
$f : \mathbb{R}^n_+ \to \mathbb{R}_+$ is continuous, strictly increasing, and strictly quasiconcave on $\mathbb{R}^n_+$, with $f(0) = 0$. Strict quasiconcavity means that for $x \neq z$ and $t \in (0,1)$, $f(tx + (1-t)z) > \min\{f(x), f(z)\}$.
:::

:::theorem | MRTS in the two-input case
Along an isoquant $f(x_1, x_2) = \bar{y}$, we have $f_1 \, dx_1 + f_2 \, dx_2 = 0$. So
$$MRTS_{12} = -\frac{dx_2}{dx_1}\bigg|_{f = \bar{y}} = \frac{f_1(x)}{f_2(x)} = \frac{MP_1}{MP_2}.$$
:::

:::theorem | Weak and strong separability (Definition 3.1)
Partition the inputs into groups $N_1, \dots, N_S$.
- The production function is **weakly separable** if the MRTS between any two inputs in the same group does not depend on inputs in other groups: $\partial (f_i / f_j) / \partial x_k = 0$ for $i, j \in N_s$ and $k \notin N_s$.
- It is **strongly separable** if the MRTS between inputs in any two groups does not depend on inputs outside those two groups.
Strong separability imposes more restrictions than weak separability.
:::

:::theorem | Elasticity of substitution (Definition 3.2)
With $r = x_j / x_i$, holding output and other inputs constant,
$$\sigma_{ij} = \frac{d \ln r}{d \ln MRTS_{ij}}.$$
Perfect substitutes have $\sigma \to \infty$. Perfect complements have $\sigma = 0$. Intermediate substitutability has $0 < \sigma < \infty$. The elasticity is unit-free, unlike the MRTS.
:::

:::theorem | CES technology
For $y = (x_1^{\rho} + x_2^{\rho})^{1/\rho}$ with $\rho < 1$ and $\rho \neq 0$, $MRTS_{12} = (x_2 / x_1)^{1-\rho}$ and
$$\sigma = \frac{1}{1 - \rho}.$$
The elasticity is the same at every input bundle. As $\rho \to 1$, the inputs are perfect substitutes. As $\rho \to 0$, the function becomes Cobb-Douglas. As $\rho \to -\infty$, it becomes perfect complements, $f \to \min_i x_i$.
:::

:::theorem | Homogeneous production functions are concave (Theorem 3.1, Shephard)
If $f$ satisfies Assumption 3.1 and is homogeneous of degree $\alpha \in (0, 1]$, then $f$ is a concave function of $x$. Homogeneity alone does not give concavity; quasiconcavity is also used.
:::

:::theorem | Returns to scale (Definitions 3.3 and 3.4)
- **Global:** constant returns if $f(tx) = t f(x)$; increasing if $f(tx) > t f(x)$ for $t > 1$; decreasing if $f(tx) < t f(x)$ for $t > 1$.
- **Local elasticity of scale** at $x$: $\mu(x) = \dfrac{\sum_i f_i(x) x_i}{f(x)} = \sum_i \mu_i(x)$, where $\mu_i = \dfrac{MP_i}{AP_i} = \dfrac{f_i x_i}{f}$ is the output elasticity of input $i$. Locally constant, increasing or decreasing returns hold when $\mu = 1$, $\mu > 1$ or $\mu < 1$.
:::

## 4. Assumptions

:::assumption | Continuity and strict monotonicity
Continuity means small input changes give small output changes. Strict monotonicity means more of any input gives more output. Together they make isoquants downward sloping.
:::

:::assumption | Strict quasiconcavity
This gives the convex shape of the isoquants and a well-behaved MRTS. It is needed for the cost-minimizing input bundle to be unique.
:::

:::assumption | Homogeneity of degree $\alpha \in (0,1]$
This is what makes Shephard's theorem deliver concavity. The degree restriction is what the theorem needs.
:::

## 5. Example

:::example | Example 1: MRTS and elasticity at an input bundle (concept check from the slides, generated solution)
Consider $f(x_1, x_2) = \sqrt{x_1 x_2}$ at $(x_1, x_2) = (4, 9)$.

---solution (generated, please check)---
1. $MP_1 = \tfrac{1}{2}\sqrt{x_2/x_1} = \tfrac{1}{2}\sqrt{9/4} = \tfrac{1}{2}(1.5) = 0.75$, and $MP_2 = \tfrac{1}{2}\sqrt{x_1/x_2} = \tfrac{1}{2}\cdot\tfrac{2}{3} = \tfrac{1}{3}$.
2. $MRTS_{12} = MP_1 / MP_2 = 0.75 / (1/3) = 2.25$. This equals $x_2 / x_1 = 9/4$, as expected for this Cobb-Douglas form.
3. To keep output constant, a small increase in $x_1$ of $\Delta x_1$ requires a reduction in $x_2$ of about $2.25\,\Delta x_1$.
:::

:::example | Example 2: Elasticity of substitution in the CES form (concept check from the slides, generated solution)
Consider the CES function $f(x_1, x_2) = (x_1^{\rho} + x_2^{\rho})^{1/\rho}$ with $\sigma = 1/(1-\rho)$.

---solution (generated, please check)---
1. For $\rho = \tfrac{1}{2}$: $\sigma = \dfrac{1}{1 - 1/2} = 2$.
2. For $\rho = -1$: $\sigma = \dfrac{1}{1 - (-1)} = \dfrac{1}{2}$.
3. The inputs are more easily substituted when $\sigma$ is larger. So the case $\rho = 1/2$ (with $\sigma = 2$) has easier substitution.
:::

:::example | Example 3: Returns to scale (concept check from the slides, generated solution)
Consider $f(x_1, x_2) = x_1^{1/2} x_2^{1/4}$.

---solution (generated, please check)---
1. $f(tx_1, tx_2) = (t x_1)^{1/2} (t x_2)^{1/4} = t^{3/4} f(x_1, x_2)$.
2. Since $t^{3/4} < t$ for $t > 1$, the technology has **decreasing returns to scale**.
3. The output elasticities are $\mu_1 = \tfrac{1}{2}$ and $\mu_2 = \tfrac{1}{4}$, so $\mu(x) = \mu_1 + \mu_2 = \tfrac{3}{4}$. This is less than 1, which confirms decreasing returns.
:::

## 6. Worksheet practice

:::ws | Worksheet 6, Problem 1: CES production, MRTS and elasticity of substitution
Consider $f(x_1, x_2) = (2 x_1^{\rho} + x_2^{\rho})^{1/\rho}$, $\rho < 1$, $\rho \neq 0$.
(a) Derive $MRTS_{12}$.
(b) Derive the elasticity of substitution.
(c) Compare substitutability when $\rho = 1/4$ and $\rho = -2$.

---solution---
**(a)** The marginal products are
$$f_1 = 2 x_1^{\rho - 1} (2x_1^{\rho} + x_2^{\rho})^{1/\rho - 1}, \qquad f_2 = x_2^{\rho - 1} (2x_1^{\rho} + x_2^{\rho})^{1/\rho - 1}.$$
So $MRTS_{12} = \dfrac{f_1}{f_2} = 2 \left(\dfrac{x_2}{x_1}\right)^{1-\rho}$.

**(b)** Let $r = x_2 / x_1$, so $MRTS_{12} = 2 r^{1-\rho}$. Then $\ln MRTS_{12} = \ln 2 + (1-\rho) \ln r$, so $\dfrac{d \ln MRTS_{12}}{d \ln r} = 1 - \rho$. The elasticity of substitution is $\sigma = \dfrac{d \ln r}{d \ln MRTS_{12}} = \dfrac{1}{1-\rho}$.

**(c)** For $\rho = 1/4$: $\sigma = \dfrac{1}{1 - 1/4} = \dfrac{4}{3}$. For $\rho = -2$: $\sigma = \dfrac{1}{1 - (-2)} = \dfrac{1}{3}$. Since $\dfrac{4}{3} > \dfrac{1}{3}$, the inputs are **more easily substituted when $\rho = 1/4$**.
:::

:::ws | Worksheet 7, Problem 1: Consumer theory and producer theory side by side
The table compares consumer theory and producer theory in the two-good and two-input cases. Fill in the blanks.

---solution---
| Consumer theory | Producer theory |
|---|---|
| Utility maximization | Cost minimization (profit maximization) |
| Utility function | Production function |
| Goods $x_1$ and $x_2$ | Inputs $x_1$ and $x_2$ |
| Marginal utility | Marginal product |
| Indifference curve | Isoquant |
| $MRS_{12}$ | $MRTS_{12}$ |
| The absolute value of the slope of the indifference curve, $MRS_{12} = MU_1 / MU_2$ | The absolute value of the slope of the isoquant curve, $MRTS_{12} = MP_1 / MP_2$ |
| Budget constraint $p_1 x_1 + p_2 x_2 = y$ | Isocost $w_1 x_1 + w_2 x_2 = c$ |
| Expenditure function | Cost function |
:::

:::ws | Worksheet 7, Problem 2: Conditional input demands from a cost function
Find the conditional input demand functions for each input and the corresponding production function for the cost function $c(w, y) = y(w_1 + w_2)$.

---solution---
By Shephard's lemma, $x_1(w, y) = \partial c / \partial w_1 = y$ and $x_2(w, y) = \partial c / \partial w_2 = y$. A given output $y$ needs both inputs in equal amounts. So the production function is $y = \min\{x_1, x_2\}$, a Leontief technology.
:::

## 8. Assignment / problem-set practice

Problem Set 3 covers chapter 3 (theory of the firm). It is placed on the [Theory of the firm 3](13-theory-of-firm-3-competitive-firm.html) page.

## 9. Quick review

- $MRTS_{12} = MP_1 / MP_2$. Along an isoquant, $f_1 dx_1 + f_2 dx_2 = 0$.
- **Elasticity of substitution** $\sigma = d\ln r / d\ln MRTS$. For CES, $\sigma = 1/(1-\rho)$.
- **Shephard:** homogeneous (degree in $(0,1]$), strictly quasiconcave $\Rightarrow$ concave.
- **Local returns to scale:** $\mu = \sum_i f_i x_i / f$. $\mu > 1$ increasing, $\mu = 1$ constant, $\mu < 1$ decreasing.
- **Common mistake:** deciding returns to scale from the exponents of one input. Check the sum of all exponents, $\sum_i \mu_i$.
