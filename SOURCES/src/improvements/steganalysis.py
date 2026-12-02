"""Pairs-of-values chi-square steganalysis (Westfeld–Pfitzmann) — Phase 7, C2.

Spec: ``Plans/05_IMPROVEMENTS/02_SPEC_LSB_MATCHING.md`` §4.

:func:`pov_chi_square_pvalue` is moved verbatim from
``Reports/My_reports/Latex/tools/run_experiments.py`` so that the report, the benchmark and
the UI share one definition (R2.7, R-STEG-1). Conventions kept from the report:

* 256-bin histogram over **all** channel values of the image;
* "detected" when ``p > 0.95``.

Limits (to state in the report): the PoV test only reacts to LSB *replacement* (equalised
value pairs). Passing it does not mean the stego image is undetectable — RS analysis, SPA,
HCF, SPAM/SRM can still detect LSB matching at ≈ 1 bpp.
"""

from __future__ import annotations

import numpy as np
from scipy.stats import chi2 as chi2_dist

DEFAULT_THRESHOLD = 0.95


def pov_chi_square_pvalue(img: np.ndarray) -> float:
    """Westfeld–Pfitzmann pairs-of-values test: p ≈ 1 ⇒ LSB plane looks fully embedded."""
    h = np.bincount(img.reshape(-1), minlength=256).astype(np.float64)
    even, odd = h[0::2], h[1::2]
    expected = (even + odd) / 2.0
    keep = expected > 0
    stat = float(np.sum((even[keep] - expected[keep]) ** 2 / expected[keep]))
    dof = int(keep.sum()) - 1
    return float(chi2_dist.sf(stat, dof)) if dof > 0 else 0.0


def chi2_flagged(img: np.ndarray, threshold: float = DEFAULT_THRESHOLD) -> bool:
    """True when the PoV p-value exceeds ``threshold`` (image flagged as stego)."""
    return bool(pov_chi_square_pvalue(img) > threshold)


__all__ = ["DEFAULT_THRESHOLD", "chi2_flagged", "pov_chi_square_pvalue"]
