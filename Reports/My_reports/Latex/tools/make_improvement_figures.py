r"""Sinh biểu đồ và số liệu cho mục "Cải tiến C1 + C2" của báo cáo (Phase 7 – I5).

Chạy từ thư mục SOURCES:

    .\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\make_improvement_figures.py

Đầu vào : SOURCES/results/benchmark_{results,summary_table2}.csv (8.000 ảnh, pipeline gốc),
          SOURCES/results/baseline_rerun/*, SOURCES/results/improvements/* (lượt A–D + toàn phần),
          tools/out/experiments.json (tỷ lệ PoV χ² của pipeline gốc trên 8.000 ảnh)
Đầu ra  : figures/generated/imp_*.png, tools/out/improvements.json

Script chỉ đọc CSV/manifest, không ghi vào SOURCES/results.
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
RES = SOURCES / "results"
IMP = RES / "improvements"
OUT_GEN = LATEX_DIR / "figures" / "generated"
OUT_JSON = LATEX_DIR / "tools" / "out"
OUT_GEN.mkdir(parents=True, exist_ok=True)
OUT_JSON.mkdir(parents=True, exist_ok=True)

CIPHERS = ["3des", "aes", "chaotic"]
LABELS = {"3des": "3DES", "aes": "AES-128", "chaotic": "Chaotic"}
CODECS = ["none", "zlib", "lzma", "png"]
# Màu cố định theo thực thể (bảng màu đã kiểm tra CVD); giá trị luôn có nhãn số đi kèm.
C_BASE, C_IMP, C_COVER, C_CMP = "#9ca3af", "#257de0", "#666666", "#f47230"
COL_CODEC = {"none": C_BASE, "zlib": "#257de0", "lzma": "#f47230", "png": "#00b894"}
COL_MODE = {"replacement": "#f47230", "matching": "#257de0"}
COL_CIPHER = {"3des": "#257de0", "aes": "#f47230", "chaotic": "#00b894"}

plt.rcParams.update({
    "font.family": "Times New Roman",
    "mathtext.fontset": "stix",
    "font.size": 10,
    "axes.titlesize": 10.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#e5e5e5",
    "grid.linewidth": 0.6,
    "axes.axisbelow": True,
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
})


def bar_labels(ax, bars, values, fmt, size=8.0):
    for b, v in zip(bars, values):
        ax.annotate(fmt(v), (b.get_x() + b.get_width() / 2, b.get_height()), xytext=(0, 2),
                    textcoords="offset points", ha="center", va="bottom", fontsize=size)


def load():
    d = {
        "official": pd.read_csv(RES / "benchmark_results.csv"),
        "official_sum": pd.read_csv(RES / "benchmark_summary_table2.csv").set_index("cipher"),
        "base_sum": pd.read_csv(RES / "baseline_rerun" / "benchmark_summary_table2.csv").set_index("cipher"),
        "A": pd.read_csv(IMP / "improvements_results.csv"),
        "A_sum": pd.read_csv(IMP / "improvements_summary_table2.csv"),
        "B": pd.read_csv(IMP / "runB_matching_2x2_results.csv"),
        "C": pd.read_csv(IMP / "runC_dataset_secret_results.csv"),
        "D": pd.read_csv(IMP / "single" / "improvements_single.csv"),
        "F": pd.read_csv(IMP / "full8000_png_matching_results.csv"),
        "F_sum": pd.read_csv(IMP / "full8000_png_matching_summary_table2.csv").set_index("cipher"),
    }
    exp = LATEX_DIR / "tools" / "out" / "experiments.json"
    d["steg"] = json.loads(exp.read_text(encoding="utf-8"))["steganalysis"]
    return d


def fig_coins(D):
    sub = D[D.cipher == "aes"].set_index(["codec", "stego_mode"])
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    x = np.arange(len(CODECS))
    w = 0.38
    for j, mode in enumerate(["replacement", "matching"]):
        vals = [sub.loc[(c, mode), "psnr"] for c in CODECS]
        ks = [int(sub.loc[(c, mode), "num_lsb"]) for c in CODECS]
        bars = ax.bar(x + (j - 0.5) * w, vals, w - 0.03, color=COL_MODE[mode], label=mode)
        for b, v, k in zip(bars, vals, ks):
            ax.annotate(f"{v:.2f}\n$k={k}$", (b.get_x() + b.get_width() / 2, v), xytext=(0, 2),
                        textcoords="offset points", ha="center", va="bottom", fontsize=7.5)
    ax.set_xticks(x, CODECS)
    ax.set_ylim(30, 51)
    ax.set_ylabel("PSNR (dB)")
    ax.legend(frameon=False, ncol=2, loc="upper left")
    fig.savefig(OUT_GEN / "imp_coins_psnr.png")
    plt.close(fig)


def fig_screening(A_sum):
    sa = A_sum[A_sum.cipher == "aes"].set_index("codec").loc[CODECS]
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.5))
    panels = [("avg_bpp", "Tải nhúng (bpp)", "{:.3f}", None),
              ("avg_psnr", "PSNR (dB)", "{:.2f}", (50, 53.6)),
              ("chi2_flagged_rate", "Bị PoV $\\chi^2$ phát hiện (%)", "{:.1f}", (0, 110))]
    for ax, (col, title, fmt, ylim) in zip(axes, panels):
        vals = sa[col] * (100 if col == "chi2_flagged_rate" else 1)
        bars = ax.bar(CODECS, vals, color=[COL_CODEC[c] for c in CODECS], width=0.62)
        bar_labels(ax, bars, vals, fmt.format, size=7.5)
        ax.set_title(title)
        if ylim:
            ax.set_ylim(*ylim)
        if col == "chi2_flagged_rate":
            cov = 100 * sa.chi2_flagged_rate_cover.iloc[0]
            ax.axhline(cov, color=C_COVER, ls="--", lw=0.9, label=f"ảnh phủ sạch ({cov:.1f}%)")
            ax.legend(frameon=False, fontsize=7.5, loc="upper right")
        ax.tick_params(axis="x", labelsize=8.5)
    fig.tight_layout()
    fig.savefig(OUT_GEN / "imp_screening_codecs.png")
    plt.close(fig)


def fig_ratio_natural(C):
    cp = C[C.codec == "png"]
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.6), gridspec_kw={"width_ratios": [1.15, 1]})
    ax = axes[0]
    ax.hist(cp.compress_ratio, bins=np.arange(1.0, 3.01, 0.05), color=COL_CODEC["png"], edgecolor="white",
            linewidth=0.5)
    med = cp.compress_ratio.median()
    ax.axvline(med, color="#191919", lw=0.9, ls="--")
    ax.annotate(f"trung vị {med:.2f}", (med, ax.get_ylim()[1] * 0.9), xytext=(4, 0), textcoords="offset points",
                fontsize=8)
    ax.set_xlabel("compress_ratio $= HW/\\mathrm{len(blob)}$")
    ax.set_ylabel("Số ảnh")
    ax = axes[1]
    classes = sorted(cp.class_name.unique())
    ax.boxplot([cp[cp.class_name == k].compress_ratio for k in classes], tick_labels=classes, showfliers=False,
               patch_artist=True, medianprops={"color": "#191919"},
               boxprops={"facecolor": "#d1f2ea", "edgecolor": "#5b6b7b"})
    ax.set_ylabel("compress_ratio")
    ax.tick_params(axis="x", labelsize=8.5)
    fig.tight_layout()
    fig.savefig(OUT_GEN / "imp_ratio_natural.png")
    plt.close(fig)


def fig_chi2_2x2(B):
    bins = np.linspace(0, 1, 41)
    cover_p = B.drop_duplicates("image_index").chi2_p_cover
    fig, axes = plt.subplots(1, 4, figsize=(8.6, 2.4), sharey=True)
    for ax, (codec, mode) in zip(axes, [("none", "replacement"), ("none", "matching"),
                                        ("png", "replacement"), ("png", "matching")]):
        p = B[(B.codec == codec) & (B.stego_mode == mode)].chi2_p
        ax.hist(cover_p, bins=bins, color=C_BASE, alpha=0.9, label="ảnh phủ sạch")
        ax.hist(p, bins=bins, color=COL_MODE[mode], alpha=0.75, label="ảnh stego")
        ax.axvline(0.95, color="#191919", ls="--", lw=0.8)
        ax.set_yscale("log")
        ax.set_title(f"{codec} + {mode}\nphát hiện {100 * (p > 0.95).mean():.1f}%", fontsize=9.5)
        ax.set_xlabel("$p$ của PoV $\\chi^2$", fontsize=9)
    axes[0].set_ylabel("Số ảnh (thang log)")
    axes[0].legend(frameon=False, fontsize=7.5, loc="upper center")
    fig.tight_layout()
    fig.savefig(OUT_GEN / "imp_chi2_2x2.png")
    plt.close(fig)


def fig_full8000(official, F, F_sum, steg):
    pm = F.merge(official, on=["image_index", "cipher"], suffixes=("_imp", "_base"), validate="one_to_one")
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 2.6), gridspec_kw={"width_ratios": [1.15, 1.15, 1]})
    ax = axes[0]
    bins = np.linspace(0.975, 1.0, 51)
    ax.hist(official.ssim, bins=bins, color=C_BASE, alpha=0.9, label="gốc")
    ax.hist(F.ssim, bins=bins, color=C_IMP, alpha=0.7, label="png + matching")
    ax.set_xlabel("SSIM")
    ax.set_ylabel("Số lượt")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.set_title("(a) Phân bố SSIM", fontsize=9.5)
    ax = axes[1]
    dp = pm.psnr_imp - pm.psnr_base
    ax.hist(dp, bins=40, color=C_IMP, edgecolor="white", linewidth=0.4)
    ax.set_xlabel("$\\Delta$PSNR theo cặp ảnh (dB)")
    ax.set_title(f"(b) $\\Delta$PSNR: trung bình +{dp.mean():.2f} dB", fontsize=9.5)
    ax = axes[2]
    labels = ["phủ\nsạch", "gốc\nAES"] + [f"cải tiến\n{LABELS[c]}" for c in CIPHERS]
    vals = [100 * F_sum.chi2_flagged_rate_cover.iloc[0], 100 * steg["stego_flagged_rate"]] + \
           [100 * F_sum.loc[c, "chi2_flagged_rate"] for c in CIPHERS]
    bars = ax.bar(labels, vals, color=[C_COVER, C_BASE] + [COL_CIPHER[c] for c in CIPHERS], width=0.62)
    bar_labels(ax, bars, vals, "{:.1f}".format, size=7.5)
    ax.set_ylim(0, 112)
    ax.set_ylabel("% ảnh bị gắn cờ")
    ax.set_title("(c) PoV $\\chi^2$", fontsize=9.5)
    ax.tick_params(axis="x", labelsize=7.2)
    fig.tight_layout()
    fig.savefig(OUT_GEN / "imp_full8000.png")
    plt.close(fig)
    return pm


def fig_time(official_sum, F_sum):
    fig, ax = plt.subplots(figsize=(6.8, 2.3))
    y = np.arange(len(CIPHERS))
    h = 0.36
    base_enc = [1e6 * official_sum.loc[c, "avg_enc_time_s"] for c in CIPHERS]
    imp_enc = [1e6 * F_sum.loc[c, "avg_enc_time_s"] for c in CIPHERS]
    imp_cmp = [1e6 * F_sum.loc[c, "avg_compress_time_s"] for c in CIPHERS]
    ax.barh(y - h / 2, base_enc, h - 0.04, color=C_BASE, label="gốc: EncTime")
    ax.barh(y + h / 2, imp_enc, h - 0.04, color=C_IMP, label="cải tiến: EncTime")
    ax.barh(y + h / 2, imp_cmp, h - 0.04, left=imp_enc, color=C_CMP, label="cải tiến: thời gian nén png")
    for i in range(len(CIPHERS)):
        ax.annotate(f"{base_enc[i]:.0f} µs", (base_enc[i], y[i] - h / 2), xytext=(3, 0),
                    textcoords="offset points", va="center", fontsize=8)
        ax.annotate(f"{imp_enc[i] + imp_cmp[i]:.0f} µs", (imp_enc[i] + imp_cmp[i], y[i] + h / 2), xytext=(3, 0),
                    textcoords="offset points", va="center", fontsize=8)
    ax.set_yticks(y, [LABELS[c] for c in CIPHERS])
    ax.invert_yaxis()
    ax.set_xlim(0, 4400)
    ax.set_xlabel("Thời gian trung bình mỗi ảnh (µs), 8000 ảnh")
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.savefig(OUT_GEN / "imp_time.png")
    plt.close(fig)


def summary_json(d, pm):
    A_sum, F_sum, osum, B, C, D = d["A_sum"], d["F_sum"], d["official_sum"], d["B"], d["C"], d["D"]
    cp = C[C.codec == "png"]
    out = {
        "source_commit": "f2ab82e",
        "coins_runD": D[["cipher", "codec", "stego_mode", "num_lsb", "cover_used_h", "cover_used_w", "ct_len",
                         "compress_ratio", "bpp", "mse", "psnr", "ssim", "chi2_p"]].to_dict(orient="records"),
        "screening_runA": A_sum[["cipher", "codec", "avg_ct_len", "avg_compress_ratio", "avg_bpp", "avg_mse",
                                 "avg_psnr", "avg_ssim", "chi2_flagged_rate", "chi2_flagged_rate_cover",
                                 "avg_enc_time_s", "avg_compress_time_s"]].to_dict(orient="records"),
        "baseline_rerun": d["base_sum"][["avg_mse", "avg_psnr", "avg_ssim", "avg_enc_time_s"]].to_dict(orient="index"),
        "runB_2x2": B.groupby(["codec", "stego_mode"]).agg(
            flagged=("chi2_flagged", "mean"), p_median=("chi2_p", "median"), psnr=("psnr", "mean"),
            ssim=("ssim", "mean")).reset_index().to_dict(orient="records"),
        "runB_cover_flagged": float((B.drop_duplicates("image_index").chi2_p_cover > 0.95).mean()),
        "runC_png_ratio": cp.compress_ratio.describe(percentiles=[0.25, 0.5, 0.75]).to_dict(),
        "runC_png_by_class_median": cp.groupby("class_name").compress_ratio.median().to_dict(),
        "full8000": {
            c: {
                "official": osum.loc[c, ["avg_mse", "avg_psnr", "avg_ssim", "avg_enc_time_s", "avg_npcr_enc",
                                         "avg_uaci_enc", "avg_entropy_enc", "avg_entropy_stego"]].to_dict(),
                "baseline_from_runA_none": A_sum[(A_sum.cipher == c) & (A_sum.codec == "none")][
                    ["avg_ct_len", "avg_bpp", "avg_npcr_ps", "avg_uaci_ps", "chi2_flagged_rate"]].iloc[0].to_dict(),
                "png_matching": F_sum.loc[c].drop(["codec", "stego_mode"]).to_dict(),
            } for c in CIPHERS
        },
        "full8000_paired": {
            k: {"mean": float((pm[k + "_imp"] - pm[k + "_base"]).mean()),
                "min": float((pm[k + "_imp"] - pm[k + "_base"]).min()),
                "max": float((pm[k + "_imp"] - pm[k + "_base"]).max())} for k in ["mse", "psnr", "ssim"]
        },
        "full8000_ssim_improved_rate": float((pm.ssim_imp > pm.ssim_base).mean()),
        "steganalysis_official_aes": d["steg"],
    }
    (OUT_JSON / "improvements.json").write_text(json.dumps(out, ensure_ascii=False, indent=2, default=float),
                                                encoding="utf-8")


def main() -> None:
    d = load()
    fig_coins(d["D"])
    fig_screening(d["A_sum"])
    fig_ratio_natural(d["C"])
    fig_chi2_2x2(d["B"])
    pm = fig_full8000(d["official"], d["F"], d["F_sum"], d["steg"])
    fig_time(d["official_sum"], d["F_sum"])
    summary_json(d, pm)
    print("Đã ghi:", sorted(p.name for p in OUT_GEN.glob("imp_*.png")), "và tools/out/improvements.json")


if __name__ == "__main__":
    main()
