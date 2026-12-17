
"""Lambda entry point for the Kezekshi ML strategies."""

from abc import ABC, abstractmethod

try:  # Repository import: src.ml.handler
    from .common import load
    from .strategies import AnomalyStrategy, CauseStrategy, ForecastStrategy
except ImportError:  # Lambda imports from LAMBDA_TASK_ROOT
    from common import load
    from strategies import AnomalyStrategy, CauseStrategy, ForecastStrategy


class TaskProcessorFactory(ABC):
    """Abstract factory for creating ML task strategies."""

    @abstractmethod
    def create_processor(self):
        pass

    def execute(self, series):
        processor = self.create_processor()
        return processor.execute(series)


class ForecastFactory(TaskProcessorFactory):
    def create_processor(self):
        return ForecastStrategy()


class CauseFactory(TaskProcessorFactory):
    def create_processor(self):
        return CauseStrategy()


class AnomalyFactory(TaskProcessorFactory):
    def create_processor(self):
        return AnomalyStrategy()


FACTORIES = {
    "forecast": ForecastFactory,
    "cause": CauseFactory,
    "anomaly": AnomalyFactory,
}


def handler(event, context=None):
    event = event or {}
    task = event.get("task")
    series = event.get("series") or {}

    if task == "info":
        models = {}
        for name in ("forecast", "cause", "anomaly"):
            model = load(name)
            models[name] = (
                model[1].get("version", "unknown") if model else None
            )
        return {"available": True, "models": models}

    factory_class = FACTORIES.get(task)

    if factory_class is None:
        return {"available": False, "error": f"unknown task {task!r}"}

    try:
        factory = factory_class()
        return factory.execute(series)
    except Exception as e:
        print(f"ERROR {task}: {e!r}")
        return {"available": False, "error": str(e)}
