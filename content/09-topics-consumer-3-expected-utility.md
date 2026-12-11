---
title: Topics in consumer theory 3: Choice under uncertainty and expected utility
slug: 09-topics-consumer-3-expected-utility
group: Topics in consumer theory
order: 9
lecture: Lecture 09 (slides and handout); Jehle and Reny Ch. 2.4
summary: Gambles, compound gambles, the axioms G1 to G6 on preferences over gambles, the expected utility property, and how a von Neumann-Morgenstern utility function is constructed.
sources: Lecture 09 slides (Econ 6013 AU26). No worksheet, midterm or problem-set item in the provided files is labeled as Lecture 09 material; the uncertainty items are on the next two pages. The concept checks use the slide answers where given and generated solutions where not.
---

## 1. Simple explanation

Until now, a consumer chose a bundle and knew exactly what it would deliver. Many choices are not like that. An investment has an uncertain return, insurance covers an uncertain loss, and a car purchase involves an uncertain future repair bill. The consumer then chooses among **gambles** (also called lotteries).

- An **outcome** $a_i$ is a prize with no uncertainty, for example $\$1$ or $-\$1$.
- A **simple gamble** $(p_1 \circ a_1, \dots, p_n \circ a_n)$ gives outcome $a_i$ with probability $p_i \ge 0$, where $\sum_i p_i = 1$. Outcomes with probability zero are dropped.
- A **compound gamble** is a gamble whose prizes are themselves gambles. For example: with probability $1/2$ play $(1/2 \circ \$1, 1/2 \circ \$0.75)$, and with probability $1/2$ roll a die for a prize.

What matters in the end is only the **probability of each final outcome**. A compound gamble can always be reduced to a simple gamble with the same final probabilities.

## 2. Why it matters

If we can write preferences over gambles as an average of the utility of each outcome, then the consumer's choices under risk can be computed. This is the **expected utility** model. It is the workhorse for insurance, investment and risk analysis. The next pages use it to define risk aversion.

## 3. Theorem or key result

:::theorem | Expected utility representation (Theorem 2.7)
If preferences $\succsim$ over gambles satisfy axioms G1 to G6, there is a utility function $U : G \to \mathbb{R}$ with the **expected utility property**. For any two gambles $g, g'$,
$$g \succsim g' \iff U(g) \ge U(g'), \qquad \text{where} \qquad U(g) = \sum_{i=1}^{n} p_i\, u(a_i)$$
for the simple gamble $(p_1 \circ a_1, \dots, p_n \circ a_n)$ induced by $g$.
:::

:::theorem | Expected utility property (Definition 2.3)
A utility function $u : G \to \mathbb{R}$ has the expected utility property if, for every gamble $g$, $u(g) = \sum_i p_i u(a_i)$ with $p_i$ the final probabilities of $g$. So $u$ is fixed on all of $G$ by its values on the finite set of outcomes $A$.
:::

:::theorem | Constructing a VNM utility function
For each outcome $a_i$, find the probability $\alpha_i \in [0, 1]$ that makes the consumer indifferent between $a_i$ and the gamble $(\alpha_i \circ a_1, (1 - \alpha_i) \circ a_n)$. Normalize $u(a_1) = 1$ and $u(a_n) = 0$, and set $u(a_i) = \alpha_i$.
:::

## 4. Assumptions

:::assumption | Axioms G1 and G2 (rational preferences over gambles)
**G1, completeness:** any two gambles can be compared. **G2, transitivity:** if $g \succsim g'$ and $g' \succsim g''$, then $g \succsim g''$.
:::

:::assumption | Axiom G3, continuity
Every gamble $g$ is indifferent to some gamble between the best and worst outcomes: $g \sim (\alpha \circ a_1, (1-\alpha) \circ a_n)$ for some $\alpha \in [0,1]$. This is what makes the construction of $u(a_i)$ possible.
:::

:::assumption | Axiom G4, monotonicity
$(\alpha \circ a_1, (1-\alpha) \circ a_n) \succsim (\beta \circ a_1, (1-\beta) \circ a_n)$ if and only if $\alpha \ge \beta$. Higher chance of the best outcome is better. This also rules out indifference among all outcomes, so $a_1 \succ a_n$.
:::

:::assumption | Axiom G5, substitution
If $h_i \sim g_i$ for every $i$, then the gamble built from the $h_i$ with the same probabilities is indifferent to the gamble built from the $g_i$. Equally good prizes can be swapped inside a bigger gamble without changing the ranking.
:::

:::assumption | Axiom G6, reduction to simple gambles
Only the probabilities of final outcomes matter. A compound gamble is indifferent to the simple gamble that gives the same final probabilities. For example, $a_1$ with probability $\alpha$, or with probability $1 - \alpha$ a second gamble $a_1$ with probability $\beta$ and $a_2$ otherwise, has overall probability $\alpha + (1-\alpha)\beta$ of $a_1$.
:::

## 5. Example

:::example | Example 1: Reducing a compound gamble (concept check from the slides)
With probability $1/2$ you receive $\$10$. With probability $1/2$ you play a second gamble $(1/4 \circ \$10, 3/4 \circ \$0)$. What simple gamble gives the same final probabilities?

