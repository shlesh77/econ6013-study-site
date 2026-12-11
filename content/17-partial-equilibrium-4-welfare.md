---
title: Partial equilibrium 4: Welfare, compensating variation and efficiency
slug: 17-partial-equilibrium-4-welfare
group: Partial equilibrium
order: 17
lecture: Lecture 17 (slides, October 29, 2026)
summary: Normative judgement, compensating variation and its link to the expenditure function, consumer surplus versus compensating variation, Pareto efficiency of competition, and total surplus. Problem Set 4 (all four problems, with provided solutions) and Midterm 2 Problem 3 are placed here.
sources: Lecture 17 slides "Partial Equilibrium 4" (Econ 6013 AU26). Problem Set 4 (due November 3, 2026; complete exactly three of four problems) with the provided solution file. Midterm 2 Version A, Problem 3 with its answer key. The concept check has a generated solution.
---

## 1. Simple explanation

Economists often ask how a policy changes the welfare of consumers. The **compensating variation** (CV) is the amount of money that would leave a consumer exactly as well off after a price change as before it. If the price falls, the CV is negative: the consumer would accept a reduction in income. **Consumer surplus** is the area under the Marshallian demand curve. It measures the same idea, but it uses the ordinary demand curve, which includes income effects.

## 2. Why it matters

Policies such as taxes, subsidies, regulation and public infrastructure all change prices. To judge them, we need to measure who gains and who loses. Pareto efficiency is the standard test. A market outcome is Pareto efficient if no reallocation can make someone better off without making someone else worse off. Under the standard assumptions, competition is efficient, while monopoly and Cournot oligopoly usually produce less than the efficient quantity.

## 3. Theorem or key result

:::theorem | Compensating variation (slides)
Let $v_0 = v(p_0, y_0)$. The compensating variation for a price change from $p_0$ to $p_1$ is defined by $v(p_1, y_0 + CV) = v(p_0, y_0)$. Using $e(p, v)$,
$$CV = e(p_1, v_0) - e(p_0, v_0) = \int_{p_0}^{p_1} q^h(p, v_0) \, dp,$$
where $q^h$ is the Hicksian demand. By Shephard's lemma, $\partial e / \partial p = q^h$. A price fall gives $CV \le 0$, and a price rise gives $CV > 0$.
:::

:::theorem | Consumer surplus and compensating variation
The change in consumer surplus is $\Delta CS = CS(p_1, y_0) - CS(p_0, y_0) = \int_{p_0}^{p_1} q(p, y_0) \, dp$, which uses the Marshallian demand. The two measures have opposite sign under this convention. For small price changes, $\Delta CS \approx -CV$. The difference comes from income effects.
:::

:::theorem | Slutsky equation (why Hicksian demand is unobservable)
$$\frac{\partial x_i(p, y)}{\partial p_j} = \frac{\partial x_i^h(p, u^*)}{\partial p_j} - x_j(p, y) \frac{\partial x_i(p, y)}{\partial y}.$$
Marshallian demand is the sum of the substitution effect and the income effect. Hicksian demand contains only the substitution effect.
:::

:::theorem | Pareto efficiency and competition
A **Pareto improvement** makes someone better off and no one worse off. An allocation is **Pareto efficient** if no Pareto improvement exists. In the one-consumer, one-producer example, output below the efficient level leaves $p(q) > mc(q)$, so an increase in output creates surplus that can be shared. At the competitive quantity $p = mc$. Under standard assumptions, including no externalities, the competitive allocation is Pareto efficient.
:::

:::theorem | Total surplus
With consumer surplus $CS = \int_0^q p(\xi) d\xi - p(q) q$ and producer surplus $PS = p(q) q - tvc(q)$, total surplus is
$$CS + PS = \int_0^q [p(\xi) - mc(\xi)] \, d\xi.$$
For an interior maximum, $p(q^*) = mc(q^*)$. An increase in total surplus is not itself a Pareto improvement, but with feasible lump-sum transfers the gain can be redistributed.
:::

## 4. Assumptions

:::assumption | Composite commodity
Prices of all other goods are fixed, and income is spent either on the good in question or on a composite commodity $m$, so $pq + m \le y$.
:::

:::assumption | Standard welfare assumptions
Efficiency of competition assumes convex technologies and preferences, price taking, and no externalities. Without them the result can fail.
:::

## 5. Example

:::example | Example 1: Water tax and compensation (slides setting)
A local government plans a water-treatment facility that lowers the price of water from $p_0$ to $p_1$. Each household's compensation variation tells us how much income it would give up to be as well off as before the price fell. Because the price falls, CV is negative, and the household is willing to pay that amount to get the lower price.
:::

