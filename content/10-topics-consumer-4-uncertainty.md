---
title: Topics in consumer theory 4: Risk aversion, certainty equivalents and insurance
slug: 10-topics-consumer-4-uncertainty
group: Topics in consumer theory
order: 10
lecture: Lecture 10 (slides and handout); Jehle and Reny Ch. 2.4
summary: Uniqueness of the VNM utility function, risk aversion and concavity, certainty equivalents and risk premia, the Arrow-Pratt measure, CARA and DARA, and full insurance at fair odds.
sources: Lecture 10 slides (Econ 6013 AU26). Worksheet 5 (Problems 1 and 2, solution file) and Midterm 1, Problem 3 (60 points, with solutions) are placed here. Two slide examples with no written answers in the file (certainty equivalent with ln, and the Cobb-Douglas utility check) have generated solutions.
---

## 1. Simple explanation

A von Neumann-Morgenstern (VNM) utility function $u(w)$ gives a number for each level of wealth $w$, and a gamble is ranked by its expected utility $E[u]$. The **shape** of $u$ tells us how the consumer feels about risk.

- **Risk averse:** the consumer prefers the sure amount equal to the expected wealth to the gamble itself. Formally, $u(E[g]) > u(g)$. This happens when $u$ is **strictly concave**.
- **Risk neutral:** $u$ is linear, and the consumer is indifferent between the gamble and its expected wealth.
- **Risk loving:** $u$ is strictly convex, and the consumer prefers the gamble.

Two numbers summarize risk attitude:
- The **certainty equivalent** $CE$ is the sure wealth that gives the same utility as the gamble: $u(CE) = E[u(g)]$.
- The **risk premium** $P$ is the amount of expected wealth the consumer would give up to avoid the gamble: $P = E[g] - CE$.

## 2. Why it matters

These measures tell us how much a consumer would pay for insurance, and how much risk a consumer will take in an investment. The Arrow-Pratt measure of absolute risk aversion lets us compare two consumers and tells us how risky investment changes with wealth.

## 3. Theorem or key result

:::theorem | Uniqueness of VNM utility (Theorem 2.8)
$v$ represents the same preferences over gambles as the VNM utility $u$ if and only if $v(g) = \alpha + \beta u(g)$ for some scalar $\alpha$ and some $\beta > 0$. VNM utility is unique up to a **positive affine transformation**. This is stronger than ordinal utility, because ratios of utility differences have behavioral meaning.
:::

:::theorem | Risk attitude and the shape of $u$
For a two-outcome gamble $g = (p \circ w_1, (1-p) \circ w_2)$, with $E[g] = p w_1 + (1-p) w_2$ and $u(g) = p u(w_1) + (1-p) u(w_2)$: if $u$ is strictly concave, then $u(E[g]) > u(g)$ for every non-degenerate gamble. So the consumer is risk averse.
:::

:::theorem | Certainty equivalent and risk premium (definitions)
The certainty equivalent $CE$ of a simple gamble $g$ satisfies $u(g) = u(CE)$. The risk premium $P$ satisfies $u(g) = u(E(g) - P)$. Clearly $P = E(g) - CE$.
:::

