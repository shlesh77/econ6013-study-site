---
title: Partial equilibrium 2: Monopoly, Nash equilibrium and Cournot oligopoly
slug: 15-partial-equilibrium-2-cournot
group: Partial equilibrium
order: 15
lecture: Lecture 15 (slides, October 22, 2026); monopoly material from the end of Lecture 14
summary: Imperfect competition, collusion and Nash equilibrium, the Cournot model with best responses and equilibrium, and the monopoly pricing problem with its elasticity and Lerner index.
sources: Lecture 15 slides "Partial Equilibrium 2" (Econ 6013 AU26). Worksheet 8 (monopoly, with its provided solution). Midterm 2 Version A, Problem 1 (Cournot duopoly, with its answer key). Concept checks have generated solutions where marked.
---

## 1. Simple explanation

When there are only a few firms, each firm's profit depends on what its rivals do. A **Nash equilibrium** is a set of choices in which no firm can gain by changing its choice alone. In the **Cournot model**, firms choose quantities at the same time. Each firm's best response is the output that maximizes its profit, taking rivals' outputs as given. A **monopolist** serves the whole market and sets its output where marginal revenue equals marginal cost.

## 2. Why it matters

The Cournot model shows how market power depends on the number of firms. As more firms enter, the price falls toward the competitive level. The monopoly case is the other extreme, and it gives a measure of market power, the Lerner index. These comparisons are the basis for policy on mergers and market power.

## 3. Theorem or key result

:::theorem | Nash equilibrium (for quantities)
A profile $q^*$ is a Nash equilibrium if $q_j^* \in \arg\max_{q_j \ge 0} \Pi_j(q_j, q_{-j}^*)$ for every firm $j$. At an interior differentiable optimum, $\partial \Pi_j(q^*) / \partial q_j = 0$. A Nash equilibrium maximizes each firm's own profit, not joint profit.
:::

:::theorem | Collusion and joint profit
Colluding firms choose outputs to maximize $\sum_j \Pi_j(q)$. If a rival's output lowers firm $j$'s profit, $\partial \Pi_j / \partial q_k < 0$ for $j \neq k$, then at the joint optimum each firm's own profit is still increasing in its own output. So each firm has an incentive to cheat on the agreement, which is why collusion is hard to sustain in a noncooperative setting.
:::

:::theorem | Cournot best response (J identical firms, $C_j = c q_j$)
With inverse demand $p(Q) = a - bQ$, firm $j$ maximizes $\left(a - b q_j - b Q_{-j} - c\right) q_j$. Its interior first-order condition is $a - c - 2b q_j - b Q_{-j} = 0$. In the duopoly,
$$BR_1(q_2) = \max\left\{0, \frac{a - c - b q_2}{2b}\right\}.$$
:::

:::theorem | Symmetric Cournot equilibrium
With $J$ identical firms, each interior first-order condition becomes $a - c - b(J+1) q^* = 0$, so
$$q^* = \frac{a - c}{b(J+1)}, \quad Q^* = \frac{J(a-c)}{b(J+1)}, \quad p^* = \frac{a + Jc}{J+1}, \quad \Pi^* = \frac{(a-c)^2}{b(J+1)^2}.$$
The price-cost margin is $p^* - c = \dfrac{a-c}{J+1}$. As $J \to \infty$, $p^* \to c$ and the outcome approaches the competitive benchmark.
:::

:::theorem | Monopoly pricing and the Lerner index
A monopolist with inverse demand $p(Q)$ and cost $C(Q)$ maximizes $\pi(Q) = p(Q) Q - C(Q)$. The first-order condition is $MR(Q) = MC(Q)$. The Lerner index is $L = \dfrac{p - MC}{p}$, and at the optimum $L = -\dfrac{1}{\varepsilon}$, where $\varepsilon$ is the price elasticity of demand.
:::

## 4. Assumptions

:::assumption | Strategic interdependence
Firms recognize that their output choices affect the market price. This matters most when there are few firms, products are close substitutes, and each firm noticeably affects market outcomes.
:::

:::assumption | Symmetric costs (for the symmetric formulas)
The symmetric formulas above assume identical constant marginal costs $c$ and no fixed costs, with entry blocked.
:::

