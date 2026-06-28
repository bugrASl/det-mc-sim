# ENVIRONMENT.md — the hardware-free toolchain

Everything runs on your desktop. No FPGA, no Pi. Versions follow your guide's
Section 6. A pinned Ubuntu 22.04/24.04 container (Distrobox/Toolbx or Docker) is
the smoothest path.

## Part 1 — Traffic & Bounds (Python)
- Python 3.10+, `numpy`, `matplotlib`, **`sympy`** (for the parametric bounds).
- Free reference: Le Boudec & Thiran, *Network Calculus* —
  <https://leboudec.github.io/netcal/>. Optional cross-check tools (Python):
  **panco** (<https://github.com/anne-bou/panco>) and **Saihu**.

## Parts 2–5 — RTL (SystemVerilog, simulated)
- **Verilator 5.026+** (build from source; 4.106/4.108 are known-bad).
- **cocotb 1.9+**, **cocotbext-axi**, **cocotb-bus** (Python AXI BFMs).
- **GTKWave** or **Surfer** for the `.fst` waveforms (FST, not VCD).
- Reference RTL to *study, not copy*: `openhwgroup/cva6` (`mmu.sv`, `ptw.sv`),
  `pulp-platform/idma`, `pulp-platform/axi_llc`, `pulp-platform/culsans`,
  `pulp-platform/axi_rt`. RISC-V specs are in your project files.
- A shared cocotb testbench template + Makefile live in `parts/common/`.

## Part 6 — Hypervisor + RTOS + Linux (C, emulated)
- **QEMU 9.x/10.x** with `qemu-system-riscv64` (`riscv64-softmmu`); H-extension
  is merged.
- **`bao-project/bao-demos`** (`linux+freertos` on `qemu-riscv64-virt`),
  **`bao-project/bao-hypervisor`**, **`bao-project/bao-helloworld`**.
- RISC-V toolchains `riscv64-unknown-elf-` and `riscv64-linux-gnu-` (bao-demos
  fetches these). Free book: *Mastering the FreeRTOS Real-Time Kernel*.

## Integration & co-simulation
- **Renode 1.16.x** + **`antmicro/renode-verilator-integration`** +
  **`antmicro/renode-dpi-examples`** for the co-sim stretch path.
- The recommended integration path is trace-driven and needs only
  Verilator + cocotb + Python.

## Analysis & report
- `matplotlib` for figures (reuse the interference-sandbox analyzer).
- A LaTeX toolchain (TeX Live, or Overleaf) — IEEEtran or LIPIcs class.
