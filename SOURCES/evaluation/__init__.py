"""Evaluation package of Phase 8 (Plans/06_PAPER): lecturer-feedback stage PF and the paper.

Kept outside ``src/`` on purpose: ``src/`` is the application (crypto, stego, pipeline,
improvements, UI, packaged into the .exe); ``evaluation/`` only measures it. The dependency
goes one way: ``evaluation`` and ``scripts/paper`` import ``src``; ``src`` never imports
``evaluation`` or ``scripts`` (checked by ``tests/test_paper_metrics.py``).
"""