:::assumption | Interior solution
The formulas assume each firm produces a positive quantity, so the best response is the interior one. The nonnegativity constraint can bind.
:::

## 5. Example

:::example | Example 1: Cournot duopoly with a symmetric cost (worked from the slide setup)
Suppose $p = 100 - Q$, $Q = q_1 + q_2$, and $c = 10$. Each firm's first-order condition is $100 - 2q_1 - q_2 - 10 = 0$, so $BR_1(q_2) = (90 - q_2)/2$. Symmetry gives $q_1 = q_2 = 30$, total output $Q = 60$, price $p = 40$, and profit $\Pi_j = 30 \times 30 = 900$.
:::

:::example | Concept check: Cournot (slides, generated solution)
Suppose $p = 100 - Q$, $Q = q_1 + q_2$, and $c = 10$.

---solution (generated, please check)---
1. Firm 1's best response is $BR_1(q_2) = (90 - q_2)/2$.
2. The duopoly equilibrium is $q_1 = q_2 = 30$, $Q = 60$, $p = 40$. This matches Example 1.
3. With three identical firms, $q^* = (a - c)/(b(J+1)) = 90/4 = 22.5$ per firm, $Q = 67.5$, and $p = 32.5$. The price falls as the number of firms rises.
:::

## 6. Worksheet practice

:::ws | Worksheet 8, Problem 1: Monopoly pricing, elasticity and the Lerner index
Consider a market with inverse demand $p(Q) = 120 - 2Q$. A single firm serves the entire market, with constant marginal cost $c = 24$ and no fixed costs.
(a) Write the monopolist's profit function and derive marginal revenue. Find $Q_m$, $p_m$, and $\pi_m$.
(b) Calculate the price elasticity of demand at the monopoly equilibrium. Is demand elastic or inelastic at this quantity?
(c) Calculate the Lerner index $L = \dfrac{p_m - MC}{p_m}$. Verify that it equals $-1/\varepsilon$.
(d) Find the quantity at which marginal revenue equals zero. What is the price elasticity there? Explain why increasing output beyond this quantity reduces total revenue.

---solution---
**(a)** Profit is $\pi(Q) = (120 - 2Q) Q - 24Q = 96Q - 2Q^2$. Total revenue is $TR = 120Q - 2Q^2$, so $MR = 120 - 4Q$. Setting $MR = MC$ gives $120 - 4Q = 24$, so $Q_m = 24$. The monopoly price is $p_m = 120 - 2(24) = 72$. Profit is $\pi_m = (72 - 24)(24) = 1152$.

**(b)** Rewrite demand as $Q = 60 - p/2$, so $dQ/dp = -1/2$. At the monopoly equilibrium, $\varepsilon = \dfrac{dQ}{dp} \cdot \dfrac{p_m}{Q_m} = -\dfrac{1}{2} \cdot \dfrac{72}{24} = -\dfrac{3}{2}$. Since $|\varepsilon| > 1$, demand is **elastic**.

**(c)** $L = \dfrac{72 - 24}{72} = \dfrac{2}{3}$. Also $-1/\varepsilon = -1/(-3/2) = 2/3$. So $L = -1/\varepsilon$.

**(d)** $MR = 120 - 4Q = 0$ gives $Q = 30$ and $p = 60$. The elasticity is $\varepsilon = -\tfrac{1}{2} \cdot \tfrac{60}{30} = -1$. At unit elasticity the quantity effect and the price effect offset each other, so $MR = 0$. For $Q > 30$, demand is inelastic and $MR < 0$, so more output lowers total revenue.
:::

Worksheet 9 compares Cournot and Bertrand outcomes, so it is placed on the [Partial equilibrium 3](16-partial-equilibrium-3-bertrand.html) page.

## 7. Midterm practice

:::mid | Midterm 2 (Version A), Problem 1: Cournot duopoly with different marginal costs (60 points)
Consider a Cournot duopoly with inverse demand $p(Q) = 150 - 2Q$, where $Q = q_1 + q_2$. Marginal costs are $c_1 = 30$ and $c_2 = 60$; there are no fixed costs.
(a) Write each firm's profit-maximization problem and derive best-response functions, accounting for nonnegative output.
(b) Calculate the Cournot-Nash equilibrium quantities, price, and profits.
(c) Derive an expression for the difference between the two firms' equilibrium quantities in terms of $c_1$ and $c_2$. Explain which firm produces more and earns higher profit.
(d) Suppose firm 2's marginal cost falls to 30. Calculate the new equilibrium quantities, price, and profits. Does total market output increase?

