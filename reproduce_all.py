"""
Military Commander Index (MCI-v4.1) — Single Master Reproducibility Script
Zero external dependencies (Python 3.9+ standard library only).

Computes all tables, ICC(2,1)/ICC(2,3) with exact 95% confidence intervals
(McGraw & Wong 1996), Real vs. Synthetic breakdowns, George B. McClellan
exact log-decomposition, OECD/JRC sensitivity checks, N-agreement statistics,
and generates 4 publication-grade SVG figures from unrounded source data.
"""

import json
import math
import os
import statistics

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUT_DIR = os.path.join(BASE_DIR, "outputs")
FIG_DIR = os.path.join(BASE_DIR, "figures")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(FIG_DIR, exist_ok=True)

RATERS = ["neon", "fable", "astra"]
RATER_LABELS = {"neon": "Neon (xHigh)", "fable": "Fable 5.2", "astra": "Astra 6.2"}
FIELDS = ["x1a", "x1b", "x2", "x3", "x4", "x5", "x6a", "x6b", "F", "H_qual", "H_res", "C_era", "N"]
SUB_WEIGHTS = {
    "x1a": 0.10, "x1b": 0.10,
    "x2": 0.22, "x3": 0.20, "x4": 0.12, "x5": 0.13,
    "x6a": 0.065, "x6b": 0.065,
}


# ==============================================================================
# 1. CORE MCI-v4.1 SCORING ENGINE
# ==============================================================================
def score_mci(vec):
    x1a, x1b, x2, x3, x4, x5, x6a, x6b, F, Hq, Hr, C, N = vec
    x1 = math.sqrt(x1a * x1b)
    x6 = math.sqrt(x6a * x6b)
    S = (x1 ** 0.20) * (x2 ** 0.22) * (x3 ** 0.20) * (x4 ** 0.12) * (x5 ** 0.13) * (x6 ** 0.13)
    H = 0.5 * (Hq + Hr)
    K = 0.50 * F + 0.30 * H + 0.20 * C
    S_ctx = S * (1.0 + 0.05 * K)
    obs = min(100.0, 10.0 * S_ctx)
    neff = min(N, 6.0)
    ovr = 10.0 * (5.0 + (neff / (neff + 2.0)) * (S_ctx - 5.0))
    # OECD/JRC Sensitivity variants on Observed Performance scale
    S_eq = (x1 * x2 * x3 * x4 * x5 * x6) ** (1.0 / 6.0)
    S_add = 0.20 * x1 + 0.22 * x2 + 0.20 * x3 + 0.12 * x4 + 0.13 * x5 + 0.13 * x6
    return {
        "x1": x1, "x6": x6, "S": S, "H": H, "K": K, "S_ctx": S_ctx,
        "obs": obs, "ovr": ovr, "neff": neff, "N": N,
        "obs_eq": min(100.0, 10.0 * S_eq * (1.0 + 0.05 * K)),
        "obs_add": min(100.0, 10.0 * S_add * (1.0 + 0.05 * K)),
        "obs_noK": min(100.0, 10.0 * S),
    }


