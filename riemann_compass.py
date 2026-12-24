#!/usr/bin/env python3
"""
黎曼圓規：宇宙平衡漩渦 (The Riemann Compass: Cosmic Spiral Explorer)
====================================================================
一個令中學生同任何對幾何有興趣嘅人，都可以用「圓規與角尺」睇明黎曼猜想嘅 Python 視覺實驗室。
An open-source geometric laboratory making the Riemann Hypothesis visible to everyone
through straight lines (set square) and curves/spirals (compass).

用法 / Usage:
    python3 riemann_compass.py
輸出 / Output:
    riemann_compass_poster.png (高清四合一幾何拆解海報 / 4-panel HD visual poster)
"""

import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# 首 30 個黎曼非平凡零點嘅轉速頻率 t (全部位於 x = 1/2 中軸線上)
# First 30 non-trivial Riemann zeta zeros (all on the critical balance line x = 1/2)
RIEMANN_ZEROS_30 = [
    14.13472514, 21.02203964, 25.01085758, 30.42487613, 32.93506159,
    37.58617816, 40.91871901, 43.32707328, 48.00515088, 49.77383248,
    52.97032148, 56.44624770, 59.34704400, 60.83177852, 65.11254405,
    67.07981053, 69.54640171, 72.06715767, 75.70469069, 77.14484007,
    79.33737502, 82.91038085, 84.73549298, 87.42527461, 88.80911121,
    92.49189927, 94.65134404, 95.87063423, 98.83119422, 101.31785101,
]


def make_borwein_weights(n: int = 50) -> np.ndarray:
    """計算 Borwein 交錯級數平滑權重，令 50 支圓規連桿精準收斂到黎曼函數。"""
    c = np.zeros(n + 1, dtype=np.float64)
    c[0] = 1.0
    for k in range(1, n + 1):
        c[k] = c[k - 1] * (n + k - 1) * (n - k + 1) * 4.0 / ((2 * k - 1) * (2 * k))
    d = np.cumsum(c)
    dn = d[n]
    return np.array([1.0 - d[k] / dn for k in range(n)], dtype=np.float64)


BORWEIN_W50 = make_borwein_weights(50)


def riemann_compass_arms(sigma: float, t: float) -> np.ndarray:
    """
    回傳 50 支「黎曼圓規機械連桿」嘅複數向量。
    - sigma (x): 角尺縮放比例 (0 < sigma < 1)，1/2 = 0.5 為宇宙對稱中軸線
    - t     (y): 圓規旋轉速度
    將全部連桿頭尾相接加埋 (np.sum(arms))，筆尖位置正正就係 ζ(sigma + i*t)！
    """
    s = complex(sigma, t)
    k = np.arange(1, 51, dtype=np.float64)
    signs = np.where((k.astype(int) % 2) == 1, 1.0, -1.0)
    raw_arms = signs * BORWEIN_W50 * np.exp(-s * np.log(k))
    scale_rot = 1.0 / (1.0 - (2.0 ** (1.0 - s)))
    return raw_arms * scale_rot


def zeta_curve(sigma: float, t_values: np.ndarray) -> np.ndarray:
    """計算一整條黎曼圓規漩渦軌跡 ζ(sigma + i*t)。"""
    k = np.arange(1, 51, dtype=np.float64)[:, None]  # (50, 1)
    s = sigma + 1j * t_values[None, :]               # (1, M)
    signs = np.where((np.arange(1, 51) % 2) == 1, 1.0, -1.0)[:, None]
    weights = BORWEIN_W50[:, None]
    eta = np.sum(signs * weights * np.exp(-s * np.log(k)), axis=0)
    denom = (1.0 - np.exp((1.0 - s) * math.log(2.0))).ravel()
    return eta.ravel() / denom


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    r = int(math.isqrt(n))
    for f in range(5, r + 1, 6):
        if n % f == 0 or n % (f + 2) == 0:
            return False
    return True


