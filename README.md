# det-mc-sim — a deterministic mixed-criticality RISC-V memory subsystem (simulation only)

One artefact — *the memory subsystem of a mixed-criticality system and the
determinism guarantee it makes* — decomposed into **six independent parts**, then
**combined** and **analyzed**. Every part builds and runs on your desktop through
simulators; the Basys 3 and Pi are used nowhere.

Each part has its own self-contained `GUIDE.md` (structured as To-Do checklists
with diagrams, FSMs, and pseudo-code). Two meta-guides sit on top: one for
**combining** the parts, one for **analysis, plotting, and the academic report**.

## The parts and how they depend on each other

```mermaid
graph TD
    P1["Part 1 — Traffic &amp; Bounds<br/>(Python)"]
    P2["Part 2 — Cache<br/>(SystemVerilog)"]
    P3["Part 3 — DMA<br/>(SystemVerilog)"]
    P4["Part 4 — MMU / Sv39 PTW<br/>(SystemVerilog)"]
    P5["Part 5 — Bandwidth Regulator<br/>(SystemVerilog)"]
    P6["Part 6 — Hypervisor + RTOS + Linux<br/>(C / QEMU)"]
    INT["Integration — SoC wiring + co-simulation"]
    AN["Analysis &amp; Report — figures + LaTeX article"]

    P1 -->|"(σ,ρ) budgets, period"| P5
    P1 -->|"parametric bound D_victim"| AN
    P2 -->|"shared resource"| INT
    P3 -->|"greedy master"| INT
    P4 -->|"isolation / translation"| INT
    P5 -->|"enforcement block"| INT
    P2 -->|"memory port"| P5
    P6 -->|"workload memory trace"| INT
    P4 -.->|"2-stage translation Bao relies on"| P6
    INT -->|"latency / bandwidth CSVs"| AN
```

Solid arrows are data/artefact dependencies; the dashed arrow is a conceptual
one. Parts 1–6 are independently buildable and testable; nothing in a part's
`GUIDE.md` requires another part to be finished first.

## Layered view (what each part *is*)

```
  ┌──────────────────────────────────────────────────────────────────┐
  │  Part 6  SOFTWARE   Bao hypervisor | FreeRTOS guest | Linux guest  │  what is protected
  ├──────────────────────────────────────────────────────────────────┤
  │  Part 4  ISOLATION  MMU / Sv39 two-stage translation              │  how it is separated
  ├──────────────────────────────────────────────────────────────────┤
  │  Part 5  POLICY-HW  bandwidth regulator (enforces Part 1's policy) │  how the rule is enforced
  │  Part 2  RESOURCE   shared cache  ──┐                              │  what is contended
  │  Part 3  MASTER     DMA engine    ──┴── all meet at the memory port│  what creates load
  ├──────────────────────────────────────────────────────────────────┤
  │  Part 1  THEORY     traffic models, shaping, network-calculus bound│  what is provably true
  └──────────────────────────────────────────────────────────────────┘
        Integration glues these into one SoC;  Analysis proves the guarantee.
```

## Suggested order and the build map

```mermaid
graph LR
    A[Part 1] --> B[Part 2] --> C[Part 3] --> D[Part 4] --> E[Part 5] --> F[Part 6] --> G[Integration] --> H[Analysis]
    classDef done fill:#e8f5e9,stroke:#2e7d32;
```

Parts 1–6 may be done in any order or in parallel; Integration needs Parts 2 + 5
(at minimum) plus a trace source (Part 1 or Part 6); Analysis needs Integration.

| # | Part | Folder | Language | Tool |
|---|------|--------|----------|------|
| 1 | Traffic & Bounds | `parts/01-traffic` | Python | numpy / sympy |
| 2 | Cache | `parts/02-cache` | SystemVerilog | Verilator + cocotb |
| 3 | DMA | `parts/03-dma` | SystemVerilog | Verilator + cocotb |
| 4 | MMU / PTW | `parts/04-mmu` | SystemVerilog | Verilator + cocotb |
| 5 | Regulator | `parts/05-regulator` | SystemVerilog | Verilator + cocotb |
| 6 | Hypervisor | `parts/06-hypervisor` | C | QEMU (Bao) |
| — | Combine | `integration/` | mixed | cocotb / Renode |
| — | Report | `analysis/` | Python / LaTeX | matplotlib / TeX |

## The To-Do convention (read once)

Every guide is a checklist. Work top to bottom; each box is one sitting.

- [ ] An **unchecked** box is a task you have not done.
- [x] A **checked** box is done — tick it as you go (these render as checkboxes on
  most Markdown viewers).
- 🎯 marks a **milestone** (a verifiable "definition of done").
- 🧭 marks an **"if you get stuck"** hint.
- Code files (`.sv`, `.py`, `.tex`) are **scaffolds**: interfaces and `TODO`s,
  never the logic. Filling them in is the work; the diagrams and pseudo-code in
  each guide tell you the *shape* of the answer without handing it over.

## Setup

`ENVIRONMENT.md` — the hardware-free toolchain, versions pinned to your guide's
Section 6. This repo reuses your earlier **interference-sandbox** (its C
regulator seeds Part 5; its analyzer seeds the Analysis stage); keep it nearby.