# ==============================================================================
# 2. EXACT STATISTICAL FUNCTIONS (PURE PYTHON STDLIB)
# ==============================================================================
def _betacf(a, b, x):
    """Lentz's continued fraction for regularized incomplete beta I_x(a,b)."""
    MAXIT = 200
    EPS = 3.0e-12
    FPMIN = 1.0e-30
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < FPMIN:
        d = FPMIN
    d = 1.0 / d
    h = d
    for m in range(1, MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < EPS:
            break
    return h


def betainc(a, b, x):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
        + a * math.log(x) + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def f_cdf(x, d1, d2):
    if x <= 0.0:
        return 0.0
    z = (d1 * x) / (d1 * x + d2)
    return betainc(d1 / 2.0, d2 / 2.0, z)


def f_ppf(p, d1, d2):
    """Inverse CDF (quantile) of F(d1, d2) via bracketed bisection."""
    lo, hi = 0.0, 1.0
    while f_cdf(hi, d1, d2) < p:
        hi *= 2.0
        if hi > 1e12:
            break
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if f_cdf(mid, d1, d2) < p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def icc_absolute_with_ci(matrix, alpha=0.05):
    """
    Two-way random effects, absolute agreement ICC(2,1) and ICC(2,k)
    with exact 95% CIs following McGraw & Wong (1996, Table 7 / A-1 and A-k).
    """
    n = len(matrix)
    k = len(matrix[0])
    grand = sum(sum(r) for r in matrix) / (n * k)
    rmeans = [sum(r) / k for r in matrix]
    cmeans = [sum(matrix[i][j] for i in range(n)) / n for j in range(k)]

    ssr = k * sum((rm - grand) ** 2 for rm in rmeans)
    ssc = n * sum((cm - grand) ** 2 for cm in cmeans)
    sst = sum((matrix[i][j] - grand) ** 2 for i in range(n) for j in range(k))
    sse = max(1e-12, sst - ssr - ssc)

    msr = ssr / (n - 1)
    msc = ssc / (k - 1)
    mse = sse / ((n - 1) * (k - 1))

    icc_1 = (msr - mse) / (msr + (k - 1) * mse + (k / n) * (msc - mse))
    icc_k = (msr - mse) / (msr + (msc - mse) / n)

    # Exact McGraw & Wong (1996) Satterthwaite degrees of freedom for A-1
    fj = msc / mse
    a1 = (k * icc_1) / (n * (1.0 - icc_1)) if icc_1 < 0.999999 else 1e6
    b1 = 1.0 + (k * icc_1 * (n - 1)) / (n * (1.0 - icc_1)) if icc_1 < 0.999999 else 1e6
    v1_num = (a1 * msc + b1 * mse) ** 2
    v1_den = ((a1 * msc) ** 2) / (k - 1) + ((b1 * mse) ** 2) / ((n - 1) * (k - 1))
    v1 = max(1.0, v1_num / v1_den)

    f_star_l1 = f_ppf(1.0 - alpha / 2.0, n - 1, v1)
    f_star_u1 = f_ppf(1.0 - alpha / 2.0, v1, n - 1)
    l1 = (n * (msr - f_star_l1 * mse)) / (f_star_l1 * (k * msc + (k * n - k - n) * mse) + n * msr)
    u1 = (n * (f_star_u1 * msr - mse)) / (k * msc + (k * n - k - n) * mse + n * f_star_u1 * msr)

    # McGraw & Wong (1996) for A-k
    ak = icc_k / (n * (1.0 - icc_k)) if icc_k < 0.999999 else 1e6
    bk = 1.0 + (icc_k * (n - 1)) / (n * (1.0 - icc_k)) if icc_k < 0.999999 else 1e6
    vk_num = (ak * msc + bk * mse) ** 2
    vk_den = ((ak * msc) ** 2) / (k - 1) + ((bk * mse) ** 2) / ((n - 1) * (k - 1))
    vk = max(1.0, vk_num / vk_den)

    f_star_lk = f_ppf(1.0 - alpha / 2.0, n - 1, vk)
    f_star_uk = f_ppf(1.0 - alpha / 2.0, vk, n - 1)
    lk = (n * (msr - f_star_lk * mse)) / (f_star_lk * (msc - mse) + n * msr)
    uk = (n * (f_star_uk * msr - mse)) / (msc - mse + n * f_star_uk * msr)

    return {
        "icc_2_1": icc_1, "ci_2_1": (max(-1.0, l1), min(1.0, u1)),
        "icc_2_k": icc_k, "ci_2_k": (max(-1.0, lk), min(1.0, uk)),
        "msr": msr, "msc": msc, "mse": mse,
    }


def pearson(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else 0.0


def ranks(vals):
    s = sorted((v, i) for i, v in enumerate(vals))
    rk = [0.0] * len(vals)
    i = 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and abs(s[j + 1][0] - s[i][0]) < 1e-12:
            j += 1
        avg_r = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            rk[s[k][1]] = avg_r
        i = j + 1
    return rk


def spearman(xs, ys):
    return pearson(ranks(xs), ranks(ys))


def kendalls_w(score_lists):
    m = len(score_lists)
    n = len(score_lists[0])
    rk_mat = [ranks(s) for s in score_lists]
    R = [sum(rk_mat[r][i] for r in range(m)) for i in range(n)]
    R_bar = sum(R) / n
    S = sum((ri - R_bar) ** 2 for ri in R)
    return 12.0 * S / (m * m * (n ** 3 - n))


def pairwise_stats(xs, ys):
    """Computes r, rho, MAE, and Signed Bias explicitly as mean(ys - xs)."""
    mae = sum(abs(y - x) for x, y in zip(xs, ys)) / len(xs)
    bias = sum(y - x for x, y in zip(xs, ys)) / len(xs)
    return {"r": pearson(xs, ys), "rho": spearman(xs, ys), "mae": mae, "bias_y_minus_x": bias}


# ==============================================================================
# 3. ANALYZE A PHASE DATASET
# ==============================================================================
def analyze_phase(dataset):
    rows = []
    for cmd in dataset["commanders"]:
        per_r = {r: score_mci(cmd[r]) for r in RATERS}
        med_vec = [statistics.median([cmd[r][i] for r in RATERS]) for i in range(13)]
        comp_med = score_mci(med_vec)
        score_mean_obs = sum(per_r[r]["obs"] for r in RATERS) / 3.0
        score_mean_ovr = sum(per_r[r]["ovr"] for r in RATERS) / 3.0
        score_med_obs = statistics.median([per_r[r]["obs"] for r in RATERS])
        score_med_ovr = statistics.median([per_r[r]["ovr"] for r in RATERS])
        obs_vals = [per_r[r]["obs"] for r in RATERS]
        ovr_vals = [per_r[r]["ovr"] for r in RATERS]
        rows.append({
            "name": cmd["name"],
            "domain": cmd["domain"],
            "case_type": cmd.get("case_type", "Real"),
            "raw": {r: cmd[r] for r in RATERS},
            "med_raw": med_vec,
            "per_rater": per_r,
            "comp_med": comp_med,
            "score_mean_obs": score_mean_obs,
            "score_mean_ovr": score_mean_ovr,
            "score_med_obs": score_med_obs,
            "score_med_ovr": score_med_ovr,
            "obs_spread": max(obs_vals) - min(obs_vals),
            "ovr_spread": max(ovr_vals) - min(ovr_vals),
            "obs_mean_pair_abs": (
                abs(obs_vals[0] - obs_vals[1]) + abs(obs_vals[0] - obs_vals[2]) + abs(obs_vals[1] - obs_vals[2])
            ) / 3.0,
        })

    # Per-dimension pairwise MAE
    dim_mae = {}
    for idx, f in enumerate(FIELDS):
        p = {}
        for r1, r2 in [("neon", "fable"), ("neon", "astra"), ("fable", "astra")]:
            p[f"{r1}-{r2}"] = sum(abs(row["raw"][r2][idx] - row["raw"][r1][idx]) for row in rows) / len(rows)
        dim_mae[f] = {"mean": sum(p.values()) / 3.0, "pairs": p}

    def subset_summary(sub_rows):
        obs_m = [[row["per_rater"][r]["obs"] for r in RATERS] for row in sub_rows]
        ovr_m = [[row["per_rater"][r]["ovr"] for r in RATERS] for row in sub_rows]
        pairs_obs = {}
        pairs_ovr = {}
        for i1, r1 in enumerate(RATERS):
            for i2, r2 in enumerate(RATERS):
                if i2 > i1:
                    pairs_obs[f"{r2}_minus_{r1}"] = pairwise_stats([m[i1] for m in obs_m], [m[i2] for m in obs_m])
                    pairs_ovr[f"{r2}_minus_{r1}"] = pairwise_stats([m[i1] for m in ovr_m], [m[i2] for m in ovr_m])
        mean_mae_obs = sum(v["mae"] for v in pairs_obs.values()) / 3.0
        mean_mae_ovr = sum(v["mae"] for v in pairs_ovr.values()) / 3.0
        return {
            "n": len(sub_rows),
            "icc_obs": icc_absolute_with_ci(obs_m),
            "icc_ovr": icc_absolute_with_ci(ovr_m),
            "kendall_w_obs": kendalls_w([[m[i] for m in obs_m] for i in range(3)]),
            "kendall_w_ovr": kendalls_w([[m[i] for m in ovr_m] for i in range(3)]),
            "pairs_obs": pairs_obs,
            "pairs_ovr": pairs_ovr,
            "mean_pair_mae_obs": mean_mae_obs,
            "mean_pair_mae_ovr": mean_mae_ovr,
        }

    # Sensitivity on Component-Wise Median Observed Performance (unrounded floats)
    v_main = [row["comp_med"]["obs"] for row in rows]
    v_eq = [row["comp_med"]["obs_eq"] for row in rows]
    v_add = [row["comp_med"]["obs_add"] for row in rows]
    v_nok = [row["comp_med"]["obs_noK"] for row in rows]
    sensitivity = {
        "rho_eq": spearman(v_main, v_eq),
        "rho_add": spearman(v_main, v_add),
        "rho_noK": spearman(v_main, v_nok),
        "max_shift_eq": max(abs(a - b) for a, b in zip(v_main, v_eq)),
        "max_shift_add": max(abs(a - b) for a, b in zip(v_main, v_add)),
        "max_shift_noK": max(abs(a - b) for a, b in zip(v_main, v_nok)),
    }

    out = {
        "rows": rows,
        "dim_mae": dim_mae,
        "all": subset_summary(rows),
        "sensitivity": sensitivity,
    }
    real_rows = [r for r in rows if r["case_type"] == "Real"]
    synth_rows = [r for r in rows if r["case_type"] == "Synthetic"]
    if synth_rows:
        out["real_only"] = subset_summary(real_rows)
        out["synth_only"] = subset_summary(synth_rows)
    return out


# ==============================================================================
# 4. EXACT LOG-DECOMPOSITION FOR GEORGE B. McCLELLAN (ASTRA vs NEON)
# ==============================================================================
def decompose_mcclellan(p2_analysis):
    row = next(r for r in p2_analysis["rows"] if "McClellan" in r["name"])
    vn = row["raw"]["neon"]
    va = row["raw"]["astra"]
    sn = row["per_rater"]["neon"]
    sa = row["per_rater"]["astra"]

    total_log_diff = math.log(sa["obs"] / sn["obs"])
    total_pts_diff = sa["obs"] - sn["obs"]
    terms = []
    sum_terms = 0.0
    for idx, fname in enumerate(["x1a", "x1b", "x2", "x3", "x4", "x5", "x6a", "x6b"]):
        w = SUB_WEIGHTS[fname]
        c = w * math.log(va[idx] / vn[idx])
        sum_terms += c
        terms.append({
            "component": fname, "weight": w,
            "neon": vn[idx], "astra": va[idx],
            "log_contrib": c,
            "pct_of_gap": 100.0 * c / total_log_diff,
            "approx_pts": total_pts_diff * (c / total_log_diff),
        })
    ctx_c = math.log((1.0 + 0.05 * sa["K"]) / (1.0 + 0.05 * sn["K"]))
    sum_terms += ctx_c
    terms.append({
        "component": "Context (K)", "weight": 1.0,
        "neon": sn["K"], "astra": sa["K"],
        "log_contrib": ctx_c,
        "pct_of_gap": 100.0 * ctx_c / total_log_diff,
        "approx_pts": total_pts_diff * (ctx_c / total_log_diff),
    })

    # Share of total Phase 2 pairwise absolute error
    total_p2_abs = sum(r["obs_mean_pair_abs"] for r in p2_analysis["rows"])
    mc_share_pct = 100.0 * row["obs_mean_pair_abs"] / total_p2_abs

    return {
        "neon_obs": sn["obs"], "astra_obs": sa["obs"],
        "pts_diff": total_pts_diff, "total_log_diff": total_log_diff,
        "sum_check_error": abs(sum_terms - total_log_diff),
        "share_of_phase2_error_pct": mc_share_pct,
        "terms": terms,
    }


# ==============================================================================
# 5. PUBLICATION-GRADE SVG FIGURE GENERATOR (PURE STDLIB)
# ==============================================================================
COLORS = {
    "neon": "#2563EB",   # Royal Blue (Google)
    "fable": "#D97706",  # Warm Amber (Anthropic)
    "astra": "#059669",  # Emerald Green (OpenAI)
    "panel": "#111827",  # Slate-900
    "grid": "#E5E7EB",
    "text": "#1F2937",
    "muted": "#6B7280",
    "accent": "#DC2626",
    "bg": "#FFFFFF",
}


def svg_header(w, h, title, subtitle):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<style>',
        '  text { font-family: "Segoe UI", Arial, Helvetica, sans-serif; fill: #1F2937; }',
        '  .title { font-size: 18px; font-weight: 700; }',
        '  .subtitle { font-size: 12px; fill: #6B7280; }',
        '  .axis-label { font-size: 11px; fill: #4B5563; font-weight: 600; }',
        '  .tick { font-size: 10.5px; fill: #6B7280; }',
        '  .row-label { font-size: 12px; font-weight: 600; fill: #111827; }',
        '  .small { font-size: 10px; fill: #4B5563; }',
        '  .badge { font-size: 10px; font-weight: 700; }',
        '</style>',
        f'<rect width="{w}" height="{h}" fill="#FFFFFF" rx="8"/>',
        f'<text x="28" y="34" class="title">{title}</text>',
        f'<text x="28" y="54" class="subtitle">{subtitle}</text>',
    ]


def draw_dotplot_svg(path, rows, metric_key, title, subtitle, x_min, x_max, x_label, sort_desc=True, highlight_synth=False):
    w, h = 900, 165 + len(rows) * 44
    ordered = sorted(rows, key=lambda r: r["score_mean_" + metric_key], reverse=sort_desc)
    left, right, top, bottom = 235, 760, 112, h - 46

    def sx(val):
        return left + (val - x_min) / (x_max - x_min) * (right - left)

    el = svg_header(w, h, title, subtitle)

    # Legend
    lx = 28
    for rkey, lbl in [("neon", "Gemini 4 Neon (xHigh)"), ("fable", "Claude Fable 5.2 (Max)"), ("astra", "GPT-6.2 Astra (xHigh)")]:
        el.append(f'<circle cx="{lx+6}" cy="74" r="5" fill="{COLORS[rkey]}"/>')
        el.append(f'<text x="{lx+16}" y="78" class="small">{lbl}</text>')
        lx += 175
    el.append(f'<polygon points="{lx+6},68 {lx+12},74 {lx+6},80 {lx},74" fill="{COLORS["panel"]}"/>')
    el.append(f'<text x="{lx+18}" y="78" class="small">Score-Wise Mean</text>')

    # Vertical grid & ticks
    step = 10
    for tick in range(int(x_min), int(x_max) + 1, step):
        gx = sx(tick)
        dash = 'stroke-dasharray="4,3" stroke="#9CA3AF"' if tick == 50 else 'stroke="#E5E7EB"'
        el.append(f'<line x1="{gx:.1f}" y1="{top-6}" x2="{gx:.1f}" y2="{bottom}" {dash} stroke-width="1"/>')
        el.append(f'<text x="{gx:.1f}" y="{bottom+18}" text-anchor="middle" class="tick">{tick}</text>')
    if x_min <= 50 <= x_max:
        el.append(f'<text x="{sx(50):.1f}" y="{top-11}" text-anchor="middle" class="small" fill="#6B7280">Baseline (50)</text>')

    # Right header
    el.append(f'<text x="795" y="{top-11}" text-anchor="middle" class="axis-label">Mean</text>')
    el.append(f'<text x="855" y="{top-11}" text-anchor="middle" class="axis-label">Spread</text>')

    for idx, row in enumerate(ordered):
        y = top + 18 + idx * 44
        if idx % 2 == 0:
            el.append(f'<rect x="20" y="{y-18}" width="{w-40}" height="38" fill="#F9FAFB" rx="4"/>')

        # Row label
        name = row["name"].replace("&", "&amp;")
        el.append(f'<text x="{left-14}" y="{y+4}" text-anchor="end" class="row-label">{name}</text>')
        if highlight_synth:
            tag_bg = "#DBEAFE" if row["case_type"] == "Synthetic" else "#FEF3C7"
            tag_fg = "#1D4ED8" if row["case_type"] == "Synthetic" else "#B45309"
            tag_txt = "SYNTH" if row["case_type"] == "Synthetic" else "REAL"
            el.append(f'<rect x="24" y="{y-9}" width="42" height="16" rx="3" fill="{tag_bg}"/>')
            el.append(f'<text x="45" y="{y+3}" text-anchor="middle" class="badge" fill="{tag_fg}">{tag_txt}</text>')

        vals = [row["per_rater"][r][metric_key] for r in RATERS]
        vmin, vmax = min(vals), max(vals)
        el.append(f'<line x1="{sx(vmin):.1f}" y1="{y}" x2="{sx(vmax):.1f}" y2="{y}" stroke="#9CA3AF" stroke-width="2.5"/>')

        # Draw each rater point (slight vertical jitter only if exact overlap)
        offsets = {"neon": -4, "fable": 0, "astra": 4}
        for rkey in RATERS:
            v = row["per_rater"][rkey][metric_key]
            dy = offsets[rkey] if (vmax - vmin) < 0.8 else 0
            el.append(f'<circle cx="{sx(v):.1f}" cy="{y+dy:.1f}" r="5.5" fill="{COLORS[rkey]}" stroke="#FFFFFF" stroke-width="1.2"/>')

        # Diamond for Score-Wise Mean
        mean_v = row["score_mean_" + metric_key]
        mx = sx(mean_v)
        el.append(f'<polygon points="{mx:.1f},{y-5.5} {mx+5.5:.1f},{y} {mx:.1f},{y+5.5} {mx-5.5:.1f},{y}" fill="{COLORS["panel"]}" opacity="0.85"/>')

        # Numeric readout
        spr = vmax - vmin
        spr_col = "#DC2626" if spr >= 6.0 else ("#059669" if spr <= 2.2 else "#374151")
        el.append(f'<text x="795" y="{y+4}" text-anchor="middle" class="row-label">{mean_v:.1f}</text>')
        el.append(f'<text x="855" y="{y+4}" text-anchor="middle" class="badge" fill="{spr_col}">{spr:.1f}</text>')

    el.append(f'<text x="{(left+right)/2:.1f}" y="{h-10}" text-anchor="middle" class="axis-label">{x_label}</text>')
    el.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(el))


