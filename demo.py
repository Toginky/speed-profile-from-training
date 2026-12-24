"""python demo.py: profile a made-up squad and draw the chart."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from speed_profile import fit, priority, simulate_player

rng = np.random.default_rng(12)
data, squad = {}, {}
for i in range(14):
    sessions = simulate_player(rng.uniform(6.8, 8.6), rng.uniform(8.6, 10.2), 3 if i == 6 else 9, rng)
    data[f"Player {i + 1:02d}"] = np.vstack(sessions)
    squad[f"Player {i + 1:02d}"] = fit(sessions)
ok = {k: p for k, p in squad.items() if p}

print(f"{'':10}{'Accel':>7}{'Speed':>7}{'20 m':>7}  Work on")
for k, p in squad.items():
    print(f"{k:10}" + (f"{p['a0']:7.2f}{p['s0']:7.2f}{p['t20']:7.2f}  {priority(p, list(ok.values()))}" if p else "  not enough sessions yet"))

pick = [next(k for k in ok if priority(ok[k], list(ok.values())) == w) for w in ("Acceleration", "Top speed")]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True)
ma, ms = (np.mean([p[c] for p in ok.values()]) for c in ("a0", "s0"))
for ax, k in zip(axes, pick):
    p, d = ok[k], data[k][::6]
    d = d[d[:, 1] > 0]
    ax.scatter(d[:, 0], d[:, 1], s=4, color="#b8c8bd")
    ax.scatter(p["top"][:, 0], p["top"][:, 1], s=22, color="#1456b8")
    ax.plot([0, ms], [ma, 0], "--", color="#10241a", lw=1.6)
    ax.plot([0, p["s0"]], [p["a0"], 0], color="#d43a12", lw=3)
    ax.set_title(f"{k}: work on {priority(p, list(ok.values())).lower()}", loc="left", weight="bold")
    ax.set_xlabel("Speed (m/s)")
    ax.set(xlim=(0, 11), ylim=(0, 9.5))
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Acceleration (m/s²)")
axes[1].text(10.9, 9.0, "Red: this player\nDashed: squad average\nBlue: best efforts\nGrey: all of training", ha="right", va="top", size=9)
fig.tight_layout()
fig.savefig("profile.png", dpi=130)
