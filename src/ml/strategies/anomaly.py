
"""Стратегия обнаружения аномалий во временных рядах."""

import math
import numpy as np

try:
    from .base import MLStrategy
    from ..pipeline import ModelPipeline
except ImportError:
    from strategies.base import MLStrategy
    from pipeline import ModelPipeline


class AnomalyStrategy(MLStrategy):
    """Обнаруживает аномалии с помощью ONNX-модели."""

    def execute(self, series):
        model = ModelPipeline("anomaly")

        if not model.available:
            return {"available": False}

        x, _, _ = model.prepare(series)

        recon = model.predict(x)
        score = float(np.mean((recon - x) ** 2))
        thr = float(model.meta.get("threshold", math.inf))

        return {
            "available": True,
            "version": model.version,
            "anomaly_score": round(score, 4),
            "is_anomaly": score > thr,
            "threshold": thr
        }