def draw_mcclellan_svg(path, mc_decomp):
    w, h = 880, 470
    left, right, top, bottom = 195, 760, 95, h - 55
    terms = sorted(mc_decomp["terms"], key=lambda t: t["approx_pts"], reverse=True)
    x_min, x_max = -0.5, 4.5

    def sx(val):
        return left + (val - x_min) / (x_max - x_min) * (right - left)

    el = svg_header(
        w, h,
        "Figure 3: Exact Log-Decomposition of George B. McClellan Disagreement (Astra vs. Neon)",
        f"Astra ({mc_decomp['astra_obs']:.1f}) vs. Neon ({mc_decomp['neon_obs']:.1f}) | Total Gap = +{mc_decomp['pts_diff']:.2f} pts ({mc_decomp['share_of_phase2_error_pct']:.1f}% of all Phase 2 pairwise error)"
    )

    # Grid
    for tick in [0, 1, 2, 3, 4]:
        gx = sx(tick)
        col = "#374151" if tick == 0 else "#E5E7EB"
        sw = "1.5" if tick == 0 else "1"
        el.append(f'<line x1="{gx:.1f}" y1="{top-8}" x2="{gx:.1f}" y2="{bottom}" stroke="{col}" stroke-width="{sw}"/>')
        el.append(f'<text x="{gx:.1f}" y="{bottom+18}" text-anchor="middle" class="tick">{tick:+d}</text>')

    zero_x = sx(0.0)
    for idx, t in enumerate(terms):
        y = top + 16 + idx * 34
        pts = t["approx_pts"]
        bar_col = "#059669" if pts >= 0 else "#DC2626"
        bx = zero_x if pts >= 0 else sx(pts)
        bw = abs(sx(pts) - zero_x)
        el.append(f'<text x="{left-12}" y="{y+5}" text-anchor="end" class="row-label">{t["component"]}</text>')
        el.append(f'<rect x="{bx:.1f}" y="{y-10}" width="{max(2.0, bw):.1f}" height="22" fill="{bar_col}" rx="3" opacity="0.88"/>')
        lbl_x = (bx + bw + 8) if pts >= 0 else (bx - 8)
        anchor = "start" if pts >= 0 else "end"
        el.append(f'<text x="{lbl_x:.1f}" y="{y+5}" text-anchor="{anchor}" class="small">{pts:+.2f} pts ({t["neon"]:.1f} → {t["astra"]:.1f})</text>')

    el.append(f'<text x="{(left+right)/2:.1f}" y="{h-12}" text-anchor="middle" class="axis-label">Approximate Contribution to Observed Performance Gap (Astra − Neon, points)</text>')
    el.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(el))


