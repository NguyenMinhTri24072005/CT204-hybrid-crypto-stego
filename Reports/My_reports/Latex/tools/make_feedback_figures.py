r"""Sinh biểu đồ và số liệu cho các mục sửa theo nhận xét giảng viên (Phase 8 – giai đoạn PF).

Chạy từ thư mục SOURCES:

    .\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\make_feedback_figures.py

Đầu vào : SOURCES/results/paper/feedback/
            ablation_{B,Bold,A8000}.csv     (bảng dài: ước lượng + KTC 95 % + kiểm định)
            AB-B/ablation_results.csv       (từng ảnh: phân bố p̂ của RS/WS)
            secret_provenance.json          (tỷ lệ nén của ảnh coins cũ và coins MATLAB)
Đầu ra  : figures/generated/pf_*.png, tools/out/feedback.json,
          tables/generated/ablation_*.tex (chép nguyên văn từ results/paper/feedback/tables/)

Script chỉ đọc CSV/JSON, không ghi vào SOURCES/results. Mọi số liệu đo trên Colab (8 vCPU);
AB-B chạy 1 tiến trình nên cột thời gian của AB-B là cột thời gian dùng để so sánh.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

LATEX_DIR = Path(__file__).resolve().parents[1]
SOURCES = LATEX_DIR.parents[2] / "SOURCES"
FB = SOURCES / "results" / "paper" / "feedback"
OUT_GEN = LATEX_DIR / "figures" / "generated"
OUT_JSON = LATEX_DIR / "tools" / "out"
OUT_TAB = LATEX_DIR / "tables" / "generated"
OUT_GEN.mkdir(parents=True, exist_ok=True)
OUT_JSON.mkdir(parents=True, exist_ok=True)
OUT_TAB.mkdir(parents=True, exist_ok=True)

CIPHERS = ["3des", "aes", "chaotic"]
CIPHER_LABEL = {"3des": "3DES", "aes": "AES-128", "chaotic": "Chaotic"}
CELLS = ["TH", "+C1", "+C2", "+C1+C2"]
# Tên ô đọc được ngay: TH = pipeline gốc (tái hiện), C1 = nén png trước khi mã hóa, C2 = LSB matching.
CELL_LABEL = {"TH": "Gốc (tái hiện)", "+C1": "+ Nén png", "+C2": "+ LSB matching", "+C1+C2": "+ Nén + matching"}
CELL_TICK = {"TH": "Gốc\n(tái hiện)", "+C1": "+ Nén\npng", "+C2": "+ LSB\nmatching", "+C1+C2": "+ Nén +\nmatching"}
# Bảng màu 4 ô theo thứ tự cố định (đã kiểm tra CVD, ΔE kề nhau >= 12.6). Cam và xanh ngọc dưới
# 3:1 so với nền trắng nên mọi cột đều có nhãn số trực tiếp.
COL_CELL = {"TH": "#257de0", "+C1": "#f47230", "+C2": "#00b894", "+C1+C2": "#6a4ce2"}
C_COVER = "#666666"          # ảnh phủ sạch (vai trò tham chiếu, không phải một chuỗi dữ liệu)
C_MATLAB, C_OLD = "#257de0", "#f47230"
INK2 = "#666666"

plt.rcParams.update({
    "font.family": "Times New Roman",
    "mathtext.fontset": "stix",
    "font.size": 10,
    "axes.titlesize": 10.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": "#e5e5e5",
    "grid.linewidth": 0.6,
    "axes.axisbelow": True,
    "legend.frameon": False,
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
})


# ------------------------------------------------------------------------------ dữ liệu
def load() -> dict:
    d = {t: pd.read_csv(FB / f"ablation_{t}.csv") for t in ("B", "Bold", "A8000", "A")}
    d["prov"] = json.loads((FB / "secret_provenance.json").read_text(encoding="utf-8"))
    cols = ["image_index", "cipher", "codec", "stego_mode", "rs_phat", "ws_phat", "rs_phat_cover",
            "ws_phat_cover", "cover_used_h", "cover_used_w"]
    d["B_rows"] = pd.read_csv(FB / "AB-B" / "ablation_results.csv", usecols=cols)
    d["A_rows"] = pd.read_csv(FB / "AB-A8000" / "ablation_results.csv", usecols=cols)
    return d


def est(tab: pd.DataFrame, cipher: str, metric: str, cell: str) -> tuple[float, float, float]:
    r = tab[(tab.cipher == cipher) & (tab.metric == metric) & (tab.cell == cell)]
    if r.empty:
        return np.nan, np.nan, np.nan
    r = r.iloc[0]
    return float(r.estimate), float(r.ci_lo), float(r.ci_hi)


def cell_of(codec: str, mode: str) -> str:
    return {("none", "replacement"): "TH", ("png", "replacement"): "+C1",
            ("none", "matching"): "+C2", ("png", "matching"): "+C1+C2"}[(codec, mode)]


def err(vals):
    """yerr từ danh sách (ước lượng, lo, hi); KTC thiếu thì vạch lỗi = 0."""
    lo = [max(0.0, v - l) if np.isfinite(l) else 0.0 for v, l, _ in vals]
    hi = [max(0.0, h - v) if np.isfinite(h) else 0.0 for v, _, h in vals]
    return np.array([lo, hi])


def label_bars(ax, bars, texts, size=7.5, dy=2, tops=None, rotation=0):
    """Nhãn số trên đầu cột; ``tops`` = đầu vạch KTC để nhãn không đè lên vạch lỗi."""
    tops = [b.get_height() for b in bars] if tops is None else tops
    for b, t, y in zip(bars, texts, tops):
        ax.annotate(t, (b.get_x() + b.get_width() / 2, y), xytext=(0, dy), rotation=rotation,
                    textcoords="offset points", ha="center", va="bottom", fontsize=size)


def tops_of(vals):
    return [h if np.isfinite(h) else v for v, _, h in vals]


def cell_legend(fig, ncol=4, y=1.02):
    handles = [plt.Rectangle((0, 0), 1, 1, color=COL_CELL[c]) for c in CELLS]
    fig.legend(handles, [CELL_LABEL[c] for c in CELLS], ncol=ncol, loc="upper center",
               bbox_to_anchor=(0.5, y), handlelength=1.0, columnspacing=1.4)


# ------------------------------------------------------------------------------ hình 1: chất lượng
def fig_quality(B: pd.DataFrame) -> None:
    """Kịch bản B, AES: bpp, PSNR, KL histogram của 4 ô (small multiples, mỗi chỉ số một trục)."""
    panels = [("bpp", "Tải nhúng (bpp)", 1.0, "{:.3f}", (0, 1.15)),
              ("psnr", "PSNR (dB)", 1.0, "{:.2f}", (50, 54.6)),
              ("kl_hist", r"KL histogram ($\times10^{-3}$ bit)", 1e3, "{:.2f}", (0, 15))]
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.5))
    x = np.arange(len(CELLS))
    for ax, (m, title, scale, fmt, ylim) in zip(axes, panels):
        vals = [tuple(v * scale for v in est(B, "aes", m, c)) for c in CELLS]
        bars = ax.bar(x, [v[0] for v in vals], 0.62, color=[COL_CELL[c] for c in CELLS],
                      yerr=err(vals), error_kw={"elinewidth": 0.8, "capsize": 2, "ecolor": "#333333"})
        label_bars(ax, bars, [fmt.format(v[0]) for v in vals], tops=tops_of(vals))
        ax.set_xticks(x, [CELL_TICK[c] for c in CELLS], fontsize=8)
        ax.set_title(title)
        ax.set_ylim(*ylim)
    fig.tight_layout(w_pad=1.2)
    cell_legend(fig, y=1.08)
    fig.savefig(OUT_GEN / "pf_ablation_quality.png")
    plt.close(fig)


# ------------------------------------------------------------------------------ hình 2: phát hiện
DETECTORS = [("chi2", r"$\chi^2$"), ("rs", "RS"), ("spa", "SPA"), ("ws", "WS")]


def fig_detect(B: pd.DataFrame, A: pd.DataFrame) -> None:
    """AUC (KTC 95 %) của 4 bộ phát hiện cho 4 ô, kịch bản B và A (8000 ảnh), AES."""
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.9), sharey=True)
    w = 0.2
    x = np.arange(len(DETECTORS))
    for ax, (tab, title) in zip(axes, [(B, "Kịch bản B (156×156, k = 1)"),
                                       (A, "Kịch bản A (246×300, k = 2–3)")]):
        for j, c in enumerate(CELLS):
            vals = [est(tab, "aes", f"auc_{d}", c) for d, _ in DETECTORS]
            bars = ax.bar(x + (j - 1.5) * w, [v[0] for v in vals], w - 0.02, color=COL_CELL[c],
                          yerr=err(vals), error_kw={"elinewidth": 0.6, "capsize": 1.2, "ecolor": "#333333"})
            label_bars(ax, bars, [f"{v[0]:.2f}" for v in vals], size=6.2, dy=1.5, tops=tops_of(vals),
                       rotation=90)
        ax.axhline(0.5, color=INK2, lw=0.9, ls="--")
        ax.set_xticks(x, [lab for _, lab in DETECTORS])
        ax.set_ylim(0.3, 1.16)
        ax.set_yticks([0.3, 0.5, 0.7, 0.9, 1.0], ["0.3", "0.5\nđoán mò", "0.7", "0.9", "1.0"])
        ax.set_title(title)
    axes[0].set_ylabel("AUC (ảnh phủ sạch so với stego)")
    fig.tight_layout(w_pad=1.0)
    cell_legend(fig, y=1.07)
    fig.savefig(OUT_GEN / "pf_detect_auc.png")
    plt.close(fig)


# ------------------------------------------------------------------------------ hình 3: phân bố p̂
def fig_phat(rows: pd.DataFrame) -> None:
    """Kịch bản B, AES: phân bố p̂ của RS và WS trên ảnh phủ sạch so với ảnh stego, mỗi ô một cột."""
    r = rows[rows.cipher == "aes"].copy()
    r["cell"] = [cell_of(c, m) for c, m in zip(r.codec, r.stego_mode)]
    bins = np.linspace(-0.3, 1.3, 65)
    fig, axes = plt.subplots(2, 4, figsize=(7.6, 3.6), sharex=True)
    for i, (det, lab) in enumerate([("rs", "RS"), ("ws", "WS")]):
        for j, c in enumerate(CELLS):
            ax = axes[i, j]
            s = r[r.cell == c]
            cov = np.clip(s[f"{det}_phat_cover"].to_numpy(), bins[0], bins[-1])
            stg = np.clip(s[f"{det}_phat"].to_numpy(), bins[0], bins[-1])
            ax.hist(stg, bins=bins, color=COL_CELL[c], alpha=0.85, label="stego")
            ax.hist(cov, bins=bins, histtype="step", color=C_COVER, lw=1.1, label="ảnh phủ sạch")
            ax.set_yticks([])
            ax.grid(False)
            ax.spines["left"].set_visible(False)
            if i == 0:
                ax.set_title(CELL_LABEL[c])
            if j == 0:
                ax.set_ylabel(f"{lab}: $\\hat p$", fontsize=9.5)
            ax.text(0.97, 0.93, f"TB {np.mean(s[f'{det}_phat']):.2f}", transform=ax.transAxes,
                    ha="right", va="top", fontsize=7.5,
                    bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0})
    for ax in axes[1]:
        ax.set_xticks([0, 0.5, 1.0])
        ax.set_xlabel(r"$\hat p$ ước lượng", fontsize=8.5)
    handles = [plt.Rectangle((0, 0), 1, 1, color="#999999"),
               plt.Line2D([0], [0], color=C_COVER, lw=1.1)]
    fig.tight_layout(h_pad=0.6, w_pad=0.6)
    fig.legend(handles, ["ảnh stego (màu của ô)", "ảnh phủ sạch"], ncol=2, loc="upper center",
               bbox_to_anchor=(0.5, 1.07))
    fig.savefig(OUT_GEN / "pf_phat_dist.png")
    plt.close(fig)


# ------------------------------------------------------------------------------ hình 4: ảnh bí mật
def fig_secret(prov: dict, B: pd.DataFrame, Bold: pd.DataFrame) -> None:
    """(a) tỷ lệ nén coins cũ và coins MATLAB (kịch bản B); (b) bpp và AUC-χ² của +C1 theo ảnh bí mật."""
    imgs = prov["images"]
    codecs = ["zlib", "lzma", "png"]
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.5))
    x = np.arange(len(codecs))
    w = 0.36
    series = [("matlab", "coins MATLAB (đúng ảnh)", C_MATLAB), ("old_substitute", "coins cũ (scikit-image)", C_OLD)]
    for j, (key, _, col) in enumerate(series):
        vals = [imgs[key]["scenario_B"][c]["compress_ratio"] for c in codecs]
        bars = axes[0].bar(x + (j - 0.5) * w, vals, w - 0.03, color=col)
        label_bars(axes[0], bars, [f"{v:.2f}" for v in vals], size=7)
    axes[0].set_xticks(x, codecs)
    axes[0].set_ylim(0, 2.3)
    axes[0].set_title("(a) Tỷ lệ nén, 156×156")

    for ax, (m, title, fmt, ylim) in zip(axes[1:], [("bpp", "(b) Tải nhúng khi nén png (bpp)", "{:.3f}", (0, 0.8)),
                                                   ("auc_chi2", r"(c) AUC $\chi^2$ khi nén png", "{:.3f}", (0.5, 0.9))]):
        vals = [est(B, "aes", m, "+C1"), est(Bold, "aes", m, "+C1")]
        bars = ax.bar([0, 1], [v[0] for v in vals], 0.55, color=[C_MATLAB, C_OLD], yerr=err(vals),
                      error_kw={"elinewidth": 0.8, "capsize": 2, "ecolor": "#333333"})
        label_bars(ax, bars, [fmt.format(v[0]) for v in vals], tops=tops_of(vals))
        ax.set_xticks([0, 1], ["MATLAB", "cũ"])
        ax.set_ylim(*ylim)
        ax.set_title(title)
    fig.tight_layout(w_pad=1.2)
    fig.legend([plt.Rectangle((0, 0), 1, 1, color=c) for _, _, c in series], [lab for _, lab, _ in series],
               ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.08))
    fig.savefig(OUT_GEN / "pf_secret_old_vs_matlab.png")
    plt.close(fig)


# ------------------------------------------------------------------------------ hình 5: phóng ảnh phủ
def fig_resize(A: pd.DataFrame, rows: pd.DataFrame) -> None:
    """Kịch bản A (8000 ảnh, AES): PSNR so với ảnh phủ đã dùng và PSNR quy về 256×256 (R2)."""
    r = rows[rows.cipher == "aes"].copy()
    r["cell"] = [cell_of(c, m) for c, m in zip(r.codec, r.stego_mode)]
    size = {c: f"{int(s.cover_used_h.mode()[0])}×{int(s.cover_used_w.mode()[0])}" for c, s in r.groupby("cell")}
    fig, ax = plt.subplots(figsize=(6.4, 2.7))
    x = np.arange(len(CELLS))
    w = 0.36
    series = [("psnr", "PSNR so với ảnh phủ đã dùng", "#257de0"),
              ("psnr_orig", "PSNR quy về ảnh phủ gốc 256×256 (xấp xỉ)", "#f47230")]
    for j, (m, lab, col) in enumerate(series):
        vals = [est(A, "aes", m, c) for c in CELLS]
        bars = ax.bar(x + (j - 0.5) * w, [v[0] for v in vals], w - 0.03, color=col, label=lab,
                      yerr=err(vals), error_kw={"elinewidth": 0.7, "capsize": 1.5, "ecolor": "#333333"})
        label_bars(ax, bars, [f"{v[0]:.2f}" for v in vals], size=7.5, tops=tops_of(vals))
    ticks = []
    for c in CELLS:
        k = est(A, "aes", "num_lsb", c)[0]
        scaled = est(A, "aes", "was_scaled_up", c)[0] > 0.5
        ticks.append(f"{CELL_LABEL[c]}\n$k={k:.0f}$, {size[c]}" + (" (phóng)" if scaled else ""))
    ax.set_xticks(x, ticks, fontsize=8.5)
    ax.set_ylim(30, 50)
    ax.set_ylabel("PSNR (dB)")
    ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.2), fontsize=8.5)
    fig.savefig(OUT_GEN / "pf_scenario_A_resize.png")
    plt.close(fig)


# ------------------------------------------------------------------------------ hình 6: thời gian
def fig_time(B: pd.DataFrame) -> None:
    """Kịch bản B (1 tiến trình): thời gian mã hóa và tổng thời gian nén + mã hóa, thang log."""
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.7), sharey=True)
    w = 0.2
    x = np.arange(len(CIPHERS))
    for ax, (m, title) in zip(axes, [("enc_time_s", "(a) Thời gian mã hóa (EncTime)"),
                                     ("total_time_s", "(b) Tổng thời gian nén + mã hóa")]):
        for j, c in enumerate(CELLS):
            vals = [tuple(v * 1e6 for v in est(B, ci, m, c)) for ci in CIPHERS]
            bars = ax.bar(x + (j - 1.5) * w, [v[0] for v in vals], w - 0.02, color=COL_CELL[c])
            label_bars(ax, bars, [f"{v[0]:.0f}" for v in vals], size=6.2, dy=1)
        ax.set_yscale("log")
        ax.set_ylim(5, 2e4)
        ax.set_xticks(x, [CIPHER_LABEL[c] for c in CIPHERS])
        ax.set_title(title)
    axes[0].set_ylabel("µs / ảnh (thang log)")
    fig.tight_layout(w_pad=1.0)
    cell_legend(fig, y=1.07)
    fig.savefig(OUT_GEN / "pf_time.png")
    plt.close(fig)


# ------------------------------------------------------------------------------ số liệu cho văn bản
KEY_METRICS = ["bpp", "num_lsb", "was_scaled_up", "compress_ratio", "mse", "psnr", "psnr_orig", "ssim",
               "change_rate", "embed_eff", "kl_hist", "enc_time_s", "compress_time_s", "total_time_s",
               "npcr_enc", "uaci_enc", "corr_enc", "entropy_enc", "entropy_stego", "chi2_flagged",
               "rs_phat", "spa_phat", "ws_phat", "auc_chi2", "auc_rs", "auc_spa", "auc_ws",
               "pe_chi2", "pe_rs", "pe_spa", "pe_ws"]


def summary(d: dict) -> dict:
    out = {"source": str(FB.relative_to(SOURCES)), "scenarios": {}}
    for t in ("B", "Bold", "A8000", "A"):
        tab = d[t]
        sc = {}
        for ci in CIPHERS:
            sc[ci] = {}
            for m in KEY_METRICS:
                row = {}
                for c in ["BB"] + CELLS:
                    r = tab[(tab.cipher == ci) & (tab.metric == m) & (tab.cell == c)]
                    if r.empty:
                        continue
                    r = r.iloc[0]
                    v = r.paper_value if c == "BB" else r.estimate
                    if pd.notna(v):
                        row[c] = {"est": float(v)}
                        for k in ("ci_lo", "ci_hi", "diff_vs_th", "p_holm", "match"):
                            if c != "BB" and pd.notna(r[k]):
                                row[c][k] = r[k] if isinstance(r[k], str) else float(r[k])
                if row:
                    sc[ci][m] = row
        out["scenarios"][t] = sc
    imgs = d["prov"]["images"]
    out["compress_ratio_secret"] = {
        k: {s: {c: imgs[k][s][c]["compress_ratio"] for c in ("zlib", "lzma", "png")}
            for s in ("scenario_A", "scenario_B")} for k in ("matlab", "old_substitute")}
    return out


def copy_tables() -> list[str]:
    """Chép nguyên văn các bảng ablation .tex (do build_ablation_tables.py sinh) vào báo cáo,
    để báo cáo biên dịch được mà không cần đường dẫn sang SOURCES/results. Chỉ chuẩn hóa xuống dòng."""
    names = []
    for src in sorted((FB / "tables").glob("ablation_*.tex")):
        text = src.read_text(encoding="utf-8").replace("\r\n", "\n")
        (OUT_TAB / src.name).write_text(text, encoding="utf-8", newline="\n")
        names.append(src.name)
    return names


def main() -> None:
    d = load()
    tabs = copy_tables()
    fig_quality(d["B"])
    fig_detect(d["B"], d["A8000"])
    fig_phat(d["B_rows"])
    fig_secret(d["prov"], d["B"], d["Bold"])
    fig_resize(d["A8000"], d["A_rows"])
    fig_time(d["B"])
    (OUT_JSON / "feedback.json").write_text(json.dumps(summary(d), ensure_ascii=False, indent=1),
                                            encoding="utf-8")
    print("Đã ghi:", sorted(p.name for p in OUT_GEN.glob("pf_*.png")), "và tools/out/feedback.json")
    print("Đã chép", len(tabs), "bảng vào tables/generated/")


if __name__ == "__main__":
    main()