:::example | Concept check: Consumer surplus (slides, generated solution)
Suppose Marshallian demand is $q(p, y_0) = 24 - 2p$. The price falls from $p_0 = 6$ to $p_1 = 4$.

---solution (generated, please check)---
1. $q(6) = 12$ and $q(4) = 16$. The change in consumer surplus is $\Delta CS = \int_4^6 (24 - 2p) \, dp = \left[24p - p^2\right]_4^6 = 108 - 80 = 28$.
2. Compare this with $|CV|$ from the previous problem (not reproduced on the slide). For a normal good, a price fall gives $\Delta CS > |CV|$, because the Marshallian demand is more price-responsive than the Hicksian demand.
:::

## 6. Worksheet practice

No worksheet item is placed on this page. Worksheet 8 is on the [Partial equilibrium 2](15-partial-equilibrium-2-cournot.html) page.

## 7. Midterm practice

:::mid | Midterm 2 (Version A), Problem 3: Long-run competitive industry with a per-unit tax (40 points)
Consider a perfectly competitive industry with free entry and exit. All firms have the same cost $C(q) = 100 + q^2$. Inverse market demand is $p(Q) = 100 - Q$. Treat the number of firms as continuous.
(a) Derive average cost and marginal cost. Find the minimum efficient scale.
(b) Find the long-run competitive price, output per firm, total output, and number of firms.
(c) A producer tax $t = 10$ is imposed. Find the new consumer price, output per firm, total output, and number of firms.
(d) Calculate the change in consumer surplus and the government's tax revenue. Show that the consumer-surplus loss exceeds revenue.

---solution---
**(a)** $AC(q) = \dfrac{100}{q} + q$ and $MC(q) = 2q$. Setting $dAC/dq = -100/q^2 + 1 = 0$ gives $q_{MES} = 10$. Since $AC'' = 200/q^3 > 0$, this is the unique minimum, and $AC(10) = MC(10) = 20$.

**(b)** Free entry means zero profit, so $p^* = 20$ and $q^* = 10$. Market demand is $Q^* = 100 - 20 = 80$, so the number of firms is $n^* = 80/10 = 8$.

**(c)** With tax $t = 10$, firms receive $p_s = p_c - 10$. Free entry still requires $p_s = \min AC = 20$ and $q = 10$. So the consumer price is $p_c = 30$, $Q = 100 - 30 = 70$, and $n = 70/10 = 7$.

**(d)** Consumer surplus is $CS_0 = \tfrac{1}{2}(100 - 20)(80) = 3200$ and $CS_1 = \tfrac{1}{2}(100 - 30)(70) = 2450$. So $\Delta CS = -750$. Tax revenue is $T = tQ_1 = 10 \cdot 70 = 700$. The consumer-surplus loss, 750, is larger than revenue, 700, by 50. The difference is the deadweight loss from the lower quantity.
:::

:::mid | Midterm 2 (Version A), Problem 4: Bonus (20 points, 5 points per part, no partial credit)
(a) Write the elasticity of substitution for $y = (3x_1^{\rho} + 2x_2^{\rho})^{1/\rho}$, $\rho < 1$, $\rho \neq 0$.
(b) For a normal good, which demand curve is steeper with price on the vertical axis? For a price decrease, does the consumer-surplus increase overestimate or underestimate the absolute compensating variation?
(c) Complete Hotelling's lemma: $x_i(p, w) = \,?$
(d) Write the relationship between the Lerner index and the price elasticity of market demand for a monopolist.

---solution---
(a) $\sigma = \dfrac{1}{1 - \rho}$. The positive weights 3 and 2 do not change the elasticity.
(b) Hicksian demand is steeper. For a price decrease, the consumer-surplus increase **overestimates** the absolute compensating variation.
(c) $x_i(p, w) = -\dfrac{\partial \pi(p, w)}{\partial w_i}$.
(d) $L = \dfrac{p - MC}{p} = -\dfrac{1}{\varepsilon} = \dfrac{1}{|\varepsilon|}$, where $\varepsilon < 0$ is the price elasticity of market demand at the optimum.
:::

## 8. Assignment / problem-set practice

Complete exactly three of the four problems. Each problem is worth 20 points.

