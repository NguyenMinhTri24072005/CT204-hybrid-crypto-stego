"""Phase 7 improvements (Plans/05_IMPROVEMENTS) — optional, OFF by default.

* C1 ``compression``: lossless compression of the secret before encryption.
* C2 ``lsb_matching``: LSB matching ±1 / OPAP as a post-processing step after
  ``lsb.embed``; ``steganalysis``: shared PoV chi-square detector.

Nothing here modifies the Phase 1–4 core; with every option off, ``pipeline_ext``
reproduces ``src.pipeline.run_pipeline`` bit for bit.
"""

from src.improvements.compression import (
    CODEC_IDS,
    CODECS,
    CompressingCipher,
    CompressionError,
    DecompressionError,
    PayloadLengthError,
    UnknownCodecError,
    compress_secret,
    decode_payload,
    decompress_secret,
    encode_payload,
)
from src.improvements.config_ext import load_improvements_config
from src.improvements.lsb_matching import (
    STEGO_MODES,
    apply_matching,
    change_rate,
    embed_ext,
    resolve_rng,
)
from src.improvements.pipeline_ext import (
    PipelineExtResult,
    hide_ext,
    plaintext_sensitivity,
    reveal_ext,
    run_pipeline_ext,
)
from src.improvements.steganalysis import chi2_flagged, pov_chi_square_pvalue

__all__ = [
    "CODECS",
    "CODEC_IDS",
    "CompressingCipher",
    "CompressionError",
    "DecompressionError",
    "PayloadLengthError",
    "PipelineExtResult",
    "STEGO_MODES",
    "UnknownCodecError",
    "apply_matching",
    "change_rate",
    "chi2_flagged",
    "compress_secret",
    "decode_payload",
    "decompress_secret",
    "embed_ext",
    "encode_payload",
    "hide_ext",
    "load_improvements_config",
    "plaintext_sensitivity",
    "pov_chi_square_pvalue",
    "resolve_rng",
    "reveal_ext",
    "run_pipeline_ext",
]
