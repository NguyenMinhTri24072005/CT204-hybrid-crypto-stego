"""Tab 4 — Dashboard 8.000 ảnh Linnaeus 5 & đối chiếu Bảng 2 bài báo (offline từ CSV)."""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk
from typing import TYPE_CHECKING

from src.ui import plots
from src.ui.controller import (
    CIPHER_LABELS,
    BenchmarkBundle,
    fmt_num,
    load_benchmark_bundle,
)
from src.ui.tabs.common import existing_dir
from src.ui.widgets import KpiBadgeRow, MatplotlibCard, ScrollableFrame, StyledTreeview

if TYPE_CHECKING:
    from src.ui.app_window import CT204App

ALL = "Tất cả"
NO_VARIANT = "— (CSV gốc)"
CHART_PAPER = "Đối chiếu Bài báo vs Thực nghiệm (PSNR, NPCR, UACI, EncTime log)"
CHART_CLASSES = "Phân bố PSNR / SSIM / Entropy Stego theo 5 lớp ảnh"
CHART_TIME = "Phân bố thời gian mã hóa EncTime (µs) của 3 thuật toán"


class BenchmarkTab(ttk.Frame):
    def __init__(self, master: tk.Misc, app: CT204App) -> None:
        super().__init__(master, padding=(8, 8, 8, 4))
        self.app = app
        self.cfg = app.cfg
        self.bundle: BenchmarkBundle | None = None
        self._loading = False
        self._loaded_once = False
        self._build()

    def _build(self) -> None:
        bar = ttk.Frame(self, style="Card.TFrame", padding=10)
        bar.pack(fill="x", pady=(0, 8))
        self.source_label = ttk.Label(bar, text="Chưa nạp dữ liệu benchmark.", style="Muted.TLabel")
        self.source_label.pack(side="left")
        ttk.Button(bar, text="📂 Nạp file CSV khác...", command=self.choose_csv).pack(side="right")
        self.improvements_btn = ttk.Button(bar, text="🧪 Nạp CSV cải tiến (results/improvements/)",
                                           command=self.load_improvements)
        self.improvements_btn.pack(side="right", padx=(0, 8))
        self.reload_btn = ttk.Button(bar, text="🔄 Nạp lại results/", command=self.load_default)
        self.reload_btn.pack(side="right", padx=(0, 8))

        self.scroll = ScrollableFrame(self)
        self.scroll.pack(fill="both", expand=True)
        body = self.scroll.inner

        self.kpis = KpiBadgeRow(body)
        self.kpis.pack(fill="x", pady=(0, 6))
        self.kpis.set_items([("Trạng thái", "Đang chờ nạp CSV...", "neutral")])

        card = ttk.Frame(body, style="Card.TFrame", padding=8)
        card.pack(fill="x", pady=(0, 8))
        ttk.Label(card, text="Python Reproduction vs. MATLAB Paper — Bảng 2 (Raut et al., ICITSC 2025)",
                  style="CardTitle.TLabel").pack(anchor="w")
        self.table = StyledTreeview(card, [
            ("metric", "Chỉ số", 150, "w"),
            ("3des_ours", "3DES (ours)", 105, "e"), ("3des_paper", "3DES (paper)", 105, "e"),
            ("3des_delta", "Δ 3DES", 90, "e"),
            ("aes_ours", "AES (ours)", 105, "e"), ("aes_paper", "AES (paper)", 105, "e"),
            ("aes_delta", "Δ AES", 90, "e"),
            ("chaotic_ours", "Chaotic (ours)", 105, "e"), ("chaotic_paper", "Chaotic (paper)", 105, "e"),
            ("chaotic_delta", "Δ Chaotic", 90, "e"),
        ], height=9, show_hscroll=True)
        self.table.pack(fill="x", pady=(4, 0))
        ttk.Label(card, text="Bảng 2 chỉ có 1 cột “Avg. Entropy” — dùng chung cho Entropy Stego và "
                  "Entropy Cipher (xem BM-08). Bảng ở trên tính theo bộ lọc hiện tại.",
                  style="Muted.TLabel").pack(anchor="w", pady=(4, 0))

        filters = ttk.Frame(body, style="Card.TFrame", padding=8)
        filters.pack(fill="x", pady=(0, 8))
        ttk.Label(filters, text="Tập dữ liệu:").grid(row=0, column=0, sticky="w")
        self.split_var = tk.StringVar(value=ALL)
        self.split_combo = ttk.Combobox(filters, textvariable=self.split_var, state="readonly",
                                        width=10, values=[ALL, "train", "test"])
        self.split_combo.grid(row=0, column=1, padx=(6, 16))
        ttk.Label(filters, text="Lớp ảnh Linnaeus 5:").grid(row=0, column=2, sticky="w")
        self.class_var = tk.StringVar(value=ALL)
        self.class_combo = ttk.Combobox(filters, textvariable=self.class_var, state="readonly",
                                        width=10, values=[ALL, "berry", "bird", "dog", "flower", "other"])
        self.class_combo.grid(row=0, column=3, padx=(6, 16))
        ttk.Label(filters, text="Loại biểu đồ:").grid(row=0, column=4, sticky="w")
        self.chart_var = tk.StringVar(value=CHART_PAPER)
        self.chart_combo = ttk.Combobox(filters, textvariable=self.chart_var, state="readonly",
                                        width=58, values=[CHART_PAPER, CHART_CLASSES, CHART_TIME])
        self.chart_combo.grid(row=0, column=5, padx=(6, 0))
        # Phase 7 CSVs hold one row per (cipher, codec, stego_mode): pick ONE variant (R-UI-7).
        ttk.Label(filters, text="Codec (C1):").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.codec_var = tk.StringVar(value=NO_VARIANT)
        self.codec_combo = ttk.Combobox(filters, textvariable=self.codec_var, state="disabled",
                                        width=10, values=[NO_VARIANT])
        self.codec_combo.grid(row=1, column=1, padx=(6, 16), pady=(6, 0))
        ttk.Label(filters, text="Kiểu nhúng (C2):").grid(row=1, column=2, sticky="w", pady=(6, 0))
        self.mode_var = tk.StringVar(value=NO_VARIANT)
        self.mode_combo = ttk.Combobox(filters, textvariable=self.mode_var, state="disabled",
                                       width=12, values=[NO_VARIANT])
        self.mode_combo.grid(row=1, column=3, padx=(6, 16), pady=(6, 0))
        self.variant_info = ttk.Label(filters, text="Bộ lọc codec / kiểu nhúng chỉ dùng cho CSV cải tiến.",
                                      style="Muted.TLabel")
        self.variant_info.grid(row=1, column=4, columnspan=2, sticky="w", pady=(6, 0))
        self.filter_info = ttk.Label(filters, text="", style="Muted.TLabel")
        self.filter_info.grid(row=2, column=0, columnspan=6, sticky="w", pady=(6, 0))
        for combo in (self.split_combo, self.class_combo, self.chart_combo):
            combo.bind("<<ComboboxSelected>>", lambda _e: self.refresh())
        for combo in (self.codec_combo, self.mode_combo):
            combo.bind("<<ComboboxSelected>>", lambda _e: self._variant_changed())

        self.chart = MatplotlibCard(body, figsize=(11.5, 3.9), toolbar=True)
        self.chart.pack(fill="x")
        self.chart.show_message("Dữ liệu benchmark sẽ được nạp khi mở tab này.")

    # -------------------------------------------------------------------- loading
    def on_show(self) -> None:
        if not self._loaded_once and not self._loading:
            self.load_default()

    def load_default(self) -> None:
        self._load(results_dir=Path(self.cfg["paths"]["results_dir"]))

    def load_improvements(self) -> None:
        self._load(results_dir=Path(self.cfg["paths"]["results_dir"]), improvements=True)

    def choose_csv(self) -> None:
        path = filedialog.askopenfilename(
            parent=self, title="Chọn file *_summary_table2.csv (file chi tiết cùng thư mục sẽ tự nạp)",
            initialdir=existing_dir(self.cfg["paths"]["results_dir"]),
            filetypes=[("CSV", "*.csv")])
        if path:
            self._load(summary_path=Path(path))

    def _load(self, **kwargs) -> None:
        self._loading = True
        self.reload_btn.configure(state="disabled")
        self.app.set_status("Đang nạp CSV benchmark 8.000 ảnh (luồng nền)...")
        self.app.runner.submit(load_benchmark_bundle, **kwargs, on_success=self.show_bundle,
                               on_error=self._on_error)

    def _on_error(self, exc: BaseException, _tb: str) -> None:
        self._loading = False
        self._loaded_once = True
        self.reload_btn.configure(state="normal")
        self.kpis.set_items([("Trạng thái", "Không nạp được CSV", "bad")])
        self.chart.show_message(f"Không nạp được dữ liệu benchmark:\n{exc}")
        self.app.set_status(f"Lỗi nạp benchmark: {exc}", tone="bad")

    def show_bundle(self, bundle: BenchmarkBundle) -> None:
        self._loading = False
        self._loaded_once = True
        self.reload_btn.configure(state="normal")
        self.bundle = bundle
        details = "" if bundle.details_path is None else f" + {bundle.details_path.name}"
        self.source_label.configure(text=f"Nguồn: {bundle.summary_path}{details}")
        has_details = bundle.details is not None
        for combo in (self.split_combo, self.class_combo):
            combo.configure(state="readonly" if has_details else "disabled")
        self._sync_variant_filters()
        ov = self._update_kpis()
        self.refresh()
        kind = "cải tiến" if bundle.is_improvement else "gốc"
        self.app.set_status(f"Đã nạp benchmark {kind}: {ov['n_runs']:,} lượt trên "
                            f"{ov['n_images']:,} ảnh.", tone="ok")

    def _update_kpis(self) -> dict:
        ov = self.bundle.overview()
        exact = ov["exact_rate"]
        self.kpis.set_items([
            ("Tổng số ảnh", f"{ov['n_images']:,}", "info"),
            ("Tổng lượt mã hóa–giải mã", f"{ov['n_runs']:,}", "info"),
            ("Khôi phục chính xác (MSE=0)", f"{exact:.2%}" if exact == exact else "—",
             "ok" if exact == 1.0 else "bad"),
            ("Cấu hình", ov["config"], "neutral"),
        ])
        return ov

    def _sync_variant_filters(self) -> None:
        """Enable the codec / stego_mode filters only for an improvement CSV."""
        bundle = self.bundle
        if bundle is None or not bundle.is_improvement:
            for combo, var in ((self.codec_combo, self.codec_var), (self.mode_combo, self.mode_var)):
                combo.configure(values=[NO_VARIANT], state="disabled")
                var.set(NO_VARIANT)
            self.variant_info.configure(text="CSV gốc (Bảng 2) — bộ lọc codec / kiểu nhúng bị tắt.")
            return
        codec, mode = bundle.variant
        self.codec_combo.configure(values=bundle.codecs, state="readonly")
        self.mode_combo.configure(values=bundle.stego_modes, state="readonly")
        self.codec_var.set(codec)
        self.mode_var.set(mode)
        self.variant_info.configure(
            text=f"{len(bundle.variants)} cấu hình trong CSV — bảng & biểu đồ chỉ tính 1 cấu hình.")

    def _variant_changed(self) -> None:
        bundle = self.bundle
        if bundle is None or not bundle.is_improvement:
            return
        try:
            bundle.select_variant(self.codec_var.get(), self.mode_var.get())
        except ValueError as exc:
            self.app.set_status(str(exc), tone="warn")
            self.codec_var.set(bundle.variant[0])
            self.mode_var.set(bundle.variant[1])
            return
        self._update_kpis()
        self.refresh()

    # ------------------------------------------------------------------ rendering
    def _filtered(self):
        bundle = self.bundle
        if bundle is None or bundle.details is None:
            return None
        split = self.split_var.get()
        cls = self.class_var.get()
        return bundle.filter_details(None if split == ALL else split, None if cls == ALL else cls)

    def refresh(self) -> None:
        bundle = self.bundle
        if bundle is None:
            return
        details = self._filtered()
        if details is not None:
            self.filter_info.configure(
                text=f"{len(details):,} lượt sau lọc ({details['image_index'].nunique():,} ảnh)")
        else:
            self.filter_info.configure(text="Chỉ có file tổng hợp — bộ lọc và biểu đồ phân bố bị tắt.")
        comp = bundle.comparison_table(details if details is not None and not details.empty else None)
        rows = []
        for key, group in comp.groupby("metric", sort=False):
            label = group["label"].iloc[0]
            row = [label]
            for name in ("3des", "aes", "chaotic"):
                g = group[group["cipher"] == name]
                if g.empty:
                    row += ["—", "—", "—"]
                    continue
                digits = 6 if key in ("ssim", "corr_enc") else 4
                row += [fmt_num(g["ours"].iloc[0], digits), fmt_num(g["paper"].iloc[0], digits),
                        fmt_num(g["delta"].iloc[0], digits)]
            rows.append(row)
        self.table.set_rows(rows)

        chart = self.chart_var.get()
        if chart == CHART_PAPER:
            ours = bundle.ours(details if details is not None and not details.empty else None)
            self.chart.draw(lambda fig: plots.draw_paper_vs_ours(fig, ours, bundle.paper_reference))
        elif details is None:
            self.chart.show_message("Biểu đồ phân bố cần file chi tiết từng ảnh "
                                    "(benchmark_results.csv / improvements_results.csv).")
        elif chart == CHART_CLASSES:
            self.chart.draw(lambda fig: plots.draw_class_distributions(fig, details))
        else:
            self.chart.draw(lambda fig: plots.draw_enctime_distribution(fig, details))

    @staticmethod
    def cipher_label(name: str) -> str:
        return CIPHER_LABELS.get(name, name)