:::ps | Problem Set 4, Problem 1 (due November 3, 2026)
**Problem 1.** A perfectly competitive industry has three firms with cost $C_j(q_j) = a q_j + b_j q_j^2$, $a > 0$, $b_j > 0$, and $b_1 = 1$, $b_2 = 2$, $b_3 = 4$. Market inverse demand is $p(Q) = 40 - Q$.
(a) Derive the short-run supply function of firm $j$, including the nonnegativity constraint.
(b) For $p > a$, which firm produces the largest quantity? How does $b_j$ affect output?
(c) Let $a = 4$. Derive market supply and find the competitive equilibrium price and total quantity.
(d) Calculate each firm's equilibrium output and profit. Explain why firms facing the same price produce different quantities.
(e) Suppose instead $b_j < 0$ for every firm, with output unrestricted. Explain why profit maximization has no finite solution.

---solution---
**(a)** Firm $j$ maximizes $\pi_j = (p - a) q_j - b_j q_j^2$. The interior condition is $p - a - 2b_j q_j = 0$, and profit is strictly concave. So $q_j(p) = \max\{0, (p-a)/(2b_j)\}$.

**(b)** $\partial q_j / \partial b_j = -(p-a)/(2b_j^2) < 0$. The firm with the smallest $b_j$ has the flattest marginal cost curve and produces the most: $q_1 > q_2 > q_3$.

**(c)** With $a = 4$, aggregate supply is $Q^s(p) = \tfrac{7}{8}(p - 4)$ for $p > 4$. Setting $\tfrac{7}{8}(p-4) = 40 - p$ gives $p^* = 116/5 = 23.2$ and $Q^* = 84/5 = 16.8$.

**(d)** Using $p^* - 4 = 96/5$, $q_1^* = 48/5$, $q_2^* = 24/5$, $q_3^* = 12/5$. Profit is $\pi_j^* = b_j (q_j^*)^2$, so $\pi_1^* = 2304/25$, $\pi_2^* = 1152/25$, and $\pi_3^* = 576/25$. The same price gives different quantities because the marginal costs $a + 2b_j q_j$ differ.

**(e)** If $b_j < 0$, then $\partial^2 \pi_j / \partial q_j^2 = -2b_j > 0$. Any interior stationary point is a minimum, and $\pi_j \to \infty$ as $q_j \to \infty$. So no finite profit-maximizing output exists. The quadratic cost is not plausible for large output in this case.

:::

:::ps | Problem Set 4, Problem 2 (due November 3, 2026)
**Problem 2.** A monopolist faces $p(Q) = \alpha - \beta Q$ and has cost $C(Q) = cQ + F$, with $\alpha, \beta, c, F > 0$, $\alpha > c$, and $(\alpha - c)^2 > 4\beta F$.
(a) Derive the profit-maximizing output, price, and profit.
(b) Find the efficient output and the deadweight loss from monopoly pricing. Show it is positive.
(c) Suppose the government requires the monopolist to set price equal to marginal cost and serve all demand at that price. Show the firm earns negative profit, and explain why a subsidy may be needed.
(d) Suppose marginal cost rises from $c$ to $c + \Delta$, with $0 < \Delta < \alpha - c$. Derive the new monopoly price and quantity, and the fraction of the cost increase passed to consumers.

---solution---
**(a)** $\pi(Q) = (\alpha - c)Q - \beta Q^2 - F$. Setting $MR = MC$ gives $Q_m = \dfrac{\alpha - c}{2\beta}$ and $p_m = \dfrac{\alpha + c}{2}$. Profit is $\pi_m = \dfrac{(\alpha - c)^2}{4\beta} - F > 0$ by the parameter restriction.

**(b)** Efficiency needs $p = MC$, so $Q_e = (\alpha - c)/\beta$. The deadweight loss is $DWL = \tfrac{1}{2}(Q_e - Q_m)(p_m - c) = \dfrac{(\alpha - c)^2}{8\beta} > 0$.

**(c)** Regulated price is $c$ and quantity is $Q_e$. Profit is $c Q_e - (cQ_e + F) = -F < 0$. Marginal-cost pricing covers variable cost but not fixed cost, so a subsidy or other financing is needed to keep the firm in business.

**(d)** With the new cost, $Q' = \dfrac{\alpha - c - \Delta}{2\beta}$ and $p' = \dfrac{\alpha + c + \Delta}{2}$. So $p' - p_m = \Delta/2$, and the pass-through fraction is $\tfrac{1}{2}$. Under this linear-demand, constant-cost model the monopolist passes half of the cost increase to consumers.

:::