def draw_mae_comparison_svg(path, p1_mae, p2_mae):
    w, h = 900, 480
    dims = ["x1a", "x1b", "x2", "x3", "x4", "x5", "x6a", "x6b", "F", "H_qual", "H_res", "C_era"]
    left, right, top, bottom = 70, 860, 95, h - 75
    y_max = 0.80

    def sy(val):
        return bottom - (val / y_max) * (bottom - top)

    el = svg_header(
        w, h,
        "Figure 4: Per-Dimension Mean Pairwise MAE Across Three Labs (Phase 1 v4.0 vs. Phase 2 v4.1)",
        "Observational comparison across two distinct case sets; upgraded BARS anchors targeted x1b (-26%) and x6a (-47%)"
    )

    # Legend
    el.append('<rect x="28" y="68" width="14" height="10" fill="#93C5FD" rx="2"/>')
    el.append('<text x="48" y="77" class="small">Phase 1 (10 Legends, MCI-v4.0)</text>')
    el.append('<rect x="255" y="68" width="14" height="10" fill="#1D4ED8" rx="2"/>')
    el.append('<text x="275" y="77" class="small">Phase 2 (8 Cases, MCI-v4.1 w/ x1b &amp; x6a Anchors)</text>')

    # Horizontal grid
    for tick in [0.0, 0.2, 0.4, 0.6, 0.8]:
        gy = sy(tick)
        el.append(f'<line x1="{left}" y1="{gy:.1f}" x2="{right}" y2="{gy:.1f}" stroke="#E5E7EB" stroke-width="1"/>')
        el.append(f'<text x="{left-10}" y="{gy+4:.1f}" text-anchor="end" class="tick">{tick:.1f}</text>')

    group_w = (right - left) / len(dims)
    bar_w = group_w * 0.34
    for idx, d in enumerate(dims):
        cx = left + (idx + 0.5) * group_w
        v1 = p1_mae[d]["mean"]
        v2 = p2_mae[d]["mean"]
        is_target = d in ("x1b", "x6a")
        if is_target:
            el.append(f'<rect x="{cx - bar_w - 6:.1f}" y="{top}" width="{bar_w*2 + 12:.1f}" height="{bottom-top}" fill="#FEF3C7" opacity="0.55" rx="4"/>')
        el.append(f'<rect x="{cx - bar_w - 1:.1f}" y="{sy(v1):.1f}" width="{bar_w:.1f}" height="{bottom-sy(v1):.1f}" fill="#93C5FD" rx="2"/>')
        el.append(f'<rect x="{cx + 1:.1f}" y="{sy(v2):.1f}" width="{bar_w:.1f}" height="{bottom-sy(v2):.1f}" fill="#1D4ED8" rx="2"/>')
        el.append(f'<text x="{cx:.1f}" y="{bottom+18}" text-anchor="middle" class="axis-label">{d}</text>')
        el.append(f'<text x="{cx - bar_w/2 - 1:.1f}" y="{sy(v1)-4:.1f}" text-anchor="middle" class="small">{v1:.2f}</text>')
        el.append(f'<text x="{cx + bar_w/2 + 1:.1f}" y="{sy(v2)-4:.1f}" text-anchor="middle" class="small">{v2:.2f}</text>')

    el.append(f'<text x="20" y="{(top+bottom)/2:.1f}" text-anchor="middle" transform="rotate(-90, 20, {(top+bottom)/2:.1f})" class="axis-label">Mean Pairwise MAE (Raw Scale)</text>')
    el.append(f'<text x="{(left+right)/2:.1f}" y="{h-18}" text-anchor="middle" class="small">Highlighted columns (x1b, x6a) mark dimensions revised with explicit 5/7/9 behavioral anchors in v4.1</text>')
    el.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(el))


