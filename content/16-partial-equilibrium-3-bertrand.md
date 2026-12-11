---
title: Partial equilibrium 3: Bertrand competition and monopolistic competition
slug: 16-partial-equilibrium-3-bertrand
group: Partial equilibrium
order: 16
lecture: Lecture 16 (slides, October 27, 2026)
summary: Bertrand price competition with homogeneous products and why price equals marginal cost, the Bertrand paradox, differentiated-product pricing, and monopolistic competition with free entry.
sources: Lecture 16 slides "Partial Equilibrium 3" (Econ 6013 AU26). Worksheet 9 (Cournot and Bertrand, with its provided solution). Concept checks have generated solutions.
---

## 1. Simple explanation

In **Bertrand competition**, firms choose prices, not quantities. With identical products, consumers buy from the lowest-price seller. So a firm that charges slightly less than its rival takes the whole market. This pushes the equilibrium price down to marginal cost. With **differentiated products**, a firm keeps some customers even when its price is higher, so it can set a markup. In **monopolistic competition**, many firms sell differentiated products and can enter freely.

## 2. Why it matters

The Bertrand result shows that the strategic variable changes the outcome. It also shows that a market with only two firms can be competitive if the products are identical and firms set prices. Differentiated-product pricing is widely used in empirical industrial organization, for example to recover markups and to simulate mergers.

## 3. Theorem or key result

:::theorem | Bertrand duopoly (Assumptions and demand)
Two firms sell a homogeneous good with marginal cost $c > 0$ and no fixed costs. Either firm can meet all demand, and consumers buy from the cheapest firm (ties split equally). Market demand is $D(p) = \max\{\alpha - \beta p, 0\}$ with $\alpha > \beta c$ and $\beta > 0$.
:::

:::theorem | Bertrand-Nash equilibrium
The unique pure-strategy equilibrium is $p_1^* = p_2^* = c$. Total sales are $Q^* = D(c) = \alpha - \beta c$, each firm sells $D(c)/2$, and both earn zero economic profit.
:::

:::theorem | Why the equilibrium is unique
- No firm can earn negative profit in equilibrium, because it can set a high price and sell nothing.
- If both prices are above $c$ and equal, either firm can undercut slightly and take the market.
- If one firm charges $c$ and the other charges more, the lower-price firm can raise its price slightly and still capture demand.
- So the only equilibrium is $p_1 = p_2 = c$.
:::

:::theorem | Differentiated-product Bertrand first-order condition
For a single-product firm choosing its price, the first-order condition implies
$$p_j - mc_j = -\frac{q_j(p)}{\partial q_j(p) / \partial p_j}.$$
So the markup depends on the own-price elasticity of demand. Estimated demand therefore lets researchers recover markups and marginal costs.
:::

:::theorem | Monopolistic competition (long run)
Each variety faces a downward-sloping demand. Firms set price where marginal revenue equals marginal cost in the short run. Because close substitutes can be produced at the same cost, positive long-run profit attracts entry. In long-run equilibrium every active firm earns zero profit.
:::

## 4. Assumptions

:::assumption | Homogeneous products, identical costs, no capacity limits
These are the assumptions behind the Bertrand paradox. Relaxing any one of them, such as by differentiating the product or adding a capacity constraint, can sustain a positive markup.
:::

:::assumption | Simultaneous price setting
Both firms set prices at the same time and each supplies all demand at its price.
:::

:::assumption | Differentiated demand
The differentiated-product model assumes each firm's demand falls with its own price and rises with rivals' prices, and that demand for a variety is zero at a finite choke price.
:::

## 5. Example

:::example | Example 1: Undercutting (slides)
Market demand is $D(p) = 100 - p$, and both firms have marginal cost 10. Suppose both charge $p = 40$. Each sells 30 units and earns $\Pi_j = (40 - 10) \cdot 60/2 = 900$. If firm 1 cuts its price to 39, it serves the whole market, with $\Pi_1 = (39 - 10)(61) = 1769$. So $(40, 40)$ is not a Nash equilibrium. At $(10, 10)$, neither firm can profitably deviate.
:::

