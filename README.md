<div align="center">

# 🤖 Robotic Fleet Scheduling — CSP Solver

**Artificial Intelligence & Expert Systems (Fall 2026) • Shahid Beheshti University**

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Paradigm-CSP%20Scheduling-22D3EE?style=for-the-badge" alt="CSP Scheduling" />
  <img src="https://img.shields.io/badge/Search-Backtracking%20%2B%20FC-8A2BE2?style=for-the-badge" alt="Backtracking + FC" />
  <img src="https://img.shields.io/badge/Heuristics-MRV%20%7C%20Degree%20%7C%20LCV-orange?style=for-the-badge" alt="Heuristics" />
  <img src="https://img.shields.io/badge/Sample-Solved-2EA44F?style=for-the-badge" alt="Sample Solved" />
</p>

<p>
  <a href="#-overview">Overview</a> •
  <a href="#-csp-formulation">CSP Formulation</a> •
  <a href="#-implemented-modules">Architecture</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-verification--edge-cases">Verification</a>
</p>

<br/>

<img src="agv_csp_banner.png" alt="Schematic diagram of warehouse AGV scheduling and CSP constraint graph" width="100%" />

</div>

---

## 📌 Overview

A reproducible, contract-safe Python implementation of a **Constraint Satisfaction Problem (CSP)** solver for autonomous warehouse **AGV task assignment and scheduling** (Computer Assignment 2, Dr. Abdous). Given robots, tasks, workstations, and discrete positive time slots, the solver finds a complete, conflict-free assignment `(Robot_ID, Time_Slot)` for every task—or explicitly reports `no_solution` (`None`) when no feasible schedule exists.

### Core Capabilities

| Component | Technique / Rule | Guarantees |
| :--- | :--- | :--- |
| **Input Validation** | `validate_data` schema & type checks | Rejects malformed IDs, duplicates, negatives, non-int slots |
| **Unary Pruning** | Node Consistency (`task.energy <= robot.battery`) | Prunes infeasible `(robot, slot)` pairs before search |
| **Constraint Graph** | Undirected effective conflict graph | Static edges between tasks sharing feasible conflicts |
| **Search Engine** | Backtracking + Forward Checking | Independent per-branch domain copies; clean rollback |
| **Variable Ordering** | `MRV` → `Degree` → original task order | Deterministic fail-first selection |
| **Value Ordering** | `LCV` (preserving domain order on ties) | Minimizes neighbor domain elimination |

---

## 🧩 CSP Formulation

- **Variables ($X$):** Each task `id` in `data["tasks"]`.
- **Domains ($D$):** Ordered Cartesian product of `allowed_robots` (filtered by energy) and `allowed_slots`, preserving input order.
- **Unary Constraint:** `task.energy <= robot.battery` (enforced in `build_csp`).
- **Binary Constraints:** Two tasks conflict if assigned the same `Time_Slot` **and** share either the same `Robot_ID` or the same `station`.
- **Output Contract:** `dict[task_id, tuple[robot_id, time_slot]]` when solved, or `None` (`"status": "no_solution"`) when unsatisfiable.

---

## 🗂️ Implemented Modules

```text
.
├── main.py              # CLI runner, JSON output & --plot hook (unchanged)
├── csp_base.py          # CSP dataclass, validate_data, conflicts, validate_assignment (unchanged)
├── solver.py            # TODO 1–6 implementation (CSP builder, heuristics, FC, backtracking)
├── generator.py         # Synthetic solvable / unsolvable / random warehouse generator
├── visualizer.py        # Matplotlib Gantt chart for robot & station schedules
├── sample.json          # Reference warehouse instance
└── agv_csp_banner.png   # Repository header artwork
```

<details>
<summary><b>Function-Level Responsibilities in <code>solver.py</code> (Click to expand)</b></summary>
<br/>

| Function | Role |
| :--- | :--- |
| `build_csp(data)` | Validates input, builds initial domains, enforces node consistency, constructs static undirected conflict graph |
| `select_unassigned_variable(csp, assignment, domains)` | Selects next variable via MRV, breaks ties by unassigned neighbor degree, then original task order |
| `order_domain_values(csp, var, assignment, domains)` | Ranks values by eliminated unassigned-neighbor options (LCV), keeping existing order on ties |
| `is_consistent(csp, var, value, assignment)` | Checks binary conflicts against already assigned neighbors |
| `forward_checking(csp, var, value, assignment, domains)` | Returns a new domain map with conflicting neighbor values removed, or `None` on wipeout |
| `solve_csp(csp)` | Runs backtracking search and returns the first complete valid assignment or `None` |

</details>

---

## ⚡ Quick Start

### 1. Run on the Sample Instance
```powershell
python main.py sample.json
python main.py sample.json --plot
```

### 2. Run Generator & Edge-Case Checks
```powershell
python -c "from generator import generate_warehouse_data; from solver import build_csp, solve_csp; from csp_base import validate_assignment; [print(m, s, validate_assignment(d, sol) if m!='unsolvable' else sol is None) for m in ('solvable','unsolvable') for s in range(5) for d in [generate_warehouse_data(num_robots=4,num_tasks=6,num_time_slots=4,num_stations=3,seed=s,mode=m)] for sol in [solve_csp(build_csp(d))]]"
```

---

## ✅ Verification & Edge Cases

- **Sample schedule (`sample.json`):** Verified `status: "solved"` with zero robot or station overlaps across time slots in both JSON output and the Gantt chart.
- **Randomized generator suite:** Passed `solvable` and `unsolvable` seeds with `validate_assignment` / `sol is None` checks.
- **Empty / wiped domains:** Empty `allowed_robots` or `allowed_slots`, or energy pruning leaving any task domain empty, immediately returns `None` (`no_solution`) without hardcoding task IDs.