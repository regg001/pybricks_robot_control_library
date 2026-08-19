# Pybricks Robot Control Library

A reusable PID-based motion control library for LEGO SPIKE Prime / Pybricks robots, built for FIRST LEGO League.

![Python](https://img.shields.io/badge/Python-Pybricks-orange)
![PID](https://img.shields.io/badge/Control-PID-blue)
![FLL](https://img.shields.io/badge/FIRST%20LEGO%20League-2026--2027-green)

## Overview

This is the motion control system for my FLL team's 2026–2027 season robot, a full rewrite from the previous season's codebase, built around independently-tunable PID control for straight driving and three distinct turn types, plus a persistent competition telemetry logger. As of this season it's been used in practice, scrimmage, and one unofficial competition, with noticeably better consistency than the prior season's system that made it to the FIRST World Championship.

What's here isn't just the library. It's paired with a 61-cell teaching notebook I wrote to train my team on *why* the code works — deriving P, I, and D from first principles with live simulations, then rebuilding the real `turn_tank()` method stage-by-stage (P-only → P+D → full PID) so the math and the production code are never presented as separate things.

## What's in the Library

**`robot.py`** — the core `Robot` class:
- **Straight-line driving** (`straight()`) with PID heading correction, acceleration/deceleration ramp zones, and an integral clamp to prevent windup
- **Three independently-tuned turn types**, because a single gain set doesn't behave the same way across different turn geometries:
  - `turn_point()` — in-place point turn (both wheels counter-rotating)
  - `turn_pivot()` — pivot turn (one wheel stationary)
  - `turn_curve()` — arc turn with a configurable inner/outer wheel speed ratio
- **Diagnostic report card system** (`log_result()`, `print_diagnostic_report()`) — every move logs its target, final error, and peak motor load; end-of-run reports flag directional bias, high mechanical load, and low battery automatically
- **Attachment motor control** — angle-based, stall-based, and torque-limited movement modes for scoring mechanisms

**`blackbox.py`** — a persistent run logger that survives power cycles:
- Writes both a human-readable `.txt` log and a structured `.csv` (importable into Excel/Sheets) on every run
- Captures battery voltage and peak motor load per move automatically.
- `session_summary()` gives an at-a-glance table between runs at competition — no laptop required to read it off the hub

## A Real Bug, Documented

`turn_curve()`'s changelog (kept in the code, not just commit history) documents a genuine control bug and its fix: turn direction was originally re-evaluated every loop iteration, which meant that if the robot overshot and its error crossed zero mid-turn, the "outer" and "inner" wheel roles would instantly flip — preventing small curve turns from ever settling. The fix locks the turn direction once, before the loop starts. This is exactly the kind of debugging story that's more valuable in an interview than a clean success would be.

## Teaching Notebook

`notebooks/pid_theory_teaching_notebook.ipynb` builds PID control from the ground up using live simulations, then explicitly rebuilds `turn_tank()` stage-by-stage so the theory and the real code are the same artifact:

1. **P, I, and D in isolation** — why P alone oscillates and leaves steady-state error, why D dampens oscillation but not steady-state error, why I eliminates it (with a worked-by-hand integral example)
2. **Continuous math → discrete 10ms loop** — how the textbook PID formula becomes the actual `while` loop in `robot.py`
3. **Tuning theory and a recipe** — a concrete "adjust this gain, expect this symptom" tuning process
4. **Dead zones and floor values** — why real motors need non-PID corrections (static friction) that the math alone doesn't capture
5. **Sensor fusion** — the complementary filter blending a noisy sensor with a drifting one, and why it's used over a full Kalman filter here
6. **Reliability statistics** — computing a consistency score (σ) by hand and explaining the two different "reliability numbers" `print_diagnostic_report()` reports
7. **Step-by-step rebuild** — `turn_tank()` reconstructed from scratch: P-only → +D → +I (full PID) → the real version with dead zone, floor, speed cap, and the `stable_count` settle condition

<p align="center">
  <img src="images/pid_comparison.png" width="650" alt="P-only vs P+D vs full PID heading error over time, from the teaching notebook">
</p>

<p align="center">
  <img src="images/kalman_sensor_fusion.png" width="650" alt="Complementary filter blending a noisy sensor with a drifting one">
</p>


## Repo Structure

```
pybricks-robot-control/
├── README.md
├── requirements.txt
├── src/
│   ├── robot.py                 # Core Robot class — PID motion control
│   └── blackbox.py              # Persistent competition telemetry logger
├── examples/
│   ├── run_example.py           # Full mission using Robot + attachment moves
│   ├── read_log.py              # Post-competition log review
│   └── pull_blackbox.py         # Pull blackbox.csv off the hub with a timestamp
├── notebooks/
│   └── pid_theory_teaching_notebook.ipynb
└── images/
    ├── pid_comparison.png
    └── kalman_sensor_fusion.png
```

## How to Run

**The library itself** requires a Pybricks-flashed LEGO SPIKE Prime hub — it's not runnable on a normal computer, since it depends on `pybricks.hubs`, `pybricks.pupdevices`, etc. To use it:

```python
from robot import Robot, Port
from blackbox import BlackBox

bot = Robot()
box = BlackBox(bot.hub)

box.start_run("Mission 1", speed=400)
bot.gyro_reset()
bot.straight(475, 400, 0)
bot.turn_point(45)
# ...
box.save(bot.report_card)
```

**The teaching notebook** runs standalone on any computer — no robot hardware required, since it simulates a simplified drivetrain in software:

```bash
git clone https://github.com/regg001/pybricks-robot-control.git
cd pybricks-robot-control
pip install -r requirements.txt
jupyter notebook notebooks/pid_theory_teaching_notebook.ipynb
```

## Tech Stack

`Python` (Pybricks/MicroPython) · `pybricks.hubs` / `pybricks.pupdevices` / `pybricks.robotics` · PID control theory · Complementary filter (sensor fusion) · `NumPy` · `matplotlib` (teaching notebook simulations)


## Author

**Reginal Supoint** — developed the core library and teaching notebook, with contributions from FRC/FLL teammates under his mentorship. Fabrication & Strategy Lead, Energy Tech High School FIRST Robotics Competition team (since 2021); FLL Robotics Coach, Classover.
[LinkedIn](https://www.linkedin.com/in/reginal-supoint) · [GitHub](https://github.com/regg001)
