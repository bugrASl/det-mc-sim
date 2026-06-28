# Part 1 — Traffic & Bounds (Python)

**What it is:** the theory/policy layer. Generate traffic, shape/police it, and
*prove* worst-case delay/backlog bounds with network calculus — ending in a
parametric bound `D_victim(budget, period, n, L_mem)` for regulated memory.
**Why independent:** pure Python, no other part required.
**Scaffolds:** `src/arrival.py`, `src/regulators.py`, `src/bounds.py`,
`src/parametric.py`. **Deps:** `numpy`, `sympy`.

## Data flow

```mermaid
flowchart LR
    GEN["Arrival models<br/>periodic · Poisson · ON/OFF<br/>(arrival.py)"] --> POL["Policer / Shaper<br/>token / leaky bucket<br/>(regulators.py)"]
    POL --> SCH["Scheduler<br/>strict-prio · WRR · DRR<br/>(regulators.py)"]
    SCH --> SRV(("Shared server<br/>rate-latency (R,T)"))
    SRV --> MEAS["Measure<br/>delay / backlog"]
    GEN -. "arrival curve α=(σ,ρ)" .-> NC["Network calculus<br/>bounds.py · parametric.py"]
    SRV -. "service curve β=(R,T)" .-> NC
    NC --> BND["Provable bound<br/>D = T + σ/R  →  D_victim(...)"]
    MEAS -. "sanity: measured ≤ bound" .-> BND
```

## The one picture network calculus rests on

```
  data
   ^                         α(t)=ρt+σ  (arrival curve)
   |                      .-'
   |                   .-'        β(t)=R·(t−T)  (service curve)
   |                .-'        _.-''
 σ |...........__.-'       _.-''
   |        .-'        _.-''     ┌───────────────────────────────┐
   |     .-'       _.-''        │ backlog bound = max VERTICAL gap│
   |  .-'      _.-''            │ delay  bound  = max HORIZONTAL  │
   |.'     _.-''   <--delay-->  └───────────────────────────────┘
   +------T-------------------------------> t
   Implement the GEOMETRY (the two gaps); the closed forms fall out.
```

## To-Do

### Arrivals (`arrival.py`)
- [ ] Periodic source: a unit every `interval` ticks. 🎯 **M-A1a** long-run rate correct.
- [ ] Poisson (Bernoulli-per-tick) source; document Bernoulli vs Poisson choice.
- [ ] ON/OFF two-state Markov source; derive its mean rate from the stationary ON probability and check it.
- [ ] Helper returning the cumulative arrival `R(t)` as a numpy array (you need it for curves).

### Policers, shapers, schedulers (`regulators.py`)
- [ ] Token bucket — pseudo-code:
  ```text
  per tick:
      tokens = min(b, tokens + r)        # replenish
  on a unit of work:
      if tokens >= 1:  tokens -= 1; ADMIT     # conformant
      else:            # SHAPER: queue & retry ;  POLICER: drop
  ```
  (Identical in shape to the C regulator you already wrote — `tokens` ↔ `budget`.)
- [ ] Leaky-bucket **shaper** (delays non-conformant) and **policer** (drops); compare their behaviour on the *same* input. 🎯 **M-A2** shaped output is (r,b)-conformant.
- [ ] Strict-priority and weighted-round-robin schedulers.
- [ ] Deficit round robin — pseudo-code:
  ```text
  each round, for each backlogged flow i:
      deficit[i] += quantum[i]
      while head(i) and size(head(i)) <= deficit[i]:
          serve head(i);  deficit[i] -= size(head(i))
      if queue[i] empty:  deficit[i] = 0
  ```
  🎯 **M-A3** DRR splits a saturated server in the weight ratio.

### Numeric bounds (`bounds.py`)
- [ ] `(σ,ρ)` arrival curve and `(R,T)` rate-latency service curve as functions.
- [ ] `delay_bound` (horizontal gap), `backlog_bound` (vertical gap), `output_arrival_curve`. 🎯 **M-A4** delay matches `T + σ/R`.
- [ ] Comparison figure: victim + aggressors through each scheduler; plot measured delay with the analytical bound overlaid (reuse the interference-sandbox analyzer style).

### Parametric bounds (`parametric.py`, `sympy`)
- [ ] Symbolic single-flow bounds (anchor) — must match `bounds.py` numerically. 🎯 **M-A5**
- [ ] Pay-Bursts-Only-Once: convolve two rate-latency servers, prove `D_e2e ≤ D₁+D₂`. 🎯 **M-A6**
- [ ] Residual service under cross-traffic `(ρ_x, σ_x)`: derive residual `(R',T')` and the **stability condition** (the admission test). 🎯 **M-A7**
- [ ] Payoff: assemble `D_victim(budget, period, n, L_mem)` and the budget design rule; show it upper-bounds the interference-sandbox measurements. 🎯 **M-A8**
- [ ] (stretch) DRR service curve from Boyer et al. 2012 / Tabatabaee–Le Boudec 2022.

## Read first
Le Boudec & Thiran §1.2–1.4; Shreedhar & Varghese 1996 (DRR); Bouillard, Boyer &
Le Corronc, *Deterministic Network Calculus* (2018); Yun et al., MemGuard 2013.

## 🧭 If you get stuck
- Keep **everything in tick units** (one tick = one transaction time); never mix
  fluid and discrete.
- Residual latency sanity check: as `σ_x, ρ_x → 0` it must collapse to `(R,T)`.
- A `division-by-zero` in the residual *is* the stability condition `ρ_x < R`
  speaking — read the singularity as physics.
- Bound far above the RR measurement is **expected** (the residual bound assumes
  adversarial priority); quantify the gap — it is the slack RR's fairness buys.

## Connects to
The `(σ,ρ)` parameters become the **budget/period** CSRs that **Part 5** enforces;
`D_victim(...)` is the curve **Analysis** overlays against the measured CDF.
