from abc import ABC, abstractmethod

class RiskLevel(ABC):
    def __init__(self, score: float):
        self.score = score

    @abstractmethod
    def name(self):
        pass

    @abstractmethod
    def should_alert(self):
        pass

    @abstractmethod
    def action(self):
        pass