:::ps | Problem Set 4, Problem 3 (due November 3, 2026)
**Problem 3.** A competitive industry with free entry has identical firms with cost $C(q) = k^2 + q^2$, $k > 0$. Market inverse demand is $p(Q) = a - bQ$, with $a > 2k$ and $b > 0$. The number of firms is continuous.
(a) Derive average and marginal cost. Find each firm's minimum efficient scale.
(b) Find the long-run equilibrium price, output per firm, total output, and number of firms.
(c) Suppose a per-unit tax $t > 0$ is imposed on producers, with $a > 2k + t$. Find the new consumer price, output per firm, total output, and number of firms.
(d) Calculate the change in consumer surplus and the tax revenue. Show that the consumer-surplus loss exceeds revenue.

---solution---
**(a)** $AC(q) = k^2/q + q$ and $MC(q) = 2q$. Setting $AC' = 1 - k^2/q^2 = 0$ gives $q_{MES} = k$, and $\min AC = AC(k) = 2k = MC(k)$.

**(b)** Zero profit and free entry give $p^* = 2k$ and $q^* = k$. Then $Q^* = (a - 2k)/b$ and $N^* = (a - 2k)/(bk)$. The output per firm is unique because the average cost curve has one minimum.

**(c)** With the tax, $AC_t(q) = k^2/q + q + t$, so the minimum is still at $q = k$. Firms receive $2k$ net of tax, so $p_t = 2k + t$. Then $Q_t = (a - 2k - t)/b$ and $N_t = (a - 2k - t)/(bk)$.

**(d)** $CS = (a - p)^2 / (2b)$. So $CS^* - CS_t = \dfrac{t(a-2k)}{b} - \dfrac{t^2}{2b}$. Revenue is $T = t(a - 2k - t)/b$. Subtracting, $(CS^* - CS_t) - T = \dfrac{t^2}{2b} > 0$, so the consumer loss exceeds revenue.

:::

:::ps | Problem Set 4, Problem 4 (due November 3, 2026)
**Problem 4.** A Cournot duopoly has inverse demand $p(Q) = 120 - Q$ and marginal costs $c_1 = 20$, $c_2 = 40$, with no fixed costs.
(a) Write each firm's profit and derive the best responses, including nonnegativity.
(b) Find the Cournot-Nash quantities, market price, and profits.
(c) Explain why the firms produce different quantities. Which earns more, and why?
(d) Suppose firm 2's marginal cost falls from 40 to 20. Find the new Cournot-Nash quantities, price, and profits.
(e) Suppose the firms then compete on price, with homogeneous products, no capacity limits, and equal splitting of demand at equal prices. Find the Bertrand-Nash prices, total output, and profits. Compare with part (d).

---solution---
**(a)** $\pi_1 = (100 - q_1 - q_2) q_1$ and $\pi_2 = (80 - q_1 - q_2) q_2$. Best responses are $BR_1(q_2) = \max\{0, (100 - q_2)/2\}$ and $BR_2(q_1) = \max\{0, (80 - q_1)/2\}$.

**(b)** Solving $2q_1 + q_2 = 100$ and $q_1 + 2q_2 = 80$ gives $q_1^* = 40$ and $q_2^* = 20$. So $Q^* = 60$ and $p^* = 60$. Profits are $\pi_1^* = (60 - 20)(40) = 1600$ and $\pi_2^* = (60 - 40)(20) = 400$.

**(c)** Firm 1 has the lower marginal cost, so it produces more and earns a larger margin and profit.

**(d)** With equal costs, $q_j = (100 - q_{-j})/2$ by symmetry, so $q' = 100/3$ for each. $Q' = 200/3$, $p' = 160/3$, and each firm earns $\left(\tfrac{160}{3} - 20\right)\tfrac{100}{3} = \tfrac{10000}{9}$.

**(e)** With identical costs and homogeneous products, the Bertrand equilibrium is $p^B = 20$. Total demand is $Q^B = 100$, split equally, so each firm sells 50 and earns zero. Compared with Cournot, the price falls from $160/3$ to $20$ and profit disappears. The difference again comes from the strategic variable: undercutting is profitable under price competition.
:::


## 9. Quick review

- **Compensating variation:** $CV = e(p_1, v_0) - e(p_0, v_0) = \int_{p_0}^{p_1} q^h \, dp$. Price falls give $CV < 0$.
- **Consumer surplus** uses Marshallian demand. $\Delta CS \approx -CV$ for small changes.
- **Efficiency:** competition sets $p = mc$ and is Pareto efficient under standard assumptions. Monopoly and Cournot produce less.
- **Total surplus** is maximized where $p = mc$. Surplus gains need lump-sum transfers to become Pareto improvements.
- **Common mistake:** reading a surplus gain as a Pareto improvement. It is one only with feasible transfers.