def generate_poster(output_path: str = "riemann_compass_poster.png") -> None:
    """生成四合一高清工業製圖風「黎曼圓規幾何拆解圖」。"""
    bg = "#0B0F17"
    panel_bg = "#111826"
    gold = "#F5B942"
    cyan = "#38BDF8"
    coral = "#FB7185"
    muted = "#94A3B8"
    grid_col = "#1E293B"

    fig = plt.figure(figsize=(16, 11), dpi=180, facecolor=bg)
    fig.suptitle(
        "THE RIEMANN COMPASS  |  Geometry as the Universal Language of Primes",
        color="#F8FAFC",
        fontsize=17,
        fontweight="bold",
        y=0.965,
    )
    fig.text(
        0.5,
        0.935,
        "Straight Lines (Set Square)  x  Spirals & Waves (Compass)  ->  Why Every Cosmic Zero Balances at x = 1/2",
        color=gold,
        fontsize=11,
        ha="center",
    )

    gs = fig.add_gridspec(2, 2, left=0.06, right=0.96, bottom=0.07, top=0.89, wspace=0.22, hspace=0.28)

    # ---------------------------------------------------------
    # Panel 1: Balanced x = 0.50 vs Off-Center x = 0.72 Spiral
    # ---------------------------------------------------------
    ax1 = fig.add_subplot(gs[0, 0], facecolor=panel_bg)
    t_vals = np.linspace(0.5, 35.0, 3500)
    z_half = zeta_curve(0.50, t_vals)
    z_off = zeta_curve(0.72, t_vals)

    ax1.axhline(0, color=grid_col, lw=1.0)
    ax1.axvline(0, color=grid_col, lw=1.0)
    for r in [0.5, 1.0, 1.5, 2.0]:
        ax1.add_patch(Circle((0, 0), r, fill=False, edgecolor=grid_col, ls="--", lw=0.7))

    ax1.plot(z_off.real, z_off.imag, color=coral, lw=1.2, alpha=0.65, label="Off-balance x = 0.72 (Misses 0,0!)")
    ax1.plot(z_half.real, z_half.imag, color=cyan, lw=1.7, alpha=0.95, label="Golden Balance x = 1/2 (Hits 0,0!)")
    ax1.scatter([0], [0], s=130, color=gold, edgecolor="white", zorder=6, label="Origin Bullseye (0, 0)")

    ax1.set_xlim(-1.8, 2.6)
    ax1.set_ylim(-2.1, 2.1)
    ax1.set_aspect("equal")
    ax1.set_title("1. Zeta Spiral Trajectory: x = 1/2 vs Off-Center", color="white", fontsize=12, fontweight="bold", pad=10)
    ax1.set_xlabel("Real Axis", color=muted, fontsize=9)
    ax1.set_ylabel("Imaginary Axis", color=muted, fontsize=9)
    ax1.tick_params(colors=muted, labelsize=8)
    ax1.legend(loc="upper right", facecolor="#0F172A", edgecolor=grid_col, labelcolor="white", fontsize=8.5)
    for spine in ax1.spines.values():
        spine.set_color(grid_col)

    # ---------------------------------------------------------
    # Panel 2: 50 Mechanical Compass Arms Locking onto Zero #1
    # ---------------------------------------------------------
    ax2 = fig.add_subplot(gs[0, 1], facecolor=panel_bg)
    t_zero1 = RIEMANN_ZEROS_30[0]
    arms = riemann_compass_arms(0.50, t_zero1)
    joints = np.concatenate([[0j], np.cumsum(arms)])

    ax2.axhline(0, color=grid_col, lw=1.0)
    ax2.axvline(0, color=grid_col, lw=1.0)
    ax2.plot(joints.real, joints.imag, color=gold, lw=1.8, alpha=0.9, label="50 Linked Compass Arms (x=1/2, t=14.1347)")
    ax2.scatter(joints[:18].real, joints[:18].imag, s=24, color=cyan, zorder=5, label="Arm Joints #1..#18")
    ax2.scatter([0], [0], s=150, color="#22C55E", edgecolor="white", zorder=7, label="Start & Final Tip Meet at (0,0)!")

    ax2.annotate(
        "Arm #1 Start & Arm #50 Tip\nBoth Lock at (0, 0)!",
        xy=(0.01, 0.01),
        xytext=(0.24, 0.10),
        color="white",
        fontsize=8.5,
        arrowprops=dict(arrowstyle="->", color=gold, lw=1.2),
    )
    ax2.set_title("2. Inside Zero #1 (t = 14.1347): Compass Linkage Closes!", color="white", fontsize=12, fontweight="bold", pad=10)
    ax2.set_xlabel("Real Axis", color=muted, fontsize=9)
    ax2.set_ylabel("Imaginary Axis", color=muted, fontsize=9)
    ax2.set_aspect("equal")
    ax2.tick_params(colors=muted, labelsize=8)
    ax2.legend(loc="lower right", facecolor="#0F172A", edgecolor=grid_col, labelcolor="white", fontsize=8.5)
    for spine in ax2.spines.values():
        spine.set_color(grid_col)

    # ---------------------------------------------------------
    # Panel 3: Smooth Zero Waves Stack to Carve Sharp Primes!
    # ---------------------------------------------------------
    ax3 = fig.add_subplot(gs[1, 0], facecolor=panel_bg)
    x_grid = np.linspace(1.6, 24.5, 1600)
    ln_x = np.log(x_grid)
    wave_1 = -np.cos(RIEMANN_ZEROS_30[0] * ln_x)
    wave_30 = -np.mean([np.cos(t * ln_x) for t in RIEMANN_ZEROS_30], axis=0)

    primes_up_to_24 = [p for p in range(2, 25) if is_prime(p)]
    for p in primes_up_to_24:
        ax3.axvline(p, color=gold, lw=1.0, ls=":", alpha=0.65)
        ax3.text(p, 0.46, str(p), color=gold, fontsize=8.5, fontweight="bold", ha="center")

    ax3.axhline(0, color=grid_col, lw=1.0)
    ax3.plot(x_grid, wave_1 * 0.22, color=muted, lw=1.0, alpha=0.6, label="1 Zero Wave (t1 = 14.13)")
    ax3.plot(x_grid, wave_30, color=cyan, lw=1.7, label="30 Zero Waves Combined -> Peaks Hit Primes!")
    ax3.set_xlim(1.6, 24.5)
    ax3.set_ylim(-0.32, 0.54)
    ax3.set_title("3. Curves Build Straight Steps: 30 Zero Waves Pinpoint Primes", color="white", fontsize=12, fontweight="bold", pad=10)
    ax3.set_xlabel("Number Line n (Dotted Gold Lines = Exact Prime Numbers)", color=muted, fontsize=9)
    ax3.set_ylabel("Wave Resonance", color=muted, fontsize=9)
    ax3.tick_params(colors=muted, labelsize=8)
    ax3.legend(loc="lower right", facecolor="#0F172A", edgecolor=grid_col, labelcolor="white", fontsize=8.5)
    for spine in ax3.spines.values():
        spine.set_color(grid_col)

    # ---------------------------------------------------------
    # Panel 4: 6-Spoke Prime Spiral (6n +/- 1 Universal Symmetry)
    # ---------------------------------------------------------
    ax4 = fig.add_subplot(gs[1, 1], facecolor=panel_bg)
    nums = np.arange(1, 151)
    angles = np.pi / 2.0 - (nums % 6) * (2.0 * np.pi / 6.0) - (nums / 150.0) * 0.06
    radii = np.sqrt(nums)
    px = radii * np.cos(angles)
    py = radii * np.sin(angles)
    prime_mask = np.array([is_prime(int(n)) for n in nums])

    for spoke in range(6):
        ang = np.pi / 2.0 - spoke * (2.0 * np.pi / 6.0)
        col = gold if spoke in (1, 5) else grid_col
        lw = 1.2 if spoke in (1, 5) else 0.8
        ax4.plot([0, 13.0 * math.cos(ang)], [0, 13.0 * math.sin(ang)], color=col, lw=lw, ls="--", alpha=0.6)

    ax4.scatter(px[~prime_mask], py[~prime_mask], s=14, color="#334155", alpha=0.7, label="Composite Numbers")
    ax4.scatter(px[prime_mask], py[prime_mask], s=42, color=gold, edgecolor="#FEF08A", lw=0.6, zorder=5, label="Prime Numbers (Lock onto 6n-1 & 6n+1 Rays!)")
    ax4.set_aspect("equal")
    ax4.set_xlim(-13.8, 13.8)
    ax4.set_ylim(-13.8, 13.8)
    ax4.set_title("4. Winding Numbers in 6s: Primes Align on Two Symmetric Rays", color="white", fontsize=12, fontweight="bold", pad=10)
    ax4.set_xlabel("X (Base-6 Polar Wheel)", color=muted, fontsize=9)
    ax4.set_ylabel("Y (Radius = sqrt(n))", color=muted, fontsize=9)
    ax4.tick_params(colors=muted, labelsize=8)
    ax4.legend(loc="lower right", facecolor="#0F172A", edgecolor=grid_col, labelcolor="white", fontsize=8.5)
    for spine in ax4.spines.values():
        spine.set_color(grid_col)

    fig.savefig(output_path, facecolor=bg)
    plt.close(fig)
    print(f"Saved high-resolution poster to {output_path}")


if __name__ == "__main__":
    generate_poster("riemann_compass_poster.png")
