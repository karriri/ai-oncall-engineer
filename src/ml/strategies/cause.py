
"""Стратегия определения вероятной причины проблемы."""

import numpy as np

try:
    from .base import MLStrategy
    from ..pipeline import ModelPipeline
except ImportError:
    from strategies.base import MLStrategy
    from pipeline import ModelPipeline


class CauseStrategy(MLStrategy):
    """Определяет наиболее вероятную причину проблемы."""

    def execute(self, series):
        model = ModelPipeline("cause")

        if not model.available:
            return {"available": False}

        meta = model.meta
        x, _, _ = model.prepare(series)

        logits = model.predict(x).astype(np.float64)

        if not meta.get("outputs_probabilities"):
            e = np.exp(logits - logits.max())
            logits = e / e.sum()

        k = int(np.argmax(logits))

        return {
            "available": True,
            "version": model.version,
            "cause": meta["classes"][k],
            "probability": round(float(logits[k]), 3),
            "all": {
                c: round(float(p), 3)
                for c, p in zip(meta["classes"], logits)
            }
        }