:::theorem | Arrow-Pratt measure of absolute risk aversion (Definition 2.6)
$$R_a(w) = -\frac{u''(w)}{u'(w)}.$$
$R_a > 0$ means risk averse, $R_a = 0$ risk neutral, and $R_a < 0$ risk loving. A consumer with $-u''/u' > -v''/v'$ at every $w$ is more risk averse. Then $u$ is an increasing, concave transformation of $v$, and the certainty equivalent under $u$ is lower.
:::

:::theorem | Jensen's inequality
If $f$ is concave, $f\left(\int x \, dF\right) \ge \int f(x) \, dF$ for any distribution $F$. This is the reason strict concavity makes $u(E[g]) > E[u(g)]$.
:::

:::theorem | Absolute risk aversion as wealth changes
- **CARA** (constant absolute risk aversion): $R_a(w)$ is constant. Example: $u(w) = -e^{-cw}$.
- **DARA** (decreasing absolute risk aversion): $R_a(w)$ falls as $w$ rises. Example: $u(w) = \ln w$, where $R_a(w) = 1/w$.
- **IARA**: $R_a(w)$ rises as $w$ rises.
Under DARA, a consumer invests more dollars in the risky asset as wealth rises.
:::

## 4. Assumptions

:::assumption | Strictly increasing VNM utility
$u'(w) > 0$. More wealth is better. Needed for the investment and insurance first-order conditions to have the right sign.
:::

:::assumption | Differentiability and concavity
For the Arrow-Pratt measure, $u$ must be twice differentiable. Risk aversion corresponds to strict concavity, so $u'' < 0$.
:::

:::assumption | Actuarially fair insurance
The insurance premium per dollar of coverage equals the probability of loss, $\rho = \alpha$. With this price, the insurer's expected profit is zero. If the premium is higher, full insurance is no longer optimal.
:::

## 5. Example

:::example | Example 1: Full insurance at fair odds (slide example)
A consumer has initial wealth $w_0$. A loss of $L$ occurs with probability $\alpha \in (0,1)$. Insurance covers $x$ dollars and costs $\rho$ per dollar of coverage. With actuarially fair insurance, $\rho = \alpha$.

The expected utility is
$$\alpha\, u(w_0 - \alpha x - L + x) + (1 - \alpha)\, u(w_0 - \alpha x).$$
Differentiating with respect to $x$ and setting the derivative to zero gives
$$(1-\alpha)\alpha\, u'(w_0 - \alpha x - L + x) - \alpha(1-\alpha)\, u'(w_0 - \alpha x) = 0.$$
Dividing by $(1-\alpha)\alpha$: $u'(w_0 - \alpha x - L + x) = u'(w_0 - \alpha x)$. Since $u'' < 0$, $u'$ is strictly decreasing, so it is one-to-one. Therefore $w_0 - \alpha x - L + x = w_0 - \alpha x$, which gives $x = L$.

**Conclusion:** actuarially fair insurance plus risk aversion gives **full insurance**.
:::

:::example | Example 2: Certainty equivalent and risk premium with $u(w) = \sqrt{w}$ (slide example, generated solution)
Let $u(w) = \sqrt{w}$ and $g = (\tfrac{1}{2} \circ 100, \tfrac{1}{2} \circ 0)$.

---solution (generated, please check)---
$E[u(g)] = \tfrac{1}{2}\sqrt{100} + \tfrac{1}{2}\sqrt{0} = 5$. Then $\sqrt{CE} = 5$, so $CE = 25$. The expected wealth is $E[g] = 50$, so the risk premium is $P = 50 - 25 = 25$.
:::

:::example | Example 3: Certainty equivalent with $u(w) = \ln w$ (slide example, generated solution)
Let $u(w) = \ln w$. Let $g$ be a 50-50 gamble of winning or losing $h$ around initial wealth $w_0 > h > 0$: $g = (\tfrac{1}{2} \circ (w_0 + h), \tfrac{1}{2} \circ (w_0 - h))$, so $E[g] = w_0$.

---solution (generated, please check)---
$\ln CE = \tfrac{1}{2}\ln(w_0 + h) + \tfrac{1}{2}\ln(w_0 - h) = \ln\sqrt{(w_0+h)(w_0-h)}$, so
$$CE = \sqrt{w_0^2 - h^2}.$$
Since $\sqrt{w_0^2 - h^2} < w_0$, the risk premium $P = w_0 - \sqrt{w_0^2 - h^2}$ is positive. The consumer is risk averse.
:::

## 6. Worksheet practice

:::ws | Worksheet 5, Problem 1: A compound gamble, certainty equivalent and risk premium
A fair coin is flipped.
- If the first flip is Heads, flip the coin again. Heads pays \$16 and Tails pays \$4.
- If the first flip is Tails, receive \$0.

1. Reduce the compound gamble to an equivalent simple gamble.
2. Suppose $u(w) = \sqrt{w}$. Calculate the expected utility of the gamble.
3. Calculate the expected monetary payoff $E[g]$.
4. Find the certainty equivalent $CE$, where $u(CE) = E[u(w)]$.
5. Find the risk premium $P = E[g] - CE$.
6. Is the consumer risk averse, risk neutral, or risk loving? Explain briefly.

---solution---
1. $P(\$16) = \tfrac{1}{2} \cdot \tfrac{1}{2} = \tfrac{1}{4}$, $P(\$4) = \tfrac{1}{4}$ and $P(\$0) = \tfrac{1}{2}$. The simple gamble is $g = (\tfrac{1}{4} \circ \$16, \tfrac{1}{4} \circ \$4, \tfrac{1}{2} \circ \$0)$.
2. $E[u(w)] = \tfrac{1}{4}\sqrt{16} + \tfrac{1}{4}\sqrt{4} + \tfrac{1}{2}\sqrt{0} = 1 + \tfrac{1}{2} = 1.5$.
3. $E[g] = \tfrac{1}{4}(16) + \tfrac{1}{4}(4) + \tfrac{1}{2}(0) = 5$.
4. $\sqrt{CE} = 1.5$, so $CE = 2.25$.
5. $P = 5 - 2.25 = 2.75$.
6. The consumer is **risk averse**. $u(w) = \sqrt{w}$ is strictly concave, since $u''(w) = -\tfrac{1}{4} w^{-3/2} < 0$. Also $CE = 2.25 < 5 = E[g]$, and the risk premium $P = 2.75 > 0$.
:::

:::ws | Worksheet 5, Problem 2: CARA or DARA
For each utility function, compute $R_a(w) = -u''(w)/u'(w)$ and classify it as CARA or DARA.
$u_1(w) = -e^{-0.2w}$, and $u_2(w) = \ln w$.

---solution---
- $u_1(w) = -e^{-0.2w}$: $u'_1 = 0.2 e^{-0.2w}$ and $u''_1 = -0.04 e^{-0.2w}$. So $R_a(w) = \dfrac{0.04 e^{-0.2w}}{0.2 e^{-0.2w}} = 0.2$. It is constant, so $u_1$ exhibits **CARA**.
- $u_2(w) = \ln w$: $u'_2 = 1/w$ and $u''_2 = -1/w^2$. So $R_a(w) = \dfrac{1/w^2}{1/w} = \dfrac{1}{w}$. It falls as wealth rises, so $u_2$ exhibits **DARA**.
:::

## 7. Midterm practice

:::mid | Midterm 1, Problem 3 (60 points): Gamble, certainty equivalent, risk premium and risk aversion
A consumer has von Neumann-Morgenstern utility over wealth $u(w) = \sqrt{w}$, $w > 0$. Initial wealth is $w_0 = 25$. The consumer faces the gamble $\tilde{z}$ that pays $+11$ with probability $\tfrac{1}{2}$ and $-9$ with probability $\tfrac{1}{2}$. Final wealth is $w_0 + \tilde{z}$.

(a) (10 points) Compute the expected value of the gamble, $E[\tilde{z}]$, and the expected final wealth, $E[w_0 + \tilde{z}]$.
(b) (10 points) Compute the consumer's expected utility from accepting the gamble.
(c) (20 points) Find the certainty equivalent of final wealth and the associated risk premium.
(d) (20 points) Compute the Arrow-Pratt measure of absolute risk aversion. Is this consumer characterized by increasing, constant, or decreasing absolute risk aversion?

---solution---
**(a)** $E[\tilde{z}] = \tfrac{1}{2}(11) + \tfrac{1}{2}(-9) = 1$. Expected final wealth is $E[w_0 + \tilde{z}] = 25 + 1 = 26$.

**(b)** Final wealth is $25 + 11 = 36$ with probability $\tfrac{1}{2}$, and $25 - 9 = 16$ with probability $\tfrac{1}{2}$. So
$$E[u(w_0 + \tilde{z})] = \tfrac{1}{2}\sqrt{36} + \tfrac{1}{2}\sqrt{16} = \tfrac{1}{2}(6) + \tfrac{1}{2}(4) = 5.$$

**(c)** The certainty equivalent satisfies $u(CE) = E[u(w_0 + \tilde{z})]$. So $\sqrt{CE} = 5$, which gives $CE = 25$. The risk premium is $\pi = E[w_0 + \tilde{z}] - CE = 26 - 25 = 1$. The consumer would give up one unit of expected wealth to avoid the risk.

**(d)** $u'(w) = \dfrac{1}{2\sqrt{w}}$ and $u''(w) = -\dfrac{1}{4 w^{3/2}}$. So
$$A(w) = -\frac{u''(w)}{u'(w)} = \frac{1/(4w^{3/2})}{1/(2w^{1/2})} = \frac{1}{2w}.$$
Differentiating, $A'(w) = -\dfrac{1}{2w^2} < 0$. So the consumer has **decreasing absolute risk aversion (DARA)**. As wealth rises, the consumer becomes less averse to a fixed-size absolute risk.
:::

## 9. Quick review

- **Risk averse** $\iff$ $u$ strictly concave $\iff$ $R_a(w) = -u''/u' > 0$. Jensen: $E[u(g)] < u(E[g])$.
- **CE** solves $u(CE) = E[u(g)]$. **Risk premium** $P = E[g] - CE$.
- **Arrow-Pratt:** a more concave $u$ (larger $R_a$) means more risk aversion. The CE is lower.
- **CARA:** $R_a$ constant (for example $-e^{-cw}$). **DARA:** $R_a$ falls with wealth (for example $\ln w$).
- **Full insurance:** risk-averse consumer + actuarially fair premium gives $x = L$.
- **Common mistake:** writing $E[u(g)] = u(E[g])$. For risk-averse consumers the inequality is strict in the other direction.
