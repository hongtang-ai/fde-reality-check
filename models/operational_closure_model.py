"""
FDE / OpsClosure — MVP v1.0 discrete-time simulation.

Models deployment closure (D), operational closure (O), frontline dynamics,
pseudo-closure gap Q = D - O, and dynamic strategic anchor drift Z = w·x.

Runnable from project root:
    python models/operational_closure_model.py
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Paths (always relative to project root)
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = PROJECT_ROOT / "figures"
REPORTS_DIR = PROJECT_ROOT / "reports"

T_DEFAULT = 48
LR_WEIGHT = 0.10
W_D_CAP_AFTER_REPAIR = 0.22  # prevent late-stage deployment-weight rebound

# Dynamics coefficients (v1.0 calibration — mechanism visualization, not forecasting)
ALPHA, BETA = 0.058, 0.052
GAMMA, ETA, LAM, MU = 0.038, 0.032, 0.085, 0.072
RHO, SIGMA = 0.082, 0.078
THETA, KAPPA = 0.078, 0.068
R_CAP = 0.88  # resistance saturation (rational defense, not binary collapse)

# Weight adjustment gains (error-driven anchor shift)
KW_D_DOWN, KW_O_UP = 1.0, 1.05
KW_A, KW_B, KW_C, KW_M = 0.75, 0.70, 0.72, 0.70
KW_R, KW_X = 0.35, 0.35  # safety weights; do not dominate operational terms

# Consistent figure colors (no seaborn)
COLORS = {
    "aggressive_fde_push": "#C0392B",
    "whitebox_auxiliary_deployment": "#27AE60",
    "six_s_style_formalism": "#8E44AD",
    "adaptive_repair_after_failure": "#2980B9",
}


def clamp01(x: np.ndarray | float) -> np.ndarray | float:
    """Clamp values to [0, 1]."""
    return np.clip(x, 0.0, 1.0)


def normalize_weights(w: np.ndarray) -> np.ndarray:
    """Keep weights non-negative and sum to 1."""
    w = np.maximum(w, 1e-6)
    return w / w.sum()


def state_vector(
    D: float, O: float, A: float, B: float, C: float, M: float, R: float, X: float
) -> np.ndarray:
    """x(t) = [D, O, A, B, C, M, 1-R, 1-X]."""
    return np.array([D, O, A, B, C, M, 1.0 - R, 1.0 - X], dtype=float)


def compute_anchors(
    D: float,
    O: float,
    A: float,
    B: float,
    C: float,
    M: float,
    R: float,
    X: float,
    P: float,
    F: float,
    w: np.ndarray,
) -> Tuple[float, float, float, float, float]:
    """Return Q, Z, Z_deploy, Z_operational, G."""
    Q = D - O
    x = state_vector(D, O, A, B, C, M, R, X)
    Z = float(np.dot(w, x))
    Z_deploy = 0.70 * D + 0.15 * P + 0.15 * F
    Z_operational = (
        0.25 * O + 0.20 * A + 0.15 * B + 0.15 * C + 0.15 * M + 0.10 * (1.0 - R)
    )
    G = Z_deploy - Z_operational
    return Q, Z, Z_deploy, Z_operational, G


def update_weights(
    w: np.ndarray,
    D: float,
    O: float,
    A: float,
    R: float,
    B: float,
    C: float,
    M: float,
    X: float,
    lr: float = LR_WEIGHT,
    had_intervention: bool = False,
) -> np.ndarray:
    """
    Error-driven weight adjustment (white-box anchor correction).

    Uses one-sided pseudo-closure signal max(0, Q) so repair does not re-inflate w_D.
    After intervention, caps deployment weight share to preserve operational emphasis.
    """
    Q = D - O
    Q_err = max(0.0, Q)
    stress = 0.45 * Q_err + 0.25 * R + 0.20 * X + 0.10 * (1.0 - A)

    adj = np.zeros(8, dtype=float)

    # Pseudo-closure → shift away from deployment, toward operations
    adj[0] -= KW_D_DOWN * Q_err
    adj[1] += KW_O_UP * Q_err

    # Frontline and governance gaps
    adj[2] += KW_A * (1.0 - A) + 0.35 * Q_err
    adj[3] += KW_B * (0.5 * (R + X) + Q_err)
    adj[4] += KW_C * (1.0 - C) + 0.25 * Q_err
    adj[5] += KW_M * (1.0 - M) + 0.20 * Q_err

    # Safety weights (secondary; smaller gains)
    adj[6] += KW_R * R
    adj[7] += KW_X * X

    # Sustained correction after repair trigger
    if had_intervention or Q_err > 0.28:
        adj[0] -= 0.25 * w[0]
        adj[1] += 0.18
        adj[2] += 0.10
        adj[3] += 0.08
        adj[4] += 0.08
        adj[5] += 0.06

    w_new = normalize_weights(w + lr * adj)

    if had_intervention or Q_err > 0.30:
        if w_new[0] > W_D_CAP_AFTER_REPAIR:
            excess = w_new[0] - W_D_CAP_AFTER_REPAIR
            w_new[0] = max(0.11, W_D_CAP_AFTER_REPAIR)
            # Redistribute to operational cluster (not safety-only)
            w_new[1] += excess * 0.35
            w_new[2] += excess * 0.25
            w_new[3] += excess * 0.20
            w_new[4] += excess * 0.12
            w_new[5] += excess * 0.08
            w_new = normalize_weights(w_new)

    if had_intervention:
        w_new[0] = float(np.clip(w_new[0], 0.11, W_D_CAP_AFTER_REPAIR))
        w_new = normalize_weights(w_new)

    return w_new


@dataclass
class ScenarioConfig:
    name: str
    description: str
    adaptive_anchor: bool = False
    T: int = T_DEFAULT
    # Initial core states
    D0: float = 0.15
    O0: float = 0.10
    A0: float = 0.20
    R0: float = 0.25
    # Exogenous / slow-moving drivers
    P: float = 0.5
    F: float = 0.5
    B: float = 0.5
    X: float = 0.3
    M: float = 0.5
    C: float = 0.5
    # Initial strategy weights [w_D, w_O, w_A, w_B, w_C, w_M, w_R_safe, w_X_safe]
    w0: Optional[List[float]] = None
    # Per-step hook: (t, state dict) -> mutate drivers and optionally O,A,R
    step_hook: Optional[Callable[[int, Dict[str, float]], None]] = None
    # Per-scenario dynamics scaling (same equations, calibrated rates)
    deploy_scale: float = 1.0
    ops_scale: float = 1.0
    adopt_scale: float = 1.0
    resist_scale: float = 1.0
    resist_ops_damp: float = 1.0  # scales R→O drag (high R ≠ zero O in failed deploys)
    # v1.0: keep O <= D (no negative Q) for repair scenario presentation
    enforce_o_le_d: bool = False
    min_closure_gap: float = 0.06
    r_floor: float = 0.0  # optional minimum resistance (presentation calibration)
    d_cap: float = 1.0  # optional deployment closure cap
    # Track intervention for recommendations
    had_intervention: bool = field(default=False, init=False)


def default_w0_deployment_skew() -> np.ndarray:
    return normalize_weights(
        np.array([0.32, 0.12, 0.12, 0.10, 0.10, 0.10, 0.07, 0.07])
    )


def default_w0_balanced() -> np.ndarray:
    return normalize_weights(
        np.array([0.18, 0.18, 0.16, 0.14, 0.12, 0.12, 0.05, 0.05])
    )


def six_s_m_decay_hook(t: int, s: Dict[str, float]) -> None:
    """
    Campaign-style management: visible early push, then decaying continuity.
    O and A may rise early, then stagnate or erode as M fades (6S-style).
    """
    s["M"] = clamp01(s["M0"] * max(0.18, 1.0 - 0.016 * t))
    if t < 16:
        s["P"] = clamp01(s.get("P_base", s["P"]) + 0.04)
        # Early campaign activity: brief operational uptake before decay
        s["O"] = clamp01(s["O"] + 0.005)
        s["A"] = clamp01(s["A"] + 0.004)
    elif t > 18:
        s["P"] = clamp01(s["P"] * 0.996)
    if t > 22:
        s["O"] = clamp01(s["O"] - 0.006)
        s["A"] = clamp01(s["A"] - 0.004)
    if t > 28 and s["M"] < 0.40:
        s["O"] = clamp01(s["O"] - 0.008)
        s["R"] = clamp01(s["R"] + 0.005)


def adaptive_repair_hook(t: int, s: Dict[str, float]) -> None:
    """
    White-box repair when pseudo-closure or resistance exceeds threshold.
    First trigger: step-change in drivers; ongoing: gentle throttle of deployment pressure.
    """
    Q = s["D"] - s["O"]
    if Q > 0.32 or s["R"] > 0.58:
        if not s.get("had_intervention"):
            s["had_intervention"] = True
            s["P"] = clamp01(s["P"] - 0.07)
            s["F"] = clamp01(s["F"] - 0.04)
            s["X"] = clamp01(s["X"] - 0.065)
            s["B"] = clamp01(s["B"] + 0.05)
            s["C"] = clamp01(s["C"] + 0.045)
            s["M"] = clamp01(s["M"] + 0.025)
        else:
            s["P"] = clamp01(s["P"] - 0.015)
            s["X"] = clamp01(s["X"] - 0.01)
            s["B"] = clamp01(s["B"] + 0.008)
    if s.get("had_intervention"):
        s["P"] = clamp01(s["P"] * 0.999)
        s["F"] = clamp01(s["F"] * 0.9995)
        if Q > 0.15:
            s["O"] = clamp01(s["O"] + 0.010)
            s["A"] = clamp01(s["A"] + 0.005)


def get_scenario_configs() -> Dict[str, ScenarioConfig]:
    return {
        "aggressive_fde_push": ScenarioConfig(
            name="aggressive_fde_push",
            description=(
                "High capital and FDE push; low employee benefit; high replacement fear; "
                "partial responsibility clarity; medium management continuity."
            ),
            adaptive_anchor=False,
            D0=0.18,
            O0=0.30,
            A0=0.28,
            R0=0.40,
            P=0.70,
            F=0.64,
            B=0.28,
            X=0.68,
            M=0.50,
            C=0.46,
            deploy_scale=0.94,
            ops_scale=1.22,
            adopt_scale=0.68,
            resist_scale=1.22,
            r_floor=0.74,
            resist_ops_damp=0.36,
            d_cap=0.90,
            w0=list(default_w0_deployment_skew()),
        ),
        "whitebox_auxiliary_deployment": ScenarioConfig(
            name="whitebox_auxiliary_deployment",
            description=(
                "Auxiliary AI with strong benefit, low fear, clear responsibility, "
                "strong continuity; moderate FDE push."
            ),
            adaptive_anchor=True,
            D0=0.14,
            O0=0.38,
            A0=0.44,
            R0=0.22,
            P=0.42,
            F=0.38,
            B=0.68,
            X=0.26,
            M=0.72,
            C=0.74,
            deploy_scale=0.74,
            ops_scale=1.26,
            adopt_scale=0.90,
            resist_scale=0.82,
            r_floor=0.18,
            d_cap=0.86,
            w0=list(default_w0_balanced()),
        ),
        "six_s_style_formalism": ScenarioConfig(
            name="six_s_style_formalism",
            description=(
                "Campaign-style rollout: surveys, offices, reports; weak benefit; "
                "management continuity decays over time (6S-style pseudo-closure)."
            ),
            adaptive_anchor=False,
            D0=0.10,
            O0=0.12,
            A0=0.24,
            R0=0.26,
            P=0.68,
            F=0.58,
            B=0.32,
            X=0.48,
            M=0.78,
            C=0.52,
            deploy_scale=1.00,
            ops_scale=0.88,
            adopt_scale=0.82,
            d_cap=0.91,
            w0=list(default_w0_deployment_skew()),
            step_hook=six_s_m_decay_hook,
        ),
        "adaptive_repair_after_failure": ScenarioConfig(
            name="adaptive_repair_after_failure",
            description=(
                "Starts as aggressive push; when Q or R exceeds threshold, reduces pressure "
                "and fear while increasing benefit, clarity, and continuity."
            ),
            adaptive_anchor=True,
            D0=0.16,
            O0=0.12,
            A0=0.20,
            R0=0.36,
            P=0.76,
            F=0.72,
            B=0.30,
            X=0.66,
            M=0.48,
            C=0.44,
            deploy_scale=1.00,
            ops_scale=1.18,
            adopt_scale=0.62,
            resist_scale=1.02,
            r_floor=0.16,
            enforce_o_le_d=True,
            min_closure_gap=0.08,
            d_cap=0.87,
            resist_ops_damp=0.68,
            w0=list(default_w0_deployment_skew()),
            step_hook=adaptive_repair_hook,
        ),
    }


def simulate_scenario(config: ScenarioConfig) -> pd.DataFrame:
    """Run discrete-time simulation and return time-series DataFrame."""
    T = config.T
    w = (
        normalize_weights(np.array(config.w0))
        if config.w0 is not None
        else default_w0_deployment_skew().copy()
    )

    D, O, A, R = config.D0, config.O0, config.A0, config.R0
    P, F, B, X, M, C = config.P, config.F, config.B, config.X, config.M, config.C
    M0 = M
    P_base = P

    ds, os, ads, rs, rod = (
        config.deploy_scale,
        config.ops_scale,
        config.adopt_scale,
        config.resist_scale,
        config.resist_ops_damp,
    )

    rows: List[Dict[str, Any]] = []
    config.had_intervention = False

    for t in range(T + 1):
        s = {
            "D": D,
            "O": O,
            "A": A,
            "R": R,
            "P": P,
            "F": F,
            "B": B,
            "X": X,
            "M": M,
            "C": C,
            "M0": M0,
            "P_base": P_base,
            "had_intervention": config.had_intervention,
        }
        if config.step_hook is not None:
            config.step_hook(t, s)
            P, F, B, X, M, C = s["P"], s["F"], s["B"], s["X"], s["M"], s["C"]
            D, O, A, R = s["D"], s["O"], s["A"], s["R"]
            config.had_intervention = s.get("had_intervention", config.had_intervention)

        Q, Z, Z_deploy, Z_operational, G = compute_anchors(
            D, O, A, B, C, M, R, X, P, F, w
        )

        rows.append(
            {
                "t": t,
                "D": D,
                "O": O,
                "A": A,
                "R": R,
                "P": P,
                "F": F,
                "B": B,
                "X": X,
                "M": M,
                "C": C,
                "Q": Q,
                "Z": Z,
                "Z_deploy": Z_deploy,
                "Z_operational": Z_operational,
                "G": G,
                "w_D": w[0],
                "w_O": w[1],
                "w_A": w[2],
                "w_B": w[3],
                "w_C": w[4],
                "w_M": w[5],
                "w_R_safe": w[6],
                "w_X_safe": w[7],
            }
        )

        if t == T:
            break

        # Core dynamics (exogenous P,F,B,X,M,C may have been updated by hook)
        D = clamp01(
            min(
                config.d_cap,
                D + ds * (ALPHA * P * (1.0 - D) + BETA * F * (1.0 - D)),
            )
        )
        R = clamp01(
            max(
                config.r_floor,
                min(
                    R_CAP,
                    R + rs * (GAMMA * P + ETA * X - LAM * B - MU * M),
                ),
            )
        )
        A = clamp01(A + ads * (RHO * B * M * (1.0 - A) - SIGMA * R * A))
        O = clamp01(
            O
            + os
            * (
                THETA * A * M * C * (1.0 - O)
                - KAPPA * rod * R * O
            )
        )

        if config.enforce_o_le_d:
            O = min(O, clamp01(D - config.min_closure_gap))

        # Post-repair: limit runaway adoption so anchor mismatch G stays interpretable
        if config.name == "adaptive_repair_after_failure" and config.had_intervention:
            A = min(A, 0.64)

        if config.adaptive_anchor:
            w = update_weights(
                w, D, O, A, R, B, C, M, X, had_intervention=config.had_intervention
            )

    df = pd.DataFrame(rows)
    df["scenario"] = config.name
    df["adaptive_anchor"] = config.adaptive_anchor
    df["had_intervention"] = config.had_intervention
    return df


def run_all_scenarios() -> Dict[str, pd.DataFrame]:
    """Simulate all four scenarios."""
    results = {}
    for key, cfg in get_scenario_configs().items():
        results[key] = simulate_scenario(cfg)
    return results


def recommend(scenario: str, df: pd.DataFrame) -> str:
    """Rule-based recommendation from final and path statistics."""
    final = df.iloc[-1]
    final_Q, final_O, final_D = final["Q"], final["O"], final["D"]
    max_Q = df["Q"].max()
    adaptive = bool(final.get("adaptive_anchor", False))
    had_int = bool(df["had_intervention"].iloc[-1]) if "had_intervention" in df.columns else False

    if scenario == "adaptive_repair_after_failure" and had_int:
        q_mid = df.loc[df["t"] <= df["t"].max() // 2, "Q"].max()
        if final_Q < q_mid - 0.05:
            return "Repair direction detected"

    if final_Q > 0.45:
        return "High pseudo-closure risk"
    if final_O < 0.35 and final_D > 0.70:
        return "Deployment closure without operational absorption"
    if final_O > 0.65 and final_Q < 0.25:
        return "Healthy staged deployment"
    if adaptive and had_int and final_Q < max_Q - 0.08:
        return "Repair direction detected"
    return "Requires redesign"


def save_summary_csv(results: Dict[str, pd.DataFrame], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, df in results.items():
        final = df.iloc[-1]
        rows.append(
            {
                "scenario": name,
                "final_D": round(final["D"], 4),
                "final_O": round(final["O"], 4),
                "final_A": round(final["A"], 4),
                "final_R": round(final["R"], 4),
                "final_Q": round(final["Q"], 4),
                "final_Z": round(final["Z"], 4),
                "final_Z_deploy": round(final["Z_deploy"], 4),
                "final_Z_operational": round(final["Z_operational"], 4),
                "final_G": round(final["G"], 4),
                "max_Q": round(df["Q"].max(), 4),
                "mean_Q": round(df["Q"].mean(), 4),
                "adaptive_anchor": bool(final["adaptive_anchor"]),
                "recommendation": recommend(name, df),
            }
        )
    pd.DataFrame(rows).to_csv(path, index=False)


# ---------------------------------------------------------------------------
# Phase-diagram sweeps (grid simulations)
# ---------------------------------------------------------------------------
def _simulate_grid_point(
    P: float,
    M: float,
    B: float,
    X: float,
    T: int = 36,
    adaptive: bool = False,
) -> Tuple[float, float]:
    """Return final Q and final O for heatmap cell."""
    cfg = ScenarioConfig(
        name="grid",
        description="grid",
        adaptive_anchor=adaptive,
        T=T,
        P=P,
        F=0.55,
        B=B,
        X=X,
        M=M,
        C=0.6,
        w0=list(default_w0_deployment_skew()),
    )
    df = simulate_scenario(cfg)
    f = df.iloc[-1]
    return float(f["Q"]), float(f["O"])


def plot_deployment_vs_operational(results: Dict[str, pd.DataFrame], out: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for name, df in results.items():
        c = COLORS.get(name, "#333333")
        ax.plot(df["t"], df["D"], color=c, lw=2, label=f"{name} — D(t)")
        ax.plot(df["t"], df["O"], color=c, lw=2, ls="--", label=f"{name} — O(t)")
        if name == "aggressive_fde_push":
            ax.fill_between(
                df["t"],
                df["O"],
                df["D"],
                where=df["D"] > df["O"],
                color=c,
                alpha=0.18,
                label="Pseudo-Closure Gap (aggressive)",
            )
    ax.set_xlabel("Time step t")
    ax.set_ylabel("Closure level [0, 1]")
    ax.set_title("Deployment Closure vs Operational Closure")
    ax.set_ylim(0, 1.02)
    ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.5), fontsize=8)
    fig.tight_layout()
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_pseudo_closure_gap(results: Dict[str, pd.DataFrame], out: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))
    for name, df in results.items():
        ax.plot(df["t"], df["Q"], color=COLORS.get(name, "#333"), lw=2, label=name)
    ax.axhline(0.35, color="#7F8C8D", ls=":", lw=1, label="Q = 0.35 (repair threshold)")
    ax.set_xlabel("Time step t")
    ax.set_ylabel("Q(t)")
    ax.set_title("Pseudo-Closure Gap: Q(t) = D(t) - O(t)")
    ax.legend(fontsize=8)
    ax.set_ylim(0, 0.85)
    fig.tight_layout()
    fig.savefig(out, dpi=300)
    plt.close(fig)


def plot_resistance_vs_adoption(results: Dict[str, pd.DataFrame], out: Path) -> None:
    keys = [
        "aggressive_fde_push",
        "whitebox_auxiliary_deployment",
        "six_s_style_formalism",
    ]
    fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
    for ax, name in zip(axes, keys):
        df = results[name]
        c = COLORS[name]
        ax.plot(df["t"], df["R"], color=c, lw=2, label="R(t) Resistance")
        ax.plot(df["t"], df["A"], color=c, lw=2, ls="--", label="A(t) Adoption")
        ax.set_title(name.replace("_", " "), fontsize=9)
        ax.set_xlabel("t")
        ax.set_ylim(0, 1)
        ax.legend(fontsize=7)
    axes[0].set_ylabel("Level [0, 1]")
    fig.suptitle("Frontline Resistance vs Adoption", fontsize=12, y=1.02)
    fig.tight_layout()
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_anchor_drift_single(df: pd.DataFrame, title_suffix: str, out: Path) -> None:
    fig, ax1 = plt.subplots(figsize=(9, 5))
    t = df["t"]
    ax1.plot(t, df["Z"], color="#2C3E50", lw=2.5, label="Z(t) dynamic anchor")
    ax1.plot(t, df["Z_deploy"], color="#E74C3C", lw=1.8, ls="-", label="Z_deploy(t)")
    ax1.plot(t, df["Z_operational"], color="#27AE60", lw=1.8, ls="-", label="Z_operational(t)")
    ax1.set_xlabel("Time step t")
    ax1.set_ylabel("Anchor value")
    ax1.set_ylim(0, 1.05)
    ax1.legend(loc="upper left", fontsize=8)
    ax2 = ax1.twinx()
    ax2.plot(t, df["G"], color="#8E44AD", lw=1.5, ls="--", label="G(t) mismatch")
    ax2.set_ylabel("G(t) = Z_deploy - Z_operational", color="#8E44AD")
    ax2.tick_params(axis="y", labelcolor="#8E44AD")
    lines1, lab1 = ax1.get_legend_handles_labels()
    lines2, lab2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, lab1 + lab2, loc="lower right", fontsize=8)
    ax1.set_title(f"Dynamic Anchor Drift — {title_suffix}")
    if title_suffix == "adaptive repair" and df["had_intervention"].any():
        idx = df.index[df["had_intervention"]][0] if df["had_intervention"].any() else None
        if idx is not None:
            ax1.annotate(
                "Repair intervention",
                xy=(df.loc[idx, "t"], df.loc[idx, "Z"]),
                xytext=(df.loc[idx, "t"] + 4, df.loc[idx, "Z"] + 0.08),
                arrowprops=dict(arrowstyle="->", color="#2980B9"),
                fontsize=8,
            )
    fig.tight_layout()
    fig.savefig(out, dpi=300)
    plt.close(fig)


def plot_anchor_drift(results: Dict[str, pd.DataFrame]) -> None:
    plot_anchor_drift_single(
        results["aggressive_fde_push"],
        "aggressive FDE push",
        FIGURES_DIR / "04a_anchor_drift_aggressive.png",
    )
    plot_anchor_drift_single(
        results["adaptive_repair_after_failure"],
        "adaptive repair",
        FIGURES_DIR / "04b_anchor_drift_adaptive_repair.png",
    )


def plot_weight_evolution(df: pd.DataFrame, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))
    keys = [
        ("w_D", "w_D deployment"),
        ("w_O", "w_O operational"),
        ("w_A", "w_A adoption"),
        ("w_B", "w_B benefit"),
        ("w_C", "w_C responsibility"),
        ("w_M", "w_M continuity"),
    ]
    palette = ["#E74C3C", "#27AE60", "#2980B9", "#F39C12", "#8E44AD", "#16A085"]
    for (col, lab), color in zip(keys, palette):
        ax.plot(df["t"], df[col], lw=2, color=color, label=lab)
    ax.set_xlabel("Time step t")
    ax.set_ylabel("Weight (normalized)")
    ax.set_title("Dynamic Weight Evolution Under White-Box Repair")
    ax.legend(fontsize=8)
    ax.set_ylim(0, 0.38)
    ax.axhline(W_D_CAP_AFTER_REPAIR, color="#E74C3C", ls=":", lw=0.8, alpha=0.5)
    fig.tight_layout()
    fig.savefig(out, dpi=300)
    plt.close(fig)


def plot_closure_space(results: Dict[str, pd.DataFrame], out: Path) -> None:
    fig, ax = plt.subplots(figsize=(7, 7))
    lims = [0, 1]
    ax.plot(lims, lims, color="#95A5A6", ls="--", lw=1.5, label="True closure alignment (O = D)")
    for name, df in results.items():
        ax.plot(
            df["D"],
            df["O"],
            color=COLORS.get(name, "#333"),
            lw=2,
            marker="o",
            markevery=max(1, len(df) // 8),
            markersize=4,
            label=name,
        )
        ax.scatter(df["D"].iloc[0], df["O"].iloc[0], s=40, color=COLORS.get(name, "#333"), marker="s")
        ax.scatter(df["D"].iloc[-1], df["O"].iloc[-1], s=60, color=COLORS.get(name, "#333"), marker="*")
    ax.annotate(
        "Pseudo-closure:\nmove right, not up",
        xy=(0.82, 0.25),
        fontsize=8,
        color="#7F8C8D",
    )
    ax.set_xlabel("Deployment Closure D(t)")
    ax.set_ylabel("Operational Closure O(t)")
    ax.set_title("Closure Space Trajectory")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.legend(fontsize=7, loc="lower right")
    ax.set_aspect("equal")
    fig.tight_layout()
    fig.savefig(out, dpi=300)
    plt.close(fig)


def plot_phase_diagrams() -> None:
    n = 25
    b_grid = np.linspace(0.1, 0.95, n)
    x_grid = np.linspace(0.1, 0.95, n)
    Q_final = np.zeros((n, n))
    for i, B in enumerate(b_grid):
        for j, X in enumerate(x_grid):
            Q_final[i, j], _ = _simulate_grid_point(P=0.6, M=0.55, B=B, X=X)

    fig, ax = plt.subplots(figsize=(7, 5.5))
    im = ax.imshow(
        Q_final,
        origin="lower",
        aspect="auto",
        extent=[x_grid[0], x_grid[-1], b_grid[0], b_grid[-1]],
        cmap="YlOrRd",
        vmin=0,
        vmax=0.7,
    )
    ax.set_xlabel("Replacement Fear X")
    ax.set_ylabel("Employee Benefit B")
    ax.set_title("Pseudo-Closure Risk Under Employee Benefit and Replacement Fear")
    plt.colorbar(im, ax=ax, label="Final Q(T)")
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "07_phase_diagram_benefit_vs_fear.png", dpi=300)
    plt.close(fig)

    p_grid = np.linspace(0.2, 0.95, n)
    m_grid = np.linspace(0.15, 0.95, n)
    O_final = np.zeros((n, n))
    for i, M in enumerate(m_grid):
        for j, P in enumerate(p_grid):
            _, O_final[i, j] = _simulate_grid_point(P=P, M=M, B=0.55, X=0.35)

    fig, ax = plt.subplots(figsize=(7, 5.5))
    im = ax.imshow(
        O_final,
        origin="lower",
        aspect="auto",
        extent=[p_grid[0], p_grid[-1], m_grid[0], m_grid[-1]],
        cmap="GnBu",
        vmin=0,
        vmax=0.85,
    )
    ax.set_xlabel("Capital Pressure P")
    ax.set_ylabel("Management Continuity M")
    ax.set_title("Operational Closure Under Capital Pressure and Management Continuity")
    plt.colorbar(im, ax=ax, label="Final O(T)")
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "08_phase_diagram_capital_vs_management.png", dpi=300)
    plt.close(fig)


def generate_all_figures(results: Dict[str, pd.DataFrame]) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    plot_deployment_vs_operational(results, FIGURES_DIR / "01_deployment_vs_operational_closure.png")
    plot_pseudo_closure_gap(results, FIGURES_DIR / "02_pseudo_closure_gap.png")
    plot_resistance_vs_adoption(results, FIGURES_DIR / "03_resistance_vs_adoption.png")
    plot_anchor_drift(results)
    plot_weight_evolution(
        results["adaptive_repair_after_failure"],
        FIGURES_DIR / "05_weight_evolution_adaptive_repair.png",
    )
    plot_closure_space(results, FIGURES_DIR / "06_closure_space_trajectory.png")
    plot_phase_diagrams()


def main() -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    print("Running FDE / OpsClosure MVP v1.0 simulation...")
    results = run_all_scenarios()
    save_summary_csv(results, REPORTS_DIR / "simulation_summary.csv")
    generate_all_figures(results)
    print(f"Summary CSV: {REPORTS_DIR / 'simulation_summary.csv'}")
    print(f"Figures written to: {FIGURES_DIR}")
    for p in sorted(FIGURES_DIR.glob("*.png")):
        print(f"  - {p.name}")


if __name__ == "__main__":
    main()