:::example | Example 2: Differentiated-product pricing (slides)
Two firms have demands $q_1 = 60 - 2p_1 + p_2$ and $q_2 = 60 - 2p_2 + p_1$, with constant marginal cost $c = 10$. Firm 1 maximizes $(p_1 - 10)(60 - 2p_1 + p_2)$. Its first-order condition is $80 - 4p_1 + p_2 = 0$, so $BR_1(p_2) = 20 + p_2/4$. By symmetry $p_1^* = p_2^* = 80/3$, each firm sells $100/3$, and each earns $\Pi^* = \dfrac{5000}{9}$. Differentiation keeps the price above marginal cost even with price competition.
:::

:::example | Concept check: Price competition (slides, generated solution)
Question: Two firms sell homogeneous products with identical marginal cost and no capacity constraints. Which change can allow a positive equilibrium markup? (1) More consumers enter the market. (2) Products become differentiated. (3) Firms can produce at any scale. (4) Consumers always buy from the cheaper seller.

---solution (generated, please check)---
Answer 2. Differentiation means each firm keeps some demand even at a higher price, so it can charge above cost. More consumers (1) or any scale (3) does not change the undercutting incentive. Answer 4 describes the identical-product case that drives price to cost.
:::

:::example | Concept check: Cournot versus Bertrand (slides, worked example)
Suppose $p = 100 - Q$ and $c = 10$ with two identical firms. Under Cournot, $q_1 = q_2 = 30$, $p = 40$, and each earns 900. Under Bertrand, $p_1 = p_2 = 10$, $Q = 90$, and each earns 0. The strategic variable changes the outcome, even though demand and costs are the same.
:::

## 6. Worksheet practice

:::ws | Worksheet 9, Problem 1: Cournot and Bertrand with identical firms
Consider two identical firms producing a homogeneous good. Market inverse demand is $p(Q) = 90 - Q$, $Q = q_1 + q_2$. Each firm has constant marginal cost $c = 30$ and no fixed costs.
(a) Under simultaneous quantity choice, derive firm 1's best-response function.
(b) Find the Cournot-Nash equilibrium quantities, price, and profit of each firm.
(c) Under simultaneous price choice (lower price takes the market; equal prices split demand), find the Bertrand-Nash equilibrium prices, total output, and profit. Explain why neither firm wants to deviate.
(d) Compare the two outcomes and explain why they differ.

---solution---
**(a)** $\pi_1 = (90 - q_1 - q_2 - 30) q_1 = (60 - q_1 - q_2) q_1$. The interior condition is $60 - 2q_1 - q_2 = 0$, so $BR_1(q_2) = \max\{0, (30 - q_2)/2\}$.

**(b)** By symmetry $q_1^* = q_2^* = q^*$, so $q^* = (30 - q^*)/2$, giving $q^* = 20$. Total output is $Q^* = 40$, price is $p^* = 50$, and each firm earns $\pi^* = (50 - 30)(20) = 400$.

**(c)** With identical products and identical constant costs, $p_1^* = p_2^* = c = 30$. Total demand is $90 - 30 = 60$, split equally, so each firm sells 30 and earns $(30 - 30)(30) = 0$. A higher price loses all customers and earns zero. A lower price sells below cost and loses money. So neither firm gains by deviating.

**(d)** Under Cournot, firms restrict output, so price is above cost and profits are positive. Under Bertrand, a firm that undercuts its rival takes the whole market, so price falls to marginal cost and profit is eliminated.

| | Cournot | Bertrand |
|---|---|---|
| Price | 50 | 30 |
| Total output | 40 | 60 |
| Profit per firm | 400 | 0 |
:::

## 7. Midterm practice

No midterm item in the provided files is labeled as Lecture 16 material.

## 8. Assignment / problem-set practice

Problem Set 4 (all four problems) is placed on the [Partial equilibrium 4](17-partial-equilibrium-4-welfare.html) page.

## 9. Quick review

- **Bertrand, identical products:** $p = c$ and zero profit. Undercutting is always profitable above cost.
- **Bertrand, differentiated products:** $p - mc = -q/(\partial q/\partial p)$. Positive markups are possible.
- **Cournot versus Bertrand:** same demand and costs, different strategic variable, different outcome.
- **Monopolistic competition:** downward-sloping demand per variety. Free entry drives long-run profit to zero.
- **Common mistake:** assuming two firms always give a markup. With identical products and price competition, they do not.
