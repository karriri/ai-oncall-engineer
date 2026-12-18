"""Facade over the ONNX model subsystem (common.py and onnxruntime).

Strategies use one object instead of calling load, matrix, normalize
and run themselves and unpacking the cached (session, meta) tuple.
"""

try:  # Repository import: src.ml.pipeline
    from .common import load, matrix, normalize, run
except ImportError:  # Lambda imports from LAMBDA_TASK_ROOT
    from common import load, matrix, normalize, run


class ModelPipeline:
    """Unified interface to one named model: availability, metadata,
    input preparation and inference."""

    def __init__(self, name):
        self.name = name
        self._model = load(name)  # (session, meta) or None; cached in common

    @property
    def available(self):
        return self._model is not None

    @property
    def meta(self):
        return self._model[1]

    @property
    def version(self):
        return self.meta.get("version", "unknown")

    def prepare(self, series):
        """Series -> normalised input matrix; returns (x, mean, std)."""
        return normalize(
            matrix(series, self.meta["features"], self.meta["window"]),
            self.meta
        )

    def predict(self, x):
        """Runs the ONNX session on a prepared input."""
        return run(self._model[0], x)
