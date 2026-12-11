---
title: Math tools 1: Functions, derivatives, optimization
slug: 01-math-functions-optimization
group: Mathematical tools
order: 1
lecture: Lecture 01 (slides and handout)
summary: Functions, level sets, homogeneity, Euler's theorem, derivatives and Hessians, and the Lagrange and Kuhn-Tucker conditions.
sources: Lecture 01 slides and handout (Econ 6013 AU26). Theorem numbers (A1.19, A2.1 to A2.20) follow the course slides. No worksheet, midterm or problem-set item targets this lecture directly; the Lagrange and Kuhn-Tucker method is used in the consumer-theory pages (for example Midterm 1, Problem 1).
---

## 1. Simple explanation

Economics uses **functions** to describe almost every object in a model. A function takes an input and gives exactly one output. Some examples from the slides:

- **Utility** $u(x)$: how happy a bundle $x$ makes the consumer.
- **Production** $f(x)$: how much output inputs $x$ produce.
- **Demand** $x(p, m)$: how much the consumer buys at prices $p$ and income $m$.
- **Cost** $c(w, q)$: the cheapest way to produce $q$ at input prices $w$.

A function is written $f : D \to R$. The symbol $D$ is the **domain** (the set of allowed inputs) and $R$ is the **range** (the set where outputs live). Many economic functions take a vector as input, so $u : \mathbb{R}^L_+ \to \mathbb{R}$ means "takes a list of $L$ non-negative quantities and returns one number."

## 2. Why it matters

Economic questions are always of the same kind: *Which choice is best? Does an equilibrium exist? Is it unique? How do decisions change when prices change?* Functions give the language for these questions. Derivatives then tell us how the outcome changes, and optimization tells us which choice is best.

## 3. Theorem or key result

:::theorem | Level sets, images and graphs (definitions A1.19 and slide definitions)
- **Level set** of $f$ at value $c$: $L(c) = \{x : f(x) = c\}$. This is the set of inputs that give exactly the same output. For utility it is an **indifference curve**; for production it is an **isoquant**; for cost it is an **isocost** line.
- **Image** of $f$: $I = \{y : y = f(x) \text{ for some } x \in D\}$. It is the set of outputs that are actually reached.
- **Inverse image** of a set $S$: $f^{-1}(S) = \{x : x \in D,\ f(x) \in S\}$.
- **Graph** of $f$: $G = \{(x, y) : x \in D,\ y = f(x)\}$.
:::

:::theorem | Homogeneous function (definition A2.2)
A function $f(x)$ is **homogeneous of degree $k$** if
$$f(tx) = t^{k} f(x) \quad \text{for all } t > 0.$$
A Cobb-Douglas function $f(x_1, x_2) = A x_1^{\alpha} x_2^{\beta}$ with $A, \alpha, \beta > 0$ is an example.
:::

:::theorem | Euler's theorem (theorem A2.7)
$f(x)$ is homogeneous of degree $k$ **if and only if**
$$k f(x) = \sum_{i=1}^{n} \frac{\partial f(x)}{\partial x_i}\, x_i \quad \text{for all } x.$$
:::

:::theorem | Necessary conditions for an interior optimum, one variable (theorem A2.8)
Let $f(x)$ be twice continuously differentiable with one variable. If $f$ reaches a local interior maximum at $x^*$, then
$$f'(x^*) = 0 \ \text{(FONC)} \qquad \text{and} \qquad f''(x^*) \le 0 \ \text{(SONC)}.$$
For a local interior minimum at $\tilde{x}$: $f'(\tilde{x}) = 0$ and $f''(\tilde{x}) \ge 0$.
:::

:::theorem | Lagrange's theorem (theorem A2.16)
Let $f$ and $g_j$, $j = 1, \dots, m$, be continuously differentiable. Let $x^*$ be an interior optimum of $f$ subject to $g_j(x) = 0$. If the gradients $\nabla g_j(x^*)$ are linearly independent, there are unique numbers $\lambda_j^*$ such that
$$\frac{\partial L}{\partial x_i} = \frac{\partial f(x^*)}{\partial x_i} - \sum_{j=1}^{m} \lambda_j^* \frac{\partial g_j(x^*)}{\partial x_i} = 0, \qquad i = 1, \dots, n.$$
:::

