"""Phase 7 improvements (Plans/05_IMPROVEMENTS) — optional, OFF by default.

* C1 ``compression``: lossless compression of the secret before encryption.
* C2 (phase I2): LSB matching / OPAP as a post-processing step after ``lsb.embed``.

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
from src.improvements.pipeline_ext import (
    PipelineExtResult,
    hide_ext,
    reveal_ext,
    run_pipeline_ext,
)

__all__ = [
    "CODECS",
    "CODEC_IDS",
    "CompressingCipher",
    "CompressionError",
    "DecompressionError",
    "PayloadLengthError",
    "PipelineExtResult",
    "UnknownCodecError",
    "compress_secret",
    "decode_payload",
    "decompress_secret",
    "encode_payload",
    "hide_ext",
    "load_improvements_config",
    "reveal_ext",
    "run_pipeline_ext",
]
