# Deriving Black-Scholes: From Stochastic Calculus to Risk-Free Pricing

## Table of Contents
1. [Introduction](#introduction)
2. [Stochastic Calculus Foundations](#stochastic-calculus-foundations)
3. [Geometric Brownian Motion](#geometric-brownian-motion)
4. [Ito's Lemma](#itos-lemma)
5. [The Black-Scholes PDE](#the-black-scholes-pde)
6. [Risk-Neutral Pricing](#risk-neutral-pricing)
7. [Solving the Black-Scholes PDE](#solving-the-black-scholes-pde)
8. [The Black-Scholes Formula](#the-black-scholes-formula)
9. [Properties and Interpretation](#properties-and-interpretation)
10. [Extensions and Limitations](#extensions-and-limitations)

---

## Introduction

### The Perfect Market Assumption

In a **perfect market** (the Black-Scholes world), we assume:

1. **No transaction costs**: Trading is frictionless
2. **No arbitrage**: No risk-free profits exist
3. **Continuous trading**: Can trade at any instant
4. **Unlimited borrowing/lending**: At the risk-free rate
5. **No dividends**: Stock pays no dividends (can be relaxed)
6. **Constant volatility**: Stock volatility is known and constant
7. **Log-normal distribution**: Stock prices follow geometric Brownian motion
8. **Complete markets**: Can perfectly hedge all risks

These assumptions create the **idealized world** where we can derive a risk-free price. In reality, XVA adjustments account for violations of these assumptions.

### Historical Context

- **Louis Bachelier (1900)**: First mathematical model of stock prices
- **Kiyoshi Itô (1944)**: Developed Itô calculus
- **Paul Samuelson (1965)**: Geometric Brownian motion for stocks
- **Fischer Black, Myron Scholes, Robert Merton (1973)**: Black-Scholes formula
- **Nobel Prize (1997)**: Scholes and Merton (Black passed away in 1995)

---

## Stochastic Calculus Foundations

### 1. Random Walks and Brownian Motion

#### Simple Random Walk

Consider a discrete random walk: at each time step $\Delta t$, a particle moves:
- Up by $\sqrt{\Delta t}$ with probability $1/2$
- Down by $\sqrt{\Delta t}$ with probability $1/2$

After $N$ steps:
$$
X_N = \sum_{i=1}^N \xi_i \sqrt{\Delta t}
$$

where $\xi_i \in \{-1, +1\}$ with equal probability.

#### Limiting Process: Brownian Motion

As $\Delta t \to 0$ (continuous time), this converges to **Brownian motion** $W(t)$.

**Definition**: A stochastic process $\{W(t) : t \geq 0\}$ is a (standard) Brownian motion if:

1. $W(0) = 0$ (starts at zero)
2. **Independent increments**: For $0 \leq s < t$, $W(t) - W(s)$ is independent of $\{W(u) : u \leq s\}$
3. **Normal increments**: $W(t) - W(s) \sim \mathcal{N}(0, t-s)$
4. **Continuous paths**: $t \mapsto W(t)$ is continuous

#### Key Properties

**Expectation**:
$$
\mathbb{E}[W(t)] = 0
$$

**Variance**:
$$
\text{Var}(W(t)) = \mathbb{E}[W(t)^2] = t
$$

**Covariance**:
$$
\text{Cov}(W(s), W(t)) = \min(s, t)
$$

**Non-differentiability**: Brownian motion is **nowhere differentiable** (!)
$$
\frac{dW(t)}{dt} \text{ does not exist}
$$

**Quadratic variation**: Over interval $[0, T]$:
$$
\lim_{\Delta t \to 0} \sum_{i=0}^{n-1} [W(t_{i+1}) - W(t_i)]^2 = T
$$

This motivates the notation: $(dW)^2 = dt$

### 2. Stochastic Differential Equations (SDEs)

#### Deterministic Differential Equations

Ordinary differential equation:
$$
\frac{dX(t)}{dt} = \mu(X(t), t)
$$

Solution: $X(t) = X(0) + \int_0^t \mu(X(s), s) \, ds$

#### Stochastic Differential Equations

Add random noise via Brownian motion:
$$
dX(t) = \mu(X(t), t) \, dt + \sigma(X(t), t) \, dW(t)
$$

Where:
- $\mu(X, t)$ = **drift** (deterministic trend)
- $\sigma(X, t)$ = **volatility** (random fluctuation)
- $dW(t)$ = increment of Brownian motion

**Integral form**:
$$
X(t) = X(0) + \int_0^t \mu(X(s), s) \, ds + \int_0^t \sigma(X(s), s) \, dW(s)
$$

The second integral is a **stochastic integral** (Itô integral).

#### Stochastic Integration

For deterministic function $f(t)$:
$$
\int_0^t f(s) \, dW(s) = \lim_{n \to \infty} \sum_{i=0}^{n-1} f(t_i) [W(t_{i+1}) - W(t_i)]
$$

Key property:
$$
\mathbb{E}\left[\int_0^t f(s) \, dW(s)\right] = 0
$$

$$
\text{Var}\left(\int_0^t f(s) \, dW(s)\right) = \int_0^t f(s)^2 \, ds
$$

### 3. Itô's Lemma (The Chain Rule for Stochastic Calculus)

#### The Problem

If $X(t)$ satisfies the SDE:
$$
dX = \mu \, dt + \sigma \, dW
$$

What is the SDE for $Y(t) = f(X(t), t)$?

In ordinary calculus:
$$
\frac{dY}{dt} = \frac{\partial f}{\partial t} + \frac{\partial f}{\partial x} \frac{dX}{dt}
$$

But this **doesn't work** for stochastic processes!

#### Taylor Expansion

Consider Taylor expansion of $f(X(t), t)$ to second order:

$$
df = \frac{\partial f}{\partial t} dt + \frac{\partial f}{\partial x} dX + \frac{1}{2} \frac{\partial^2 f}{\partial x^2} (dX)^2 + \ldots
$$

Now substitute $dX = \mu \, dt + \sigma \, dW$:

$$
(dX)^2 = (\mu \, dt + \sigma \, dW)^2 = \mu^2 (dt)^2 + 2\mu\sigma \, dt \, dW + \sigma^2 (dW)^2
$$

**Critical observation** (from quadratic variation):
- $(dt)^2 = 0$ (second order infinitesimal)
- $dt \, dW = 0$ (mixed term vanishes)
- $(dW)^2 = dt$ (!)

Therefore:
$$
(dX)^2 = \sigma^2 \, dt
$$

#### Itô's Lemma

**Theorem** (Itô's Lemma): If $X(t)$ satisfies:
$$
dX = \mu(X, t) \, dt + \sigma(X, t) \, dW
$$

Then for $Y = f(X, t)$:
$$
dY = \left(\frac{\partial f}{\partial t} + \mu \frac{\partial f}{\partial x} + \frac{1}{2} \sigma^2 \frac{\partial^2 f}{\partial x^2}\right) dt + \sigma \frac{\partial f}{\partial x} \, dW
$$

The extra term $\frac{1}{2} \sigma^2 \frac{\partial^2 f}{\partial x^2}$ is the **stochastic correction** that doesn't appear in ordinary calculus!

#### Example: $f(X) = X^2$

Given $dX = \mu \, dt + \sigma \, dW$, find $d(X^2)$.

Using Itô's lemma with $f(x) = x^2$:
- $\frac{\partial f}{\partial x} = 2x$
- $\frac{\partial^2 f}{\partial x^2} = 2$

$$
d(X^2) = 2X \, dX + \frac{1}{2} \cdot 2 \cdot \sigma^2 \, dt = 2X \, dX + \sigma^2 \, dt
$$

Substituting $dX$:
$$
d(X^2) = 2X(\mu \, dt + \sigma \, dW) + \sigma^2 \, dt = (2X\mu + \sigma^2) dt + 2X\sigma \, dW
$$

---

## Geometric Brownian Motion

### Stock Price Dynamics

We model the stock price $S(t)$ using **geometric Brownian motion** (GBM):

$$
\frac{dS}{S} = \mu \, dt + \sigma \, dW
$$

Or equivalently:
$$
dS = \mu S \, dt + \sigma S \, dW
$$

Where:
- $\mu$ = expected return (drift)
- $\sigma$ = volatility
- $W(t)$ = standard Brownian motion

**Interpretation**: The percentage change in stock price has:
- Mean: $\mu \, dt$
- Standard deviation: $\sigma \sqrt{dt}$

### Why Geometric Brownian Motion?

1. **Limited liability**: $S(t) > 0$ always (stock prices can't go negative)
2. **Scale invariance**: Returns are independent of price level
3. **Log-normality**: Log returns are normally distributed
4. **Empirical fit**: Reasonably matches historical data (for short periods)

### Solving the SDE

To find $S(t)$ explicitly, apply Itô's lemma to $\log S$.

Let $X(t) = \log S(t)$. By Itô's lemma with $f(S) = \log S$:
- $\frac{\partial f}{\partial S} = \frac{1}{S}$
- $\frac{\partial^2 f}{\partial S^2} = -\frac{1}{S^2}$

$$
dX = d(\log S) = \frac{1}{S} dS + \frac{1}{2} \cdot \left(-\frac{1}{S^2}\right) \cdot \sigma^2 S^2 \, dt
$$

$$
dX = \frac{1}{S}(\mu S \, dt + \sigma S \, dW) - \frac{1}{2}\sigma^2 \, dt
$$

$$
dX = \left(\mu - \frac{\sigma^2}{2}\right) dt + \sigma \, dW
$$

This is an **arithmetic Brownian motion** with constant coefficients! Integrating:

$$
X(t) - X(0) = \left(\mu - \frac{\sigma^2}{2}\right) t + \sigma W(t)
$$

$$
\log S(t) - \log S(0) = \left(\mu - \frac{\sigma^2}{2}\right) t + \sigma W(t)
$$

**Solution**:
$$
S(t) = S(0) \exp\left[\left(\mu - \frac{\sigma^2}{2}\right) t + \sigma W(t)\right]
$$

### Properties of GBM

**Expectation**:
$$
\mathbb{E}[S(t)] = S(0) e^{\mu t}
$$

(The drift $\mu$ determines expected growth)

**Variance**:
$$
\text{Var}(S(t)) = S(0)^2 e^{2\mu t} (e^{\sigma^2 t} - 1)
$$

**Distribution**: $S(t)$ is log-normally distributed:
$$
\log S(t) \sim \mathcal{N}\left(\log S(0) + \left(\mu - \frac{\sigma^2}{2}\right)t, \sigma^2 t\right)
$$

**Probability density**:
$$
p(S, t) = \frac{1}{S\sigma\sqrt{2\pi t}} \exp\left[-\frac{\left(\log(S/S_0) - (\mu - \sigma^2/2)t\right)^2}{2\sigma^2 t}\right]
$$

---

## The Black-Scholes PDE

### Setup: Pricing a European Call Option

**Payoff at maturity** $T$:
$$
C(S, T) = \max(S - K, 0) = (S - K)^+
$$

Where:
- $S$ = stock price at expiry
- $K$ = strike price
- $C(S, t)$ = option value at time $t$

**Goal**: Find $C(S, t)$ for $t < T$.

### The Hedging Argument (Delta Hedging)

Consider a portfolio $\Pi$ consisting of:
- **Long** 1 option: $+C(S, t)$
- **Short** $\Delta$ shares: $-\Delta S$

Portfolio value:
$$
\Pi = C(S, t) - \Delta S
$$

#### Change in Portfolio Value

Over time $dt$:
- Option value changes: $dC$
- Stock position changes: $-\Delta \, dS$

$$
d\Pi = dC - \Delta \, dS
$$

#### Applying Itô's Lemma to $C(S, t)$

With $dS = \mu S \, dt + \sigma S \, dW$:

$$
dC = \left(\frac{\partial C}{\partial t} + \mu S \frac{\partial C}{\partial S} + \frac{1}{2} \sigma^2 S^2 \frac{\partial^2 C}{\partial S^2}\right) dt + \sigma S \frac{\partial C}{\partial S} \, dW
$$

Substituting into $d\Pi$:

$$
d\Pi = \left(\frac{\partial C}{\partial t} + \mu S \frac{\partial C}{\partial S} + \frac{1}{2} \sigma^2 S^2 \frac{\partial^2 C}{\partial S^2}\right) dt + \sigma S \frac{\partial C}{\partial S} \, dW - \Delta(\mu S \, dt + \sigma S \, dW)
$$

#### Eliminating Risk (Key Insight!)

Choose $\Delta = \frac{\partial C}{\partial S}$ (the option's **delta**). Then:

$$
d\Pi = \left(\frac{\partial C}{\partial t} + \frac{1}{2} \sigma^2 S^2 \frac{\partial^2 C}{\partial S^2}\right) dt
$$

The $dW$ terms cancel! The portfolio is now **riskless** (deterministic).

### No-Arbitrage Condition

A riskless portfolio must earn the risk-free rate $r$:

$$
d\Pi = r \Pi \, dt
$$

Substituting $\Pi = C - \Delta S = C - \frac{\partial C}{\partial S} S$:

$$
\frac{\partial C}{\partial t} + \frac{1}{2} \sigma^2 S^2 \frac{\partial^2 C}{\partial S^2} = r\left(C - S\frac{\partial C}{\partial S}\right)
$$

Rearranging:

$$
\boxed{
\frac{\partial C}{\partial t} + rS\frac{\partial C}{\partial S} + \frac{1}{2}\sigma^2 S^2 \frac{\partial^2 C}{\partial S^2} - rC = 0
}
$$

This is the **Black-Scholes Partial Differential Equation**!

#### Boundary Conditions

**Terminal condition** (at maturity):
$$
C(S, T) = (S - K)^+
$$

**Boundary conditions**:
- As $S \to 0$: $C(S, t) \to 0$ (worthless option)
- As $S \to \infty$: $C(S, t) \to S - Ke^{-r(T-t)}$ (option behaves like stock)

### Key Observations

1. **The drift $\mu$ disappears!** The option price doesn't depend on expected return
2. Only parameters that matter:
   - Current stock price $S$
   - Strike price $K$
   - Time to maturity $T - t$
   - Volatility $\sigma$
   - Risk-free rate $r$
3. This is a **linear PDE** (solvable by Feynman-Kac theorem)

---

## Risk-Neutral Pricing

### The Fundamental Theorem of Asset Pricing

**Theorem**: In a complete, arbitrage-free market, there exists a **risk-neutral measure** $\mathbb{Q}$ (equivalent martingale measure) such that:

$$
C(S, t) = e^{-r(T-t)} \mathbb{E}^{\mathbb{Q}}[(S_T - K)^+ \mid S_t = S]
$$

Where:
- $\mathbb{E}^{\mathbb{Q}}$ = expectation under risk-neutral measure
- Under $\mathbb{Q}$: All assets grow at rate $r$ (risk-free rate)

### Girsanov's Theorem

**Real-world dynamics** (physical measure $\mathbb{P}$):
$$
dS = \mu S \, dt + \sigma S \, dW^{\mathbb{P}}
$$

**Risk-neutral dynamics** (measure $\mathbb{Q}$):
$$
dS = r S \, dt + \sigma S \, dW^{\mathbb{Q}}
$$

Where $W^{\mathbb{Q}}$ is Brownian motion under $\mathbb{Q}$.

The change of measure (Girsanov theorem) shifts the drift from $\mu$ to $r$.

### Solution via Risk-Neutral Expectation

Under $\mathbb{Q}$, the stock price at time $T$ is:

$$
S_T = S_t \exp\left[\left(r - \frac{\sigma^2}{2}\right)(T-t) + \sigma\sqrt{T-t} \, Z\right]
$$

where $Z \sim \mathcal{N}(0, 1)$.

The option price is:
$$
C(S, t) = e^{-r(T-t)} \mathbb{E}^{\mathbb{Q}}[\max(S_T - K, 0)]
$$

This expectation can be computed to yield the Black-Scholes formula!

---

## Solving the Black-Scholes PDE

### Method 1: Change of Variables (Heat Equation)

Transform the Black-Scholes PDE into the heat equation.

**Variable transformation**:
$$
x = \log(S/K), \quad \tau = \frac{1}{2}\sigma^2(T - t)
$$

Let $u(x, \tau) = e^{r(T-t)} C(S, t) / K$. After substitution and algebra, we get:

$$
\frac{\partial u}{\partial \tau} = \frac{\partial^2 u}{\partial x^2} + \left(\frac{2r}{\sigma^2} - 1\right)\frac{\partial u}{\partial x} - \frac{2r}{\sigma^2} u
$$

Further transformation eliminates the first-order term, yielding the **heat equation**:
$$
\frac{\partial v}{\partial \tau} = \frac{\partial^2 v}{\partial x^2}
$$

The heat equation has known solutions via convolution with Gaussian kernel.

### Method 2: Feynman-Kac Formula

**Feynman-Kac Theorem**: The solution to the PDE:
$$
\frac{\partial C}{\partial t} + rS\frac{\partial C}{\partial S} + \frac{1}{2}\sigma^2 S^2 \frac{\partial^2 C}{\partial S^2} - rC = 0
$$

with terminal condition $C(S, T) = h(S)$ is:
$$
C(S, t) = \mathbb{E}^{\mathbb{Q}}\left[e^{-r(T-t)} h(S_T) \mid S_t = S\right]
$$

where $S_T$ evolves under the risk-neutral SDE:
$$
dS = rS \, dt + \sigma S \, dW^{\mathbb{Q}}
$$

### Computing the Expectation

For a call option with $h(S) = (S - K)^+$:

$$
C(S, t) = e^{-r\tau} \mathbb{E}^{\mathbb{Q}}[\max(S_T - K, 0)]
$$

where $\tau = T - t$.

Under $\mathbb{Q}$:
$$
S_T = S e^{(r - \sigma^2/2)\tau + \sigma\sqrt{\tau} Z}, \quad Z \sim \mathcal{N}(0,1)
$$

The payoff is positive when:
$$
S_T > K \iff Z > \frac{\log(K/S) - (r - \sigma^2/2)\tau}{\sigma\sqrt{\tau}} = -d_2
$$

where we define:
$$
d_2 = \frac{\log(S/K) + (r - \sigma^2/2)\tau}{\sigma\sqrt{\tau}}
$$

The expectation becomes:
$$
C = e^{-r\tau} \int_{-d_2}^\infty (S e^{(r - \sigma^2/2)\tau + \sigma\sqrt{\tau} z} - K) \frac{e^{-z^2/2}}{\sqrt{2\pi}} dz
$$

Split into two integrals:
$$
C = S \int_{-d_2}^\infty e^{-\sigma^2\tau/2 + \sigma\sqrt{\tau} z} \frac{e^{-z^2/2}}{\sqrt{2\pi}} dz - Ke^{-r\tau} \int_{-d_2}^\infty \frac{e^{-z^2/2}}{\sqrt{2\pi}} dz
$$

The second integral is $\Phi(d_2)$ where $\Phi$ is the standard normal CDF.

For the first integral, complete the square in the exponent:
$$
-\frac{z^2}{2} + \sigma\sqrt{\tau} z - \frac{\sigma^2\tau}{2} = -\frac{(z - \sigma\sqrt{\tau})^2}{2}
$$

With change of variables $z' = z - \sigma\sqrt{\tau}$:
$$
\int_{-d_2}^\infty e^{-\sigma^2\tau/2 + \sigma\sqrt{\tau} z} \frac{e^{-z^2/2}}{\sqrt{2\pi}} dz = \int_{-d_2 - \sigma\sqrt{\tau}}^\infty \frac{e^{-z'^2/2}}{\sqrt{2\pi}} dz' = \Phi(d_1)
$$

where:
$$
d_1 = d_2 + \sigma\sqrt{\tau} = \frac{\log(S/K) + (r + \sigma^2/2)\tau}{\sigma\sqrt{\tau}}
$$

---

## The Black-Scholes Formula

### European Call Option

$$
\boxed{
C(S, t) = S\Phi(d_1) - Ke^{-r\tau}\Phi(d_2)
}
$$

where:
$$
d_1 = \frac{\log(S/K) + (r + \sigma^2/2)\tau}{\sigma\sqrt{\tau}}
$$

$$
d_2 = d_1 - \sigma\sqrt{\tau} = \frac{\log(S/K) + (r - \sigma^2/2)\tau}{\sigma\sqrt{\tau}}
$$

$$
\tau = T - t \quad \text{(time to maturity)}
$$

$$
\Phi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^x e^{-z^2/2} dz \quad \text{(standard normal CDF)}
$$

### European Put Option

By **put-call parity**:
$$
C - P = S - Ke^{-r\tau}
$$

Therefore:
$$
\boxed{
P(S, t) = Ke^{-r\tau}\Phi(-d_2) - S\Phi(-d_1)
}
$$

### Parameters

- $S$ = current stock price
- $K$ = strike price
- $r$ = risk-free interest rate (continuously compounded)
- $\sigma$ = volatility (standard deviation of log returns)
- $\tau = T - t$ = time to maturity
- $\Phi$ = cumulative standard normal distribution function

### Alternative Forms

**Using normal CDF**:
$$
C = SN(d_1) - Ke^{-r\tau}N(d_2)
$$

**Using forward price** $F = Se^{r\tau}$:
$$
C = e^{-r\tau}[F\Phi(d_1^*) - K\Phi(d_2^*)]
$$

where:
$$
d_1^* = \frac{\log(F/K) + \sigma^2\tau/2}{\sigma\sqrt{\tau}}, \quad d_2^* = d_1^* - \sigma\sqrt{\tau}
$$

---

## Properties and Interpretation

### Interpretation of the Formula

$$
C = \underbrace{S\Phi(d_1)}_{\text{Expected stock receipt}} - \underbrace{Ke^{-r\tau}\Phi(d_2)}_{\text{Expected strike payment}}
$$

- $\Phi(d_2)$ = Risk-neutral probability that option expires in-the-money
- $\Phi(d_1)$ = Delta-adjusted probability (expected stock holdings)

### The Greeks

Derivatives of option price with respect to parameters:

#### Delta ($\Delta$)
**Sensitivity to stock price**:
$$
\Delta = \frac{\partial C}{\partial S} = \Phi(d_1)
$$

For puts: $\Delta_P = \Phi(d_1) - 1 = -\Phi(-d_1)$

**Interpretation**: Number of shares to hold for delta-neutral hedge.

#### Gamma ($\Gamma$)
**Rate of change of delta**:
$$
\Gamma = \frac{\partial^2 C}{\partial S^2} = \frac{\phi(d_1)}{S\sigma\sqrt{\tau}}
$$

where $\phi(x) = \frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ is the standard normal PDF.

**Interpretation**: Curvature of option value; measures hedging error.

#### Vega ($\mathcal{V}$)
**Sensitivity to volatility**:
$$
\mathcal{V} = \frac{\partial C}{\partial \sigma} = S\phi(d_1)\sqrt{\tau}
$$

**Interpretation**: Profit/loss from 1% change in volatility.

#### Theta ($\Theta$)
**Time decay**:
$$
\Theta = \frac{\partial C}{\partial t} = -\frac{S\phi(d_1)\sigma}{2\sqrt{\tau}} - rKe^{-r\tau}\Phi(d_2)
$$

**Interpretation**: Rate of value loss as time passes (usually negative).

#### Rho ($\rho$)
**Sensitivity to interest rate**:
$$
\rho = \frac{\partial C}{\partial r} = K\tau e^{-r\tau}\Phi(d_2)
$$

**Interpretation**: Profit/loss from 1% change in rates.

### Put-Call Parity

For European options on non-dividend paying stock:
$$
C - P = S - Ke^{-r\tau}
$$

**Proof**: Consider two portfolios:
- Portfolio A: 1 call + $Ke^{-r\tau}$ cash
- Portfolio B: 1 put + 1 share

At maturity $T$:
- If $S_T > K$: Both portfolios worth $S_T$
- If $S_T < K$: Both portfolios worth $K$

By no-arbitrage, portfolios have same value today.

### Asymptotic Behavior

**Deep in-the-money** ($S \gg K$):
- $d_1, d_2 \to +\infty$
- $\Phi(d_1), \Phi(d_2) \to 1$
- $C \to S - Ke^{-r\tau}$ (intrinsic value)

**Deep out-of-the-money** ($S \ll K$):
- $d_1, d_2 \to -\infty$
- $\Phi(d_1), \Phi(d_2) \to 0$
- $C \to 0$ (worthless)

**At-the-money** ($S = K$):
$$
d_1 = \frac{\sigma\sqrt{\tau}}{2} + \frac{r\sqrt{\tau}}{\sigma}
$$

$$
C \approx S\left[\Phi(d_1) - \Phi(d_1 - \sigma\sqrt{\tau})\right] \approx S \cdot 0.4 \sigma\sqrt{\tau}
$$

(For small $r$)

### Time Value vs Intrinsic Value

**Intrinsic value**: $(S - K)^+$ (immediate exercise value)

**Time value**: $C - (S - K)^+ \geq 0$ (value of waiting)

For European calls:
$$
\text{Time value} = S[\Phi(d_1) - 1] - Ke^{-r\tau}\Phi(d_2) + K
$$

Maximum time value occurs **at-the-money**.

---

## Extensions and Limitations

### Extensions of Black-Scholes

#### 1. Dividend-Paying Stocks

Continuous dividend yield $q$:
$$
C = Se^{-q\tau}\Phi(d_1) - Ke^{-r\tau}\Phi(d_2)
$$

where:
$$
d_1 = \frac{\log(S/K) + (r - q + \sigma^2/2)\tau}{\sigma\sqrt{\tau}}
$$

Replace $S$ with $Se^{-q\tau}$ (present value of future stock price).

#### 2. Foreign Exchange Options (Garman-Kohlhagen)

For currency options, replace $q$ with foreign interest rate $r_f$:
$$
C = Se^{-r_f\tau}\Phi(d_1) - Ke^{-r_d\tau}\Phi(d_2)
$$

#### 3. Futures Options (Black's Formula)

Option on futures contract with price $F$:
$$
C = e^{-r\tau}[F\Phi(d_1) - K\Phi(d_2)]
$$

where:
$$
d_1 = \frac{\log(F/K) + \sigma^2\tau/2}{\sigma\sqrt{\tau}}
$$

#### 4. American Options

No closed-form solution exists. Must use:
- **Binomial trees** (Cox-Ross-Rubinstein)
- **Finite differences**
- **Monte Carlo** with Longstaff-Schwartz
- **Approximations** (Barone-Adesi, Whaley)

**Key result**: For non-dividend paying stock, American call = European call (never optimal to exercise early).

For American puts, early exercise may be optimal.

### Limitations and Violations

#### Assumptions Violated in Reality

1. **Constant volatility**: Volatility changes over time and with stock price
   - **Volatility smile/skew**: Implied volatility varies with strike
   - **Stochastic volatility models**: Heston, SABR

2. **Log-normal distribution**: Returns have fat tails
   - **Jump diffusion**: Merton's model
   - **Lévy processes**: Variance gamma, NIG

3. **Continuous trading**: Discrete trading leads to hedging errors
   - **Transaction costs**: Leland's model
   - **Discrete hedging**: Gamma costs

4. **No arbitrage**: Markets can be inefficient
   - **Arbitrage bounds**: Price must be between bounds
   - **Put-call parity violations**: Early exercise, different rates

5. **Known parameters**: Must estimate $\sigma$, which is unobservable
   - **Implied volatility**: Back out from market prices
   - **GARCH models**: Time-series forecasting

6. **Perfect markets**: Real markets have frictions
   - **Bid-ask spreads**: Transaction costs
   - **Margin requirements**: Leverage constraints
   - **Short-sale constraints**: Can't always short

### Connection to XVA

Black-Scholes gives the **risk-free price** assuming:
- Perfect collateralization
- No counterparty risk
- No funding costs
- No capital requirements

**XVA adjustments** account for violations:

$$
\text{Real Price} = \text{Black-Scholes Price} + \text{CVA} - \text{DVA} + \text{FVA} + \text{KVA} + \ldots
$$

Where:
- **CVA**: Cost of counterparty default risk
- **DVA**: Benefit of own default (controversial)
- **FVA**: Cost of funding the position
- **KVA**: Cost of regulatory capital

The Black-Scholes formula is the **starting point** for real-world pricing!

---

## Summary

### Key Takeaways

1. **Stochastic calculus** provides the mathematical framework for derivatives pricing
   - Brownian motion models random stock movements
   - Itô's lemma is the chain rule for stochastic processes

2. **Geometric Brownian motion** models stock prices:
   $$dS = \mu S \, dt + \sigma S \, dW$$

3. **Delta hedging** eliminates risk:
   - Portfolio: Long option + Short $\Delta$ shares
   - Choose $\Delta = \frac{\partial C}{\partial S}$ to eliminate randomness

4. **No-arbitrage** implies:
   - Riskless portfolio earns risk-free rate
   - Leads to Black-Scholes PDE
   - The drift $\mu$ cancels out!

5. **Risk-neutral pricing**:
   - Equivalent to solving the PDE
   - Option price = discounted expected payoff under $\mathbb{Q}$
   - All assets grow at risk-free rate under $\mathbb{Q}$

6. **Black-Scholes formula**:
   $$C = S\Phi(d_1) - Ke^{-r\tau}\Phi(d_2)$$
   - Elegant closed-form solution
   - Foundation for derivatives pricing
   - Greeks provide risk sensitivities

7. **Limitations**:
   - Assumes constant volatility (violated in practice)
   - Assumes log-normal returns (fat tails ignored)
   - Assumes perfect markets (no frictions)
   - XVA adjustments correct for real-world imperfections

### The Big Picture

**Black-Scholes World** → Perfect market, risk-free price

**Real World** → Market frictions, XVA adjustments

Understanding Black-Scholes is **essential** for:
- Appreciating where XVA comes from
- Building on the framework
- Recognizing when assumptions break down

The formula revolutionized finance by providing:
- Theoretical foundation for option pricing
- Practical tool for traders
- Framework for risk management

**But**: Real derivatives trading requires going **beyond** Black-Scholes to account for counterparty risk, funding costs, and capital requirements—which is exactly what XVA does!

---

## Appendix: Mathematical Proofs

### A. Proof of Itô's Lemma

Consider $Y = f(X, t)$ where $X$ satisfies $dX = \mu dt + \sigma dW$.

Taylor expansion to second order:
$$
dY = \frac{\partial f}{\partial t} dt + \frac{\partial f}{\partial x} dX + \frac{1}{2}\frac{\partial^2 f}{\partial x^2}(dX)^2 + \frac{1}{2}\frac{\partial^2 f}{\partial t^2}(dt)^2 + \frac{\partial^2 f}{\partial x \partial t} dx \, dt + \ldots
$$

Now:
- $(dt)^2 = 0$ (infinitesimal of higher order)
- $dt \, dW = 0$ (mixed term has expectation zero and vanishes)
- $(dW)^2 = dt$ (quadratic variation of Brownian motion)

Therefore:
$$
(dX)^2 = (\mu dt + \sigma dW)^2 = \sigma^2 (dW)^2 = \sigma^2 dt
$$

Substituting:
$$
dY = \frac{\partial f}{\partial t} dt + \frac{\partial f}{\partial x}(\mu dt + \sigma dW) + \frac{1}{2}\frac{\partial^2 f}{\partial x^2} \sigma^2 dt
$$

$$
dY = \left(\frac{\partial f}{\partial t} + \mu\frac{\partial f}{\partial x} + \frac{1}{2}\sigma^2\frac{\partial^2 f}{\partial x^2}\right) dt + \sigma\frac{\partial f}{\partial x} dW
$$

This is Itô's lemma. $\square$

### B. Verification of Black-Scholes Formula

We verify that $C = S\Phi(d_1) - Ke^{-r\tau}\Phi(d_2)$ satisfies the Black-Scholes PDE.

**Step 1**: Compute $\frac{\partial C}{\partial S}$:
$$
\frac{\partial C}{\partial S} = \Phi(d_1) + S\phi(d_1)\frac{\partial d_1}{\partial S} - Ke^{-r\tau}\phi(d_2)\frac{\partial d_2}{\partial S}
$$

Using $\frac{\partial d_1}{\partial S} = \frac{1}{S\sigma\sqrt{\tau}}$ and $\frac{\partial d_2}{\partial S} = \frac{1}{S\sigma\sqrt{\tau}}$:

$$
\frac{\partial C}{\partial S} = \Phi(d_1) + \frac{\phi(d_1)}{S\sigma\sqrt{\tau}} - \frac{Ke^{-r\tau}\phi(d_2)}{S\sigma\sqrt{\tau}}
$$

Note: $S\phi(d_1) = Ke^{-r\tau}\phi(d_2)$ (can be verified), so:
$$
\frac{\partial C}{\partial S} = \Phi(d_1)
$$

**Step 2**: Compute $\frac{\partial^2 C}{\partial S^2}$:
$$
\frac{\partial^2 C}{\partial S^2} = \phi(d_1) \frac{\partial d_1}{\partial S} = \frac{\phi(d_1)}{S\sigma\sqrt{\tau}}
$$

**Step 3**: Compute $\frac{\partial C}{\partial t}$ (tedious, result is):
$$
\frac{\partial C}{\partial t} = -\frac{S\phi(d_1)\sigma}{2\sqrt{\tau}} - rKe^{-r\tau}\Phi(d_2)
$$

**Step 4**: Verify PDE:
$$
\frac{\partial C}{\partial t} + rS\frac{\partial C}{\partial S} + \frac{1}{2}\sigma^2 S^2\frac{\partial^2 C}{\partial S^2} - rC = 0
$$

Substituting and simplifying (using $S\phi(d_1) = Ke^{-r\tau}\phi(d_2)$):
$$
= -\frac{S\phi(d_1)\sigma}{2\sqrt{\tau}} - rKe^{-r\tau}\Phi(d_2) + rS\Phi(d_1) + \frac{\sigma^2 S \phi(d_1)}{2\sqrt{\tau}} - rS\Phi(d_1) + rKe^{-r\tau}\Phi(d_2)
$$

$$
= 0 \quad \checkmark
$$

The formula satisfies the PDE! $\square$

---

## References

### Classic Papers

1. **Black, F., & Scholes, M. (1973)**. "The Pricing of Options and Corporate Liabilities." *Journal of Political Economy*, 81(3), 637-654.

2. **Merton, R. C. (1973)**. "Theory of Rational Option Pricing." *Bell Journal of Economics and Management Science*, 4(1), 141-183.

3. **Itô, K. (1944)**. "Stochastic Integral." *Proceedings of the Imperial Academy*, 20(8), 519-524.

4. **Bachelier, L. (1900)**. "Théorie de la spéculation." *Annales scientifiques de l'École Normale Supérieure*, 3(17), 21-86.

### Textbooks

5. **Hull, J. C. (2018)**. *Options, Futures, and Other Derivatives* (10th ed.). Pearson.

6. **Shreve, S. E. (2004)**. *Stochastic Calculus for Finance II: Continuous-Time Models*. Springer.

7. **Björk, T. (2009)**. *Arbitrage Theory in Continuous Time* (3rd ed.). Oxford University Press.

8. **Karatzas, I., & Shreve, S. E. (1991)**. *Brownian Motion and Stochastic Calculus* (2nd ed.). Springer.

9. **Wilmott, P. (2006)**. *Paul Wilmott on Quantitative Finance* (2nd ed.). Wiley.

### Advanced Topics

10. **Harrison, J. M., & Kreps, D. M. (1979)**. "Martingales and Arbitrage in Multiperiod Securities Markets." *Journal of Economic Theory*, 20(3), 381-408.

11. **Girsanov, I. V. (1960)**. "On Transforming a Certain Class of Stochastic Processes by Absolutely Continuous Substitution of Measures." *Theory of Probability & Its Applications*, 5(3), 285-301.

12. **Feynman, R. P., & Hibbs, A. R. (1965)**. *Quantum Mechanics and Path Integrals*. McGraw-Hill.

---

*This document provides a complete derivation of Black-Scholes from first principles, suitable for quantitative analysts, researchers, and students of mathematical finance.*