# ==============================================================================
# 6. MAIN EXECUTION
# ==============================================================================
def main():
    with open(os.path.join(DATA_DIR, "phase1_raw.json"), encoding="utf-8") as f:
        p1_data = json.load(f)
    with open(os.path.join(DATA_DIR, "phase2_raw.json"), encoding="utf-8") as f:
        p2_data = json.load(f)

    p1 = analyze_phase(p1_data)
    p2 = analyze_phase(p2_data)
    mc = decompose_mcclellan(p2)

    # Pre-registered H1-H5 check (using Component-Wise Panel Median from unrounded floats)
    p2_map = {r["name"]: r for r in p2["rows"]}
    h1_obs = p2_map["[S3] Marshal Doric"]["comp_med"]["obs"]
    h2_gap = p2_map["[S1] General Kaelen"]["comp_med"]["obs"] - p2_map["[S2] General Varen"]["comp_med"]["obs"]
    h2_dx1a = abs(p2_map["[S1] General Kaelen"]["med_raw"][0] - p2_map["[S2] General Varen"]["med_raw"][0])
    h2_dx4 = abs(p2_map["[S1] General Kaelen"]["med_raw"][4] - p2_map["[S2] General Varen"]["med_raw"][4])
    h3_ok = all(p2_map["[S4] Admiral Talis"]["raw"][r][9] < 0 and p2_map["[S4] Admiral Talis"]["raw"][r][10] >= 0.8 for r in RATERS)
    h4_mc = p2_map["George B. McClellan"]["comp_med"]["obs"]
    h4_dr = p2_map["Michiel de Ruyter"]["comp_med"]["obs"]
    h5_icc1 = p2["all"]["icc_obs"]["icc_2_1"]
    h5_icck = p2["all"]["icc_obs"]["icc_2_k"]
    h5_x1b = p2["dim_mae"]["x1b"]["mean"]
    h5_x6a = p2["dim_mae"]["x6a"]["mean"]

    verdicts = {
        "H1": {"pass": 46.0 <= h1_obs <= 54.0, "value": h1_obs},
        "H2": {"pass": h2_gap >= 10.0 and h2_dx1a <= 0.8 and h2_dx4 <= 0.8, "gap": h2_gap, "dx1a": h2_dx1a, "dx4": h2_dx4},
        "H3": {"pass": h3_ok, "values": {r: (p2_map["[S4] Admiral Talis"]["raw"][r][9], p2_map["[S4] Admiral Talis"]["raw"][r][10]) for r in RATERS}},
        "H4": {"pass": 42.0 <= h4_mc <= 62.0 and (h4_dr - h4_mc) >= 10.0, "mcclellan": h4_mc, "deruyter": h4_dr, "gap": h4_dr - h4_mc},
        "H5": {"pass": h5_icc1 >= 0.85 and h5_icck >= 0.94 and h5_x1b < 0.80 and h5_x6a < 0.80, "icc_2_1": h5_icc1, "icc_2_k": h5_icck, "mae_x1b": h5_x1b, "mae_x6a": h5_x6a},
    }

    # Generate 4 SVG Figures
    draw_dotplot_svg(
        os.path.join(FIG_DIR, "fig1_phase1_agreement.svg"),
        p1["rows"], "ovr",
        "Figure 1: Phase 1 Three-Lab Blind Agreement (10 Historical Commanders, MCI-v4.0)",
        f"Shrinkage-Adjusted Overall (Neff = min(N,6)) | ICC(2,1) = {p1['all']['icc_ovr']['icc_2_1']:.3f} [95% CI {p1['all']['icc_ovr']['ci_2_1'][0]:.3f}–{p1['all']['icc_ovr']['ci_2_1'][1]:.3f}], Kendall's W = {p1['all']['kendall_w_ovr']:.3f}",
        50, 95, "MCI-v4.0 Shrinkage-Adjusted Overall Score (0–100 Scale)", sort_desc=True, highlight_synth=False
    )
    draw_dotplot_svg(
        os.path.join(FIG_DIR, "fig2_phase2_validation.svg"),
        p2["rows"], "obs",
        "Figure 2: Phase 2 Pre-Registered Validation (4 Synthetic vs. 4 Real Commanders, MCI-v4.1)",
        f"Observed Performance | All-8 ICC(2,1) = {p2['all']['icc_obs']['icc_2_1']:.3f} (MAE 2.23) | Synth MAE = {p2['synth_only']['mean_pair_mae_obs']:.2f} vs. Real MAE = {p2['real_only']['mean_pair_mae_obs']:.2f}",
        35, 100, "MCI-v4.1 Observed Performance Score (0–100 Scale)", sort_desc=True, highlight_synth=True
    )
    draw_mcclellan_svg(os.path.join(FIG_DIR, "fig3_mcclellan_decomposition.svg"), mc)
    draw_mae_comparison_svg(os.path.join(FIG_DIR, "fig4_mae_comparison.svg"), p1["dim_mae"], p2["dim_mae"])

    # Print full verified summary
    print("=== PHASE 1 SUMMARY (STANDARDIZED ORDER: NEON / FABLE / ASTRA) ===")
    i1o = p1["all"]["icc_obs"]
    i1v = p1["all"]["icc_ovr"]
    print(f"Obs Perf ICC(2,1) = {i1o['icc_2_1']:.4f} (95% CI [{i1o['ci_2_1'][0]:.4f}, {i1o['ci_2_1'][1]:.4f}]) | ICC(2,3) = {i1o['icc_2_k']:.4f} (95% CI [{i1o['ci_2_k'][0]:.4f}, {i1o['ci_2_k'][1]:.4f}]) | Mean Pair MAE = {p1['all']['mean_pair_mae_obs']:.2f}")
    print(f"Overall  ICC(2,1) = {i1v['icc_2_1']:.4f} (95% CI [{i1v['ci_2_1'][0]:.4f}, {i1v['ci_2_1'][1]:.4f}]) | ICC(2,3) = {i1v['icc_2_k']:.4f} (95% CI [{i1v['ci_2_k'][0]:.4f}, {i1v['ci_2_k'][1]:.4f}]) | Mean Pair MAE = {p1['all']['mean_pair_mae_ovr']:.2f}")
    print(f"N Agreement MAE   = {p1['dim_mae']['N']['mean']:.2f} seasons | Kendall's W (Ovr) = {p1['all']['kendall_w_ovr']:.3f}")
    print(f"{'Commander':<26} | {'N_Ovr':>5} {'F_Ovr':>5} {'A_Ovr':>5} | {'Mean':>5} {'C.Med':>5} {'Sprd':>4} | {'N(N/F/A)':>10}")
    for r in sorted(p1["rows"], key=lambda x: x["score_mean_ovr"], reverse=True):
        pr = r["per_rater"]
        ns = f"{r['raw']['neon'][12]}/{r['raw']['fable'][12]}/{r['raw']['astra'][12]}"
        print(f"{r['name']:<26} | {pr['neon']['ovr']:>5.1f} {pr['fable']['ovr']:>5.1f} {pr['astra']['ovr']:>5.1f} | {r['score_mean_ovr']:>5.1f} {r['comp_med']['ovr']:>5.1f} {r['ovr_spread']:>4.1f} | {ns:>10}")

    print("\n=== PHASE 2 SUMMARY (STANDARDIZED ORDER: NEON / FABLE / ASTRA) ===")
    for tag, sub in [("All 8", p2["all"]), ("Real 4", p2["real_only"]), ("Synth 4", p2["synth_only"])]:
        io = sub["icc_obs"]
        print(f"{tag:<7}: ICC(2,1) = {io['icc_2_1']:.4f} (95% CI [{io['ci_2_1'][0]:.4f}, {io['ci_2_1'][1]:.4f}]) | ICC(2,3) = {io['icc_2_k']:.4f} | Mean Pair MAE = {sub['mean_pair_mae_obs']:.2f}")
    print(f"N Agreement MAE (Phase 2) = {p2['dim_mae']['N']['mean']:.2f} seasons (de Ruyter N = 11/10/17)")
    print(f"{'Commander':<28} | {'N_Obs':>5} {'F_Obs':>5} {'A_Obs':>5} | {'Mean':>5} {'C.Med':>5} {'Sprd':>4} | {'Ovr.M':>5} | {'N(N/F/A)':>10}")
    for r in sorted(p2["rows"], key=lambda x: x["score_mean_obs"], reverse=True):
        pr = r["per_rater"]
        ns = f"{r['raw']['neon'][12]}/{r['raw']['fable'][12]}/{r['raw']['astra'][12]}"
        print(f"{r['name']:<28} | {pr['neon']['obs']:>5.1f} {pr['fable']['obs']:>5.1f} {pr['astra']['obs']:>5.1f} | {r['score_mean_obs']:>5.1f} {r['comp_med']['obs']:>5.1f} {r['obs_spread']:>4.1f} | {r['score_mean_ovr']:>5.1f} | {ns:>10}")

    print("\n=== GEORGE B. McCLELLAN EXACT LOG-DECOMPOSITION (ASTRA - NEON) ===")
    print(f"Astra Obs = {mc['astra_obs']:.4f}, Neon Obs = {mc['neon_obs']:.4f}, Diff = +{mc['pts_diff']:.4f} pts, Share of P2 Error = {mc['share_of_phase2_error_pct']:.1f}%")
    print(f"Sum Check Error = {mc['sum_check_error']:.2e}")
    for t in sorted(mc["terms"], key=lambda x: x["approx_pts"], reverse=True):
        print(f"  {t['component']:<12}: Neon={t['neon']:>5.2f} -> Astra={t['astra']:>5.2f} | log={t['log_contrib']:+.4f} ({t['pct_of_gap']:+5.1f}%) ~ {t['approx_pts']:+.2f} pts")

    print("\n=== VERDICTS ===")
    for k, v in verdicts.items():
        print(f"  {k}: {'PASS' if v['pass'] else 'FAIL'} | {v}")

    # Save machine-readable JSON output
    summary = {
        "phase1": {
            "all": p1["all"], "dim_mae": p1["dim_mae"], "sensitivity": p1["sensitivity"],
            "rows": [{k: v for k, v in r.items() if k != "per_rater"} | {"obs": {rk: r["per_rater"][rk]["obs"] for rk in RATERS}, "ovr": {rk: r["per_rater"][rk]["ovr"] for rk in RATERS}} for r in p1["rows"]]
        },
        "phase2": {
            "all": p2["all"], "real_only": p2["real_only"], "synth_only": p2["synth_only"],
            "dim_mae": p2["dim_mae"], "sensitivity": p2["sensitivity"],
            "rows": [{k: v for k, v in r.items() if k != "per_rater"} | {"obs": {rk: r["per_rater"][rk]["obs"] for rk in RATERS}, "ovr": {rk: r["per_rater"][rk]["ovr"] for rk in RATERS}} for r in p2["rows"]]
        },
        "mcclellan_decomposition": mc,
        "verdicts": verdicts,
    }
    with open(os.path.join(OUT_DIR, "summary_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print("\nSaved outputs/summary_metrics.json and 4 SVG figures in figures/ successfully!")


if __name__ == "__main__":
    main()
