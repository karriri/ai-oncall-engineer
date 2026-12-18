
"""Стратегия прогнозирования временных рядов."""

try:
    from .base import MLStrategy
    from ..pipeline import ModelPipeline
except ImportError:
    from strategies.base import MLStrategy
    from pipeline import ModelPipeline


class ForecastStrategy(MLStrategy):
    """Выполняет прогнозирование с помощью ONNX-модели."""

    def execute(self, series):
        model = ModelPipeline("forecast")

        if not model.available:
            return {"available": False}

        feats, horizons = model.meta["features"], model.meta["horizons"]

        x, mean, std = model.prepare(series)

        y = model.predict(x) * std + mean

        out = {}

        for j, f in enumerate(feats):
            hi = 100.0 if f in ("cpu", "mem", "disk") else None
            vals = {}

            for i, h in enumerate(horizons):
                v = max(0.0, float(y[i][j]))
                vals[f"f{h}"] = round(min(v, hi) if hi else v, 2)

            out[f] = vals

        return {
            "available": True,
            "version": model.version,
            "forecast": out
        }
