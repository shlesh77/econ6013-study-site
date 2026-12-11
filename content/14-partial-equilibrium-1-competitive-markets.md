---
title: Partial equilibrium 1: Competitive markets and short- and long-run equilibrium
slug: 14-partial-equilibrium-1-competitive-markets
group: Partial equilibrium
order: 14
lecture: Lecture 14 (slides, October 20, 2026)
summary: Perfect competition as a benchmark, market demand and supply, short-run and long-run competitive equilibrium with free entry and exit, and the start of monopoly.
sources: Lecture 14 slides "Partial Equilibrium 1" (Econ 6013 AU26). Example 4.1 to 4.3 are the slide examples. Worksheet 8 (monopoly) is placed on the Partial equilibrium 2 page. The concept checks have generated solutions.
---

## 1. Simple explanation

In **perfect competition** every buyer and seller takes the market price as given. Each consumer maximizes utility subject to a budget constraint, and each firm maximizes profit subject to its technology. A **market equilibrium** is a price at which total demand equals total supply. In the **short run** the number of firms is fixed. In the **long run** firms can enter and exit, so active firms earn zero economic profit.

## 2. Why it matters

Partial equilibrium studies one market, holding the prices of other goods fixed. Competition is the benchmark for judging other market structures. Later pages compare Cournot, Bertrand and monopoly outcomes with this benchmark. The competitive outcome is also the one that is efficient, which is why it matters for policy.

## 3. Theorem or key result

:::theorem | Market demand and supply
Market demand is $q^d(p) \equiv \sum_{i \in I} q_i(p, p_{-}, y_i)$, the sum of individual demands. Market supply in the short run is $q^s(p) \equiv \sum_{j \in J} q_j(p, w)$ for the $J$ existing firms.
:::

:::theorem | Short-run equilibrium
A price $p^*$ is a short-run equilibrium if $q^d(p^*) = q^s(p^*)$. Each buyer buys its optimal amount at $p^*$, each firm sells its profit-maximizing output at $p^*$, and no agent has an incentive to change behavior.
:::

:::theorem | Long-run competitive equilibrium
With free entry and exit and replicable technology, two conditions characterize equilibrium for identical firms:
1. **Market clearing:** $q^d(\hat{p}) = \hat{J} \, q_j(\hat{p})$.
2. **Zero profit:** $\pi_j(\hat{p}) = 0$ for each active firm.
:::

:::theorem | Profit maximization in the short run (Example 4.1, slides)
A firm with $q = x^{\alpha} k^{1-\alpha}$, $0 < \alpha < 1$, and fixed capital $k$ chooses variable input $x$ to maximize $p x^{\alpha} k^{1-\alpha} - w_x x - w_k k$. The optimal input is $x^* = k \left(\dfrac{\alpha p}{w_x}\right)^{1/(1-\alpha)}$. Short-run supply is $q_j(p) = k \left(\dfrac{\alpha p}{w_x}\right)^{\alpha/(1-\alpha)}$, and maximum profit is $\pi_j(p) = (1-\alpha) p \, q_j(p) - w_k k$.
:::

## 4. Assumptions

:::assumption | Price taking
Buyers and sellers take prices as given. No single agent affects the price.
:::

:::assumption | Free entry and exit (long run)
Entry and exit are free, and each firm can replicate the same technology. Without this, long-run profits need not be zero.
:::

:::assumption | Strict monotonicity and well-behaved demand
Demands are assumed to be well defined (utility maximization gives a unique demand), and market demand is homogeneous of degree zero in all prices and incomes.
:::

## 5. Example

:::example | Example 4.2: Long-run equilibrium with a linear demand curve (slides)
Inverse market demand is $p = 39 - 0.009q$, so $q^d(p) = (39 - p)/0.009$. A representative firm has long-run profit $\pi_j(p) = p^2 - 2p - 399$. By Hotelling's lemma, its supply is $q_j(p) = 2p - 2$, for $p > 1$.

Zero profit requires $\hat{p}^2 - 2\hat{p} - 399 = 0$, which factors as $(\hat{p} - 21)(\hat{p} + 19) = 0$. So $\hat{p} = 21$. At this price each firm supplies $q_j = 2(21) - 2 = 40$. Market demand is $q^d(21) = 18/0.009 = 2000$. Market clearing gives $2000 = \hat{J}(40)$, so $\hat{J} = 50$ firms.
:::

:::example | Example 4.3: Constant returns to scale and the number of firms (slides)
Take $\alpha = 1/2$, $w_x = 4$, and $w_k = 1$. Then $\pi_j(p, k) = \dfrac{p^2 k}{16} - k$ and $q_j = \dfrac{pk}{8}$. Market demand is $q^d(p) = 294/p$.

Zero profit for $k > 0$ requires $\hat{p}^2 / 16 - 1 = 0$, so $\hat{p} = 4$. Market clearing gives $294/4 = \hat{J}(4\hat{k}/8)$, so $\hat{J}\hat{k} = 147$. At $\hat{p} = 4$, every $k > 0$ gives zero profit. Only the product $\hat{J}\hat{k}$ is determined, not the number of firms or their size.
:::

:::example | Concept check: Competitive equilibrium (slides, generated solution)
Question: In a perfectly competitive industry, firms earn positive economic profits in the short run. Which statement is correct?

---solution (generated, please check)---
Answer 3. Positive profits can exist in a short-run equilibrium, because the number of firms is fixed. Entry drives profit to zero only in the long run. Answer 1 is wrong, since a market can be in equilibrium with positive profit. Answer 2 is wrong, since a competitive firm produces where $p = MC$, and $p > MC$ is not required. Answer 4 is wrong, since firms do not all exit immediately; exit happens when profit is negative in the long run.
:::

:::example | Concept check: Long-run equilibrium (slides, generated solution)
Question: In Example 4.3 the production function has constant returns to scale. In the long-run equilibrium, which variable is not uniquely determined? (1) market price, (2) total market output, (3) number of firms, (4) total quantity demanded.

---solution (generated, please check)---
Answer 3, the number of firms. The price is $\hat{p} = 4$, and total output and total demand are also fixed. Only the product $\hat{J}\hat{k}$ is pinned down, so the number of firms cannot be determined separately from firm size.
:::

## 6. Worksheet practice

No worksheet item is placed on this page. Worksheet 8 (monopoly) is on the [Partial equilibrium 2](15-partial-equilibrium-2-cournot.html) page.

## 7. Midterm practice

No midterm item in the provided files is labeled as Lecture 14 material.

## 8. Assignment / problem-set practice

Problem Set 4 (all four problems, with provided solutions) is placed on the [Partial equilibrium 4](17-partial-equilibrium-4-welfare.html) page.

## 9. Quick review

- **Competitive equilibrium:** $q^d(p^*) = q^s(p^*)$ in the short run. Long run adds zero profit, $\pi_j = 0$.
- **Short-run supply** in Example 4.1: $q_j(p) = k(\alpha p / w_x)^{\alpha/(1-\alpha)}$.
- **Constant returns to scale** do not pin down the number of firms; only total output is determined.
- **Common mistake:** assuming a firm with positive short-run profit will stay in the market forever. Entry removes profit only in the long run.