:::theorem | Kuhn-Tucker conditions (theorem A2.20)
Let $x^*$ maximize $f(x)$ subject to $g_j(x) \le 0$, $j = 1, \dots, m$. If the gradients of the **binding** constraints at $x^*$ are linearly independent, there is a unique $\lambda^* \in \mathbb{R}^m$ such that
$$\frac{\partial f(x^*)}{\partial x_i} - \sum_{j=1}^{m} \lambda_j^* \frac{\partial g_j(x^*)}{\partial x_i} = 0, \quad \lambda_j^* \ge 0, \quad g_j(x^*) \le 0, \quad \lambda_j^* g_j(x^*) = 0.$$
:::

## 4. Assumptions

:::assumption | Continuously differentiable functions
The derivative results need $f$ to have derivatives. Theorem A2.8 asks for a **twice continuously differentiable** function. Theorem A2.16 asks for **continuously differentiable** functions.
:::

:::assumption | Interior point
Theorems A2.8 and A2.16 apply at an **interior** point $x^*$ of the domain. At a boundary point the FONC $\nabla f = 0$ may fail. This is why the Kuhn-Tucker conditions are needed for constraints such as $x_i \ge 0$.
:::

:::assumption | Linear independence of constraint gradients
The gradients of the constraints that bind at the optimum must be linearly independent. This is a **constraint qualification**. It makes the multipliers $\lambda$ unique. Simply put: no binding constraint can be written as a combination of the others.
:::

## 5. Example

:::example | Example 1: Utility maximization with a log utility (class example, solved step by step)
The class slides set up this problem:
$$\max_{x_1, x_2} \ u(x_1, x_2) = \ln x_1 + \ln x_2 \quad \text{s.t.} \quad p_1 x_1 + p_2 x_2 \le m.$$

**Step 1: Lagrangian.** Write the constraint as $m - p_1 x_1 - p_2 x_2 \ge 0$ and build
$$\mathcal{L} = \ln x_1 + \ln x_2 + \lambda (m - p_1 x_1 - p_2 x_2).$$

**Step 2: Kuhn-Tucker conditions.** These are the slide conditions:
$$\frac{1}{x_1} - \lambda p_1 = 0, \qquad \frac{1}{x_2} - \lambda p_2 = 0 \quad \text{(stationarity: no small feasible change raises utility)}$$
$$p_1 x_1 + p_2 x_2 \le m \quad \text{(primal feasibility)}, \qquad \lambda \ge 0 \quad \text{(dual feasibility)}, \qquad \lambda (m - p_1 x_1 - p_2 x_2) = 0 \quad \text{(complementary slackness)}.$$

**Step 3: Solve.** Utility is increasing, so the budget is spent and $\lambda > 0$. Then complementary slackness gives $p_1 x_1 + p_2 x_2 = m$. From stationarity, $x_1 = \dfrac{1}{\lambda p_1}$ and $x_2 = \dfrac{1}{\lambda p_2}$. Put these into the budget:
$$p_1 \cdot \frac{1}{\lambda p_1} + p_2 \cdot \frac{1}{\lambda p_2} = \frac{2}{\lambda} = m \quad \Rightarrow \quad \lambda = \frac{2}{m}.$$

**Step 4: Answer.**
$$x_1^* = \frac{m}{2 p_1}, \qquad x_2^* = \frac{m}{2 p_2}, \qquad \lambda^* = \frac{2}{m}.$$
Each good receives half of income. The multiplier $\lambda^* = 2/m$ is the value of one more dollar of income.


:::
:::example | Example 2: Euler's theorem check (class example)
For the Cobb-Douglas production $f(x_1, x_2) = A x_1^{\alpha} x_2^{\beta}$, the slides note that $\alpha + \beta = 1$ makes $f$ homogeneous of degree 1. Euler's theorem then says $f(x) = \sum_i \frac{\partial f}{\partial x_i} x_i$: output is exactly paid out to the inputs at their marginal products.
:::

## 9. Quick review

- A **function** maps each input to exactly one output: $f : D \to R$.
- **Level set** $=$ indifference curve (utility), isoquant (production), isocost (cost).
- **FONC** at an interior optimum: gradient $= 0$. **SONC** (max): Hessian $\preceq 0$.
- **Euler:** if $f$ is homogeneous of degree $k$, then $k f = \sum_i f_i x_i$.
- **Kuhn-Tucker:** stationarity, primal feasibility, dual feasibility $\lambda \ge 0$, and $\lambda g = 0$ (complementary slackness).
- **Common mistake:** giving a slack constraint a positive multiplier. If $g_j < 0$ at the optimum, then $\lambda_j = 0$.
- **Multiplier meaning:** $\lambda = \partial V / \partial b$, the value of relaxing the constraint by one unit.
