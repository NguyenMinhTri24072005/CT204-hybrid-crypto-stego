"""PF-8 (00_SPEC F4): ablation tables BB | TH | +C1 | +C2 | +C1+C2 from one run_ablation CSV.

Input: ``results/paper/feedback/<run>/ablation_results.csv`` (or ``.csv.gz``; read-only). Output:

* ``<out-dir>/ablation_<tag>.csv`` — long format, one row per (cipher, metric, cell):
  ``n, estimate, ci_lo, ci_hi`` (bootstrap over cover images), for the improvement cells
  ``diff_vs_th`` with its paired bootstrap CI, Wilcoxon ``p``, Holm-adjusted ``p_holm`` (one
  family per cipher table) and the matched-pairs rank-biserial; for ``BB`` the value of the
  paper's Table 2 and, on the TH row, the K1 match label (Khớp / Sát / Lệch).
* ``<tex-dir>/ablation_<tag>_<cipher>.tex`` — one booktabs table per cipher for the report.

Detection rows: AUC (paired bootstrap CI) and P_E (mean ± std over train/test splits made on
cover images) of PoV χ², RS, SPA, WS, cover = original cover, stego = the cell's stego image.
With fewer than ``--min-n-test`` covers (scenario A: one illustrative image) no CI, test or
detection row is computed.

Usage (from ``SOURCES/``)::

    .\\.venv\\Scripts\\python.exe -m scripts.paper.build_ablation_tables --run-dir results/paper/feedback/AB-B --tag B
    .\\.venv\\Scripts\\python.exe -m scripts.paper.build_ablation_tables --run-dir results/paper/feedback/AB-A1 --tag A
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from scripts.make_manifest import build_manifest, write_manifest
from evaluation.config import load_paper_config, resolve_path
from evaluation.protocol import evaluate_splits
from evaluation.stats import (
    auc_bootstrap_ci,
    bootstrap_ci,
    holm,
    match_label,
    wilcoxon_paired,
)

SCRIPT = "scripts.paper.build_ablation_tables"
CELLS: list[tuple[str, str, str]] = [
    ("TH", "none", "replacement"),
    ("+C1", "png", "replacement"),
    ("+C2", "none", "matching"),
    ("+C1+C2", "png", "matching"),
]
CIPHER_LABELS = {"3des": "3DES", "aes": "AES-128", "chaotic": "Chaotic + PRNG"}

#: Paper Table 2 (Docs/145987.md), averages over 8,000 images.
PAPER_TABLE2: dict[str, dict[str, float]] = {
    "3des": {"mse": 0.499975, "psnr": 51.15389, "ssim": 0.998495, "enc_time_s": 0.003552,
             "npcr": 99.59214, "uaci": 30.80843, "corr": 0.00032, "entropy": 7.047627},
    "aes": {"mse": 0.500006, "psnr": 51.15373, "ssim": 0.998494, "enc_time_s": 0.000601,
            "npcr": 99.61924, "uaci": 30.81756, "corr": -0.00407, "entropy": 7.047762},
    "chaotic": {"mse": 0.499321, "psnr": 51.14436, "ssim": 0.998099, "enc_time_s": 3.62e-05,
                "npcr": 99.63957, "uaci": 30.96067, "corr": -0.00984, "entropy": 6.952836},
}


@dataclass(frozen=True)
class Metric:
    key: str  # metric id in the long CSV
    label: str  # Vietnamese label for the .tex table
    group: str  # "table2" | "new" | "detect"
    column: str | None = None  # CSV column (per-image metrics)
    paper: str | None = None  # key in PAPER_TABLE2
    label_match: bool = True  # compute the K1 match label for TH
    scale: float = 1.0  # display scale in .tex (e.g. 1e6 for µs)
    decimals: int = 3
    detector: str | None = None  # detect rows: chi2 | rs | spa | ws
    kind: str = "mean"  # mean | auc | pe


METRICS: list[Metric] = [
    Metric("mse", "MSE", "table2", "mse", "mse", decimals=4),
    Metric("psnr", "PSNR (dB)", "table2", "psnr", "psnr", decimals=2),
    Metric("ssim", "SSIM", "table2", "ssim", "ssim", decimals=5),
    Metric("enc_time_s", "Thời gian mã hóa (µs)", "table2", "enc_time_s", "enc_time_s",
           label_match=False, scale=1e6, decimals=1),
    Metric("npcr_enc", "NPCR (\\%) -- bản mã", "table2", "npcr_enc", "npcr", decimals=3),
    Metric("uaci_enc", "UACI (\\%) -- bản mã", "table2", "uaci_enc", "uaci", decimals=3),
    Metric("corr_enc", "Tương quan -- bản mã", "table2", "corr_enc", "corr", decimals=4),
    Metric("entropy_enc", "Entropy -- bản mã", "table2", "entropy_enc", "entropy", decimals=4),
    Metric("npcr_stego", "NPCR (\\%) -- stego", "table2", "npcr_stego", "npcr", decimals=3),
    Metric("uaci_stego", "UACI (\\%) -- stego", "table2", "uaci_stego", "uaci", decimals=3),
    Metric("corr_stego", "Tương quan -- stego", "table2", "corr_stego", "corr", decimals=4),
    Metric("entropy_stego", "Entropy -- stego", "table2", "entropy_stego", "entropy", decimals=4),
    Metric("compress_ratio", "Tỷ lệ nén", "new", "compress_ratio", decimals=3),
    Metric("bpp", "Tải nhúng (bpp)", "new", "bpp", decimals=3),
    Metric("num_lsb", "Số LSB $k$", "new", "num_lsb", decimals=2),
    Metric("was_scaled_up", "Tỷ lệ phải phóng ảnh phủ (R2)", "new", "was_scaled_up", decimals=3),
    Metric("change_rate", "Tỷ lệ giá trị bị đổi", "new", "change_rate", decimals=4),
    Metric("embed_eff", "Hiệu suất nhúng (bit/thay đổi)", "new", "embed_eff", decimals=3),
    Metric("kl_hist", "KL histogram (bit, $\\times10^{-3}$)", "new", "kl_hist", scale=1e3, decimals=3),
    Metric("psnr_orig", "PSNR so với ảnh phủ gốc (dB)", "new", "psnr_orig", decimals=2),
    Metric("compress_time_s", "Thời gian nén (µs)", "new", "compress_time_s", scale=1e6, decimals=1),
    Metric("total_time_s", "Tổng thời gian nén + mã hóa (µs)", "new", "total_time_s", scale=1e6, decimals=1),
    Metric("chi2_flagged", "$\\chi^2$: tỷ lệ bị gắn cờ", "new", "chi2_flagged", decimals=3),
    Metric("rs_phat", "RS: $\\hat p$ trung bình", "new", "rs_phat", decimals=3),
    Metric("spa_phat", "SPA: $\\hat p$ trung bình", "new", "spa_phat", decimals=3),
    Metric("ws_phat", "WS: $\\hat p$ trung bình", "new", "ws_phat", decimals=3),
    Metric("auc_chi2", "AUC -- $\\chi^2$", "detect", detector="chi2", kind="auc"),
    Metric("auc_rs", "AUC -- RS", "detect", detector="rs", kind="auc"),
    Metric("auc_spa", "AUC -- SPA", "detect", detector="spa", kind="auc"),
    Metric("auc_ws", "AUC -- WS", "detect", detector="ws", kind="auc"),
    Metric("pe_chi2", "$P_E$ -- $\\chi^2$", "detect", detector="chi2", kind="pe"),
    Metric("pe_rs", "$P_E$ -- RS", "detect", detector="rs", kind="pe"),
    Metric("pe_spa", "$P_E$ -- SPA", "detect", detector="spa", kind="pe"),
    Metric("pe_ws", "$P_E$ -- WS", "detect", detector="ws", kind="pe"),
]

#: detector -> (stego score column, cover score column); larger score = more likely stego
DETECTOR_COLUMNS = {
    "chi2": ("chi2_p", "chi2_p_cover_orig"),
    "rs": ("rs_phat", "rs_phat_cover"),
    "spa": ("spa_phat", "spa_phat_cover"),
    "ws": ("ws_phat", "ws_phat_cover"),
}


def _numeric(s: pd.Series) -> np.ndarray:
    if s.dtype == bool or s.dtype == object:
        mapped = s.map(lambda v: {"True": 1.0, "False": 0.0, True: 1.0, False: 0.0}.get(v, v))
        return pd.to_numeric(mapped, errors="coerce").to_numpy(dtype=float)
    return pd.to_numeric(s, errors="coerce").to_numpy(dtype=float)


def _cell_frame(df: pd.DataFrame, cipher: str, codec: str, mode: str) -> pd.DataFrame:
    sub = df[(df["cipher"] == cipher) & (df["codec"] == codec) & (df["stego_mode"] == mode)]
    return sub.sort_values("image_index").reset_index(drop=True)


def build_long_table(
    df: pd.DataFrame,
    *,
    tag: str,
    run_name: str,
    n_boot: int,
    n_boot_auc: int,
    level: float,
    seed: int,
    rel_tol: float,
    detection: dict[str, Any],
    min_n_test: int = 10,
    progress: bool = False,
) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    ciphers = [c for c in ("3des", "aes", "chaotic") if c in set(df["cipher"])]
    ciphers += sorted(set(df["cipher"]) - set(ciphers))
    bar = None
    if progress:
        from tqdm import tqdm

        bar = tqdm(total=len(ciphers) * len(METRICS), desc=f"tables {tag}", unit="metric")
    for cipher in ciphers:
        frames = {cell: _cell_frame(df, cipher, codec, mode) for cell, codec, mode in CELLS}
        th = frames["TH"]
        paper = PAPER_TABLE2.get(cipher, {})
        first = len(rows)
        for m in METRICS:
            if bar is not None:
                bar.set_postfix_str(f"{cipher}/{m.key}")
                bar.update(1)
            base = {"scenario": tag, "run_name": run_name, "cipher": cipher, "metric": m.key,
                    "label": m.label, "group": m.group}
            pv = paper.get(m.paper) if m.paper else None
            rows.append({**base, "cell": "BB", "n": np.nan, "estimate": pv if pv is not None else np.nan,
                         "paper_value": pv if pv is not None else np.nan})
            for cell, _, _ in CELLS:
                fr = frames[cell]
                row: dict[str, Any] = {**base, "cell": cell, "n": int(len(fr))}
                if fr.empty:
                    rows.append({**row, "note": "không có dữ liệu"})
                    continue
                if m.kind == "mean":
                    vals = _numeric(fr[m.column])
                    small = len(fr) < min_n_test
                    ci = bootstrap_ci(vals, n_boot=1 if small else n_boot, level=level, seed=seed)
                    row.update(estimate=ci.estimate, ci_lo=ci.lo, ci_hi=ci.hi, n=ci.n)
                    if cell == "TH" and pv is not None:
                        row["paper_value"] = pv
                        if m.label_match and not small:
                            row["match"] = match_label(pv, ci, rel_tol=rel_tol)
                        elif not m.label_match:
                            row["note"] = "không so giá trị tuyệt đối MATLAB/Python"
                    if cell != "TH" and not th.empty:
                        merged = fr[["image_index", m.column]].merge(
                            th[["image_index", m.column]], on="image_index", suffixes=("", "_th")
                        )
                        a, b = _numeric(merged[m.column]), _numeric(merged[f"{m.column}_th"])
                        keep = np.isfinite(a) & np.isfinite(b)
                        diff = a[keep] - b[keep]
                        dci = bootstrap_ci(diff, n_boot=1 if small else n_boot, level=level, seed=seed)
                        row.update(diff_vs_th=dci.estimate, diff_ci_lo=dci.lo, diff_ci_hi=dci.hi)
                        if not small:
                            t = wilcoxon_paired(a, b)
                            row.update(wilcoxon_p=t.p_value, rank_biserial=t.rank_biserial)
                    if small:
                        row["note"] = "ảnh minh họa, không có khoảng tin cậy"
                else:
                    if len(fr) < min_n_test:
                        rows.append({**row, "note": "quá ít ảnh để đánh giá phát hiện"})
                        continue
                    s_col, c_col = DETECTOR_COLUMNS[m.detector]
                    ss, cs = _numeric(fr[s_col]), _numeric(fr[c_col])
                    keep = np.isfinite(ss) & np.isfinite(cs)
                    ids = fr["image_index"].to_numpy()[keep]
                    if m.kind == "auc":
                        ci = auc_bootstrap_ci(cs[keep], ss[keep], n_boot=n_boot_auc, level=level, seed=seed)
                        row.update(estimate=ci.estimate, ci_lo=ci.lo, ci_hi=ci.hi, n=ci.n)
                    else:
                        res = evaluate_splits(
                            ids, cs[keep], ids, ss[keep],
                            n_splits=int(detection["n_splits"]),
                            train_fraction=float(detection["train_fraction"]),
                            seed=int(detection["seed"]),
                        )
                        row.update(estimate=res.pe_test_mean, std=res.pe_test_std, n=res.n_covers,
                                   note=f"trung bình ± độ lệch chuẩn qua {res.n_splits} lần chia")
                    th_row = next((r for r in rows[first:] if r["metric"] == m.key and r["cell"] == "TH"), None)
                    if cell != "TH" and th_row is not None and "estimate" in th_row:
                        row["diff_vs_th"] = row["estimate"] - th_row["estimate"]
                rows.append(row)
        # Holm over every Wilcoxon p-value of this cipher table
        block = rows[first:]
        pvals = np.array([r.get("wilcoxon_p", np.nan) for r in block], dtype=float)
        adj = holm(pvals)
        for r, p in zip(block, adj):
            if np.isfinite(p):
                r["p_holm"] = float(p)
    if bar is not None:
        bar.close()
    cols = ["scenario", "run_name", "cipher", "group", "metric", "label", "cell", "n", "estimate",
            "ci_lo", "ci_hi", "std", "diff_vs_th", "diff_ci_lo", "diff_ci_hi", "wilcoxon_p", "p_holm",
            "rank_biserial", "paper_value", "match", "note"]
    return pd.DataFrame(rows).reindex(columns=cols)


# ------------------------------------------------------------------------------ LaTeX
def _stars(p: float) -> str:
    if not np.isfinite(p):
        return ""
    if p < 0.001:
        return "^{***}"
    if p < 0.01:
        return "^{**}"
    if p < 0.05:
        return "^{*}"
    return "^{\\mathrm{ns}}"


def _fmt(v: float, m: Metric, *, signed: bool = False) -> str:
    if v is None or not np.isfinite(v):
        return "--"
    x = v * m.scale
    dec = 3 if m.kind != "mean" else m.decimals
    s = f"{x:+.{dec}f}" if signed else f"{x:.{dec}f}"
    return s.replace("-", "$-$") if not signed else s


def _cell_tex(row: pd.Series, m: Metric) -> str:
    est = _fmt(row.get("estimate"), m)
    if est == "--":
        return "--"
    if m.kind == "pe" and np.isfinite(row.get("std", np.nan)):
        est = f"{est} $\\pm$ {row['std']:.3f}"
    diff = row.get("diff_vs_th")
    if row["cell"] in ("TH", "BB") or diff is None or not np.isfinite(diff):
        return est
    stars = _stars(row.get("p_holm", np.nan))
    return f"\\makecell{{{est}\\\\\\scriptsize $({_fmt(diff, m, signed=True)}{stars})$}}"


def _bb_tex(row: pd.Series, th: pd.Series | None, m: Metric) -> str:
    pv = row.get("paper_value")
    if pv is None or not np.isfinite(pv):
        return "--"
    text = _fmt(pv, m)
    label = th.get("match") if th is not None else None
    if isinstance(label, str) and label:
        return f"\\makecell{{{text}\\\\\\scriptsize ({label})}}"
    return text


def render_tex(long: pd.DataFrame, cipher: str, *, tag: str, n_covers: int) -> str:
    sub = long[long["cipher"] == cipher]
    lines = [
        "% Generated by scripts/paper/build_ablation_tables.py — do not edit by hand.",
        "\\begin{table}[H]",
        "\\centering",
        f"\\caption{{Ablation kịch bản {tag}, {CIPHER_LABELS.get(cipher, cipher)}: bài báo (BB), tái hiện (TH) "
        f"và từng đề xuất ({n_covers} ảnh phủ)}}",
        f"\\label{{tab:ablation-{tag.lower()}-{cipher}}}",
        "\\scriptsize",
        "\\setlength{\\tabcolsep}{3pt}",
        "\\begin{tabular}{@{}lccccc@{}}",
        "\\toprule",
        "\\thead{Chỉ số} & \\thead{BB} & \\thead{TH} & \\thead{+C1 (nén png)} & \\thead{+C2 (matching)} & "
        "\\thead{+C1+C2}\\\\",
    ]
    for group, title in (("table2", "Các chỉ số của Bảng 2 bài báo"), ("new", "Chỉ số bổ sung"),
                         ("detect", "Khả năng bị phát hiện (ảnh phủ gốc so với stego)")):
        lines += ["\\midrule", f"\\multicolumn{{6}}{{@{{}}l}}{{\\textit{{{title}}}}}\\\\"]
        for m in METRICS:
            if m.group != group:
                continue
            rows = {r["cell"]: r for _, r in sub[sub["metric"] == m.key].iterrows()}
            if not rows:
                continue
            cells = [_bb_tex(rows["BB"], rows.get("TH"), m)] if "BB" in rows else ["--"]
            for cell, _, _ in CELLS:
                cells.append(_cell_tex(rows[cell], m) if cell in rows else "--")
            lines.append(f"{m.label} & " + " & ".join(cells) + "\\\\")
    lines += [
        "\\bottomrule",
        "\\end{tabular}",
        "\\par\\smallskip\\parbox{\\linewidth}{\\scriptsize Số trong ngoặc: chênh lệch so với TH; "
        "$^{***}p<0.001$, $^{**}p<0.01$, $^{*}p<0.05$, ns: không có ý nghĩa (Wilcoxon ghép cặp theo ảnh, "
        "hiệu chỉnh Holm). Nhãn ở cột BB: mức khớp của TH với số bài báo. RS/SPA/WS: chưa đối chiếu "
        "cài đặt tham chiếu.}",
        "\\end{table}",
        "",
    ]
    return "\n".join(lines)


# ------------------------------------------------------------------------------ CLI
def main(argv: list[str] | None = None) -> pd.DataFrame:
    argv = list(sys.argv[1:] if argv is None else argv)
    p = argparse.ArgumentParser(description="Ablation tables (PF-8) from a run_ablation CSV.")
    p.add_argument("--run-dir", type=Path, required=True, help="Folder holding ablation_results.csv.")
    p.add_argument("--tag", required=True, help="Scenario tag used in file names, e.g. B or A.")
    p.add_argument("--out-dir", type=Path, default=None, help="Default: <feedback.out_dir>.")
    p.add_argument("--tex-dir", type=Path, default=None, help="Default: <out-dir>/tables.")
    p.add_argument("--paper-config", type=Path, default=None)
    p.add_argument("--n-boot", type=int, default=None, help="Override stats.bootstrap_n.")
    p.add_argument("--n-boot-auc", type=int, default=None, help="Override stats.bootstrap_n_auc.")
    args = p.parse_args(argv)
    pcfg = load_paper_config(args.paper_config)
    st = pcfg["stats"]
    run_dir = resolve_path(args.run_dir)
    src_csv = run_dir / "ablation_results.csv"
    if not src_csv.exists() and (run_dir / "ablation_results.csv.gz").exists():
        src_csv = run_dir / "ablation_results.csv.gz"  # gzipped copy (e.g. pulled from Colab)
    df = pd.read_csv(src_csv)
    run_name = str(df["run_name"].iloc[0]) if "run_name" in df.columns and len(df) else run_dir.name
    out_dir = resolve_path(args.out_dir) if args.out_dir else Path(pcfg["feedback"]["out_dir"])
    tex_dir = resolve_path(args.tex_dir) if args.tex_dir else out_dir / "tables"
    out_dir.mkdir(parents=True, exist_ok=True)
    tex_dir.mkdir(parents=True, exist_ok=True)

    long = build_long_table(
        df,
        tag=str(args.tag),
        run_name=run_name,
        n_boot=int(args.n_boot or st["bootstrap_n"]),
        n_boot_auc=int(args.n_boot_auc or st["bootstrap_n_auc"]),
        level=float(st["ci_level"]),
        seed=int(st["seed"]),
        rel_tol=float(st["close_rel_tol"]),
        detection=pcfg["detection"],
        progress=True,
    )
    long_csv = out_dir / f"ablation_{args.tag}.csv"
    long.to_csv(long_csv, index=False)
    n_covers = int(df["image_index"].nunique())
    tex_files = []
    for cipher in long["cipher"].unique():
        path = tex_dir / f"ablation_{args.tag}_{cipher}.tex"
        path.write_text(render_tex(long, cipher, tag=str(args.tag), n_covers=n_covers), encoding="utf-8")
        tex_files.append(path)
    write_manifest(
        out_dir / f"ablation_{args.tag}_manifest.json",
        build_manifest(argv, script=SCRIPT, files=[src_csv, long_csv, *tex_files],
                       extra={"run_name": run_name, "n_covers": n_covers, "stats": st,
                              "detection": pcfg["detection"]}),
    )
    print(f"[build_ablation_tables] {long_csv}")
    for f in tex_files:
        print(f"[build_ablation_tables] {f}")
    return long


if __name__ == "__main__":
    main()
