"""Acceleration-speed profiles from ordinary training data."""
import numpy as np

BIN = 0.3            # m/s
PER_BIN = 2          # best efforts kept at each speed
MIN_SESSIONS = 6
MIN_R2 = 0.9


def simulate_player(a0, s0, sessions, rng):
    """Made-up training: mostly easy movement, now and then a full effort."""
    out = []
    for _ in range(sessions):
        v = rng.uniform(0, s0 * 0.97, 1500)
        effort = rng.beta(1.2, 3.0, 1500)
        hard = rng.random(1500) < 0.05
        effort[hard] = rng.uniform(0.9, 1.0, hard.sum())
        a = (a0 - a0 / s0 * v) * effort + rng.normal(0, 0.06, 1500)
        out.append(np.column_stack([v, a]))
    return out


def best_efforts(points):
    """Highest accelerations at each speed, from the speed where they peak."""
    v, a = points[:, 0], points[:, 1]
    keep = []
    for lo in np.arange(0, v.max(), BIN):
        idx = np.flatnonzero((v >= lo) & (v < lo + BIN))
        keep.extend(idx[np.argsort(a[idx])[-PER_BIN:]])
    top = points[keep]
    return top[top[:, 0] >= top[np.argmax(top[:, 1]), 0]]


def fit(sessions):
    """Profile for one player, or None when there isn't enough good data."""
    if len(sessions) < MIN_SESSIONS:
        return None
    top = best_efforts(np.vstack(sessions))
    slope, a0 = np.polyfit(top[:, 0], top[:, 1], 1)
    r2 = np.corrcoef(top[:, 0], top[:, 1])[0, 1] ** 2
    if slope >= 0 or r2 < MIN_R2:
        return None
    s0 = -a0 / slope
    return {"a0": a0, "s0": s0, "r2": r2, "t20": time_to(20, a0, s0), "top": top}


def time_to(metres, a0, s0):
    """Seconds to cover a distance from a standing start on this profile."""
    tau = s0 / a0
    lo, hi = 0.0, 60.0
    for _ in range(60):
        t = (lo + hi) / 2
        x = s0 * (t - tau * (1 - np.exp(-t / tau)))
        lo, hi = (t, hi) if x < metres else (lo, t)
    return t


def priority(profile, squad):
    """Which side of the profile sits further below the squad average."""
    za = (profile["a0"] - np.mean([p["a0"] for p in squad])) / np.std([p["a0"] for p in squad])
    zs = (profile["s0"] - np.mean([p["s0"] for p in squad])) / np.std([p["s0"] for p in squad])
    if min(za, zs) > -0.5:
        return "Keep both"
    return "Acceleration" if za < zs else "Top speed"