---solution---
**(a)** Firm $i$ maximizes $\pi_i = (150 - 2q_i - 2q_j - c_i) q_i$. Interior conditions are $150 - c_i - 4q_i - 2q_j = 0$, so the best responses are $BR_1(q_2) = \max\{0, 30 - \tfrac{1}{2} q_2\}$ and $BR_2(q_1) = \max\{0, \tfrac{45}{2} - \tfrac{1}{2} q_1\}$.

**(b)** Solving the two best responses gives $q_1^* = 25$, $q_2^* = 10$, $Q^* = 35$, and $p^* = 80$. Profits are $\pi_1^* = (80 - 30)(25) = 1250$ and $\pi_2^* = (80 - 60)(10) = 200$.

**(c)** Subtracting the two interior conditions gives $2(q_1 - q_2) = c_2 - c_1$, so $q_1^* - q_2^* = \dfrac{c_2 - c_1}{2} = 15$. Firm 1, with the lower marginal cost, produces more. At an interior Cournot optimum $p - c_i = 2 q_i$, so $\pi_i = 2(q_i)^2$, and firm 1 earns higher profit.

**(d)** With $c_1 = c_2 = 30$, the symmetric solution is $q_1^* = q_2^* = 20$, $Q^* = 40$, $p^* = 70$, and $\pi_1^* = \pi_2^* = (70 - 30)(20) = 800$. Total output rises from 35 to 40. Firm 2 expands from 10 to 20, firm 1 contracts from 25 to 20, and the net change is positive.
:::

:::mid | Midterm 2 (Version B), Problem 1: Cournot duopoly with inverse demand 180 - 2Q (60 points)
Same setup as Version A, with $p(Q) = 180 - 2Q$, $c_1 = 30$, $c_2 = 60$, and no fixed costs. Derive best responses, find the equilibrium, explain which firm produces more, and find the new equilibrium when $c_2$ falls to 30.

---solution---
**(a)** Interior best responses are $BR_i(q_j) = \max\{0, (180 - c_i - 2q_j)/4\}$, so $BR_1(q_2) = \max\{0, 37.5 - 0.5 q_2\}$ and $BR_2(q_1) = \max\{0, 30 - 0.5 q_1\}$.

**(b)** Solving $4q_1 + 2q_2 = 150$ and $2q_1 + 4q_2 = 120$ gives $q_1^* = 30$, $q_2^* = 15$, $Q^* = 45$, $p^* = 90$. Profits are $\pi_1^* = 1800$ and $\pi_2^* = 450$.

**(c)** $q_1^* - q_2^* = (c_2 - c_1)/2 = 15$. Firm 1 has lower cost, so it produces more and earns more ($\pi_i = 2 (q_i)^2$ at an interior optimum).

**(d)** With $c_2 = 30$: $q_1^* = q_2^* = 25$, $Q^* = 50$, $p^* = 80$, and $\pi_1^* = \pi_2^* = 1250$. Total output rises from 45 to 50.
:::

## 8. Assignment / problem-set practice

Problem Set 4 Problem 4 is a Cournot duopoly with asymmetric costs ($c_1 = 20$, $c_2 = 40$, then $c_2 = 20$) and a Bertrand comparison. It is on the [Partial equilibrium 4](17-partial-equilibrium-4-welfare.html) page with the rest of Problem Set 4.

## 9. Quick review

- **Nash equilibrium:** each firm's output maximizes its own profit given rivals' outputs.
- **Cournot:** $BR_i = (a - c_i - b q_j)/(2b)$ in the interior. Symmetric output $q^* = (a-c)/(b(J+1))$.
- **More firms, lower margin:** $p^* - c = (a-c)/(J+1)$.
- **Monopoly:** $MR = MC$. Lerner index $L = -1/\varepsilon$.
- **Common mistake:** treating a monopolist as if $p = MC$. Price is set above marginal cost, where demand is elastic.
