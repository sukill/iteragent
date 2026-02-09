from abc import ABC, abstractmethod
from typing import Any

class SynthesisDisclosurePort(ABC):
    @abstractmethod
    def synthesize_final_suggestion(self, report: Any) -> Any:
        pass