**Solution (from the slides).** $P(\$10) = \tfrac{1}{2} + \tfrac{1}{2} \cdot \tfrac{1}{4} = \tfrac{5}{8}$ and $P(\$0) = \tfrac{1}{2} \cdot \tfrac{3}{4} = \tfrac{3}{8}$. So the gamble reduces to $(5/8 \circ \$10,\ 3/8 \circ \$0)$.
:::

:::example | Example 2: Choosing between two gambles with a VNM utility (concept check from the slides, generated solution)
Suppose $u(\$10) = 1$, $u(\$4) = 0.6$ and $u(-\$2) = 0$. Compare
- $g_1 = (0.2 \circ \$4,\ 0.8 \circ \$10)$, and
- $g_2 = (0.07 \circ -\$2,\ 0.03 \circ \$4,\ 0.9 \circ \$10).$

---solution (generated, please check)---
Use expected utility $U(g) = \sum_i p_i u(a_i)$:
- $U(g_1) = 0.2 \times 0.6 + 0.8 \times 1 = 0.12 + 0.80 = 0.92$.
- $U(g_2) = 0.07 \times 0 + 0.03 \times 0.6 + 0.9 \times 1 = 0 + 0.018 + 0.90 = 0.918$.

Since $0.92 > 0.918$, **$g_1$ is preferred**, although the gap is small.
:::

:::example | Example 3: A preview of risk aversion (slide example)
Suppose the consumer is indifferent between $\$4$ for sure and the gamble $(0.6 \circ \$10, 0.4 \circ -\$2)$. The expected monetary payoff of the gamble is $0.6(10) + 0.4(-2) = 5.2$, which is larger than $4$. Taking $\$4$ for sure over an average payoff of $\$5.20$ is a sign of **risk aversion**. The next pages make this precise.
:::

## 8. Assignment / problem-set practice

:::ps | Problem Set 2, Problem 4: A compound card-and-dice gamble, expected utility and risk attitude
You draw one card from a standard deck. If the card is a spade, a fair coin is tossed: you win \$1 on heads and lose \$1 on tails. If the card is a heart, diamond or club, a fair die is rolled: you win \$1 on 1 or 2, and lose \$1 on 3, 4, 5 or 6.

(a) Reduce the compound gamble to a simple gamble by calculating the overall probability of winning \$1 and of losing \$1.
(b) Calculate the expected monetary payoff. Is the gamble favorable, fair, or unfavorable?
(c) Suppose $U(w-1) = 10$, $U(w) = 11$, $U(w+1) = 15$, where $w$ is current wealth. If you behave according to expected utility theory, calculate the expected utility of accepting the gamble.
(d) Will you accept the gamble? Explain why your decision may differ from the decision based only on expected monetary payoff.
(e) Compare $U(w)$ with $\tfrac{1}{2} U(w-1) + \tfrac{1}{2} U(w+1)$. Over these three wealth levels, does the utility function display risk aversion, risk neutrality, or risk-loving behavior?

---solution---
**(a)** $P(\text{spade}) = 1/4$ and $P(\text{non-spade}) = 3/4$. Spade and win: $\tfrac{1}{4} \cdot \tfrac{1}{2} = \tfrac{1}{8}$. Spade and lose: $\tfrac{1}{8}$. Non-spade and win: $\tfrac{3}{4} \cdot \tfrac{2}{6} = \tfrac{1}{4}$. Non-spade and lose: $\tfrac{3}{4} \cdot \tfrac{4}{6} = \tfrac{1}{2}$. So $P(\text{win}) = \tfrac{3}{8}$ and $P(\text{lose}) = \tfrac{5}{8}$. The simple gamble is $(\tfrac{3}{8} \circ \$1, \tfrac{5}{8} \circ -\$1)$.

**(b)** $E[G] = \tfrac{3}{8}(1) + \tfrac{5}{8}(-1) = -\tfrac{2}{8} = -\$0.25$. The gamble is **unfavorable**.

**(c)** Accepting gives wealth $w+1$ with probability $3/8$ and $w-1$ with probability $5/8$. So $EU(\text{accept}) = \tfrac{3}{8}(15) + \tfrac{5}{8}(10) = \tfrac{95}{8} = 11.875$.

**(d)** Rejecting gives $U(w) = 11$. Since $11.875 > 11$, **accept**. Expected utility ranks gambles by expected utility, not by expected dollars. Here the expected dollar payoff is negative, but the utility of the wealth outcomes still favors the gamble.

**(e)** The equal-probability gamble around $w$ has $\tfrac{1}{2} U(w-1) + \tfrac{1}{2} U(w+1) = \tfrac{1}{2}(10) + \tfrac{1}{2}(15) = 12.5$. Since $12.5 > 11 = U(w)$, the utility function displays **risk-loving** behavior over these three wealth levels.
:::

## 9. Quick review

- A **gamble** is a probability distribution over outcomes. Compound gambles reduce to simple gambles with the same final probabilities (axiom G6).
- **Expected utility:** $U(g) = \sum_i p_i u(a_i)$. Note $E[u(a)] \neq u(E[a])$ in general.
- VNM utility is built from **indifference probabilities**, with $u(a_1) = 1$ and $u(a_n) = 0$.
- Axioms G1 to G6 are the conditions behind the expected utility representation.
- **Common mistake:** applying $u$ to the expected payoff. Expected utility applies $u$ to each outcome first, then averages.
