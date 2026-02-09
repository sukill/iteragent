from abc import ABC, abstractmethod
from typing import Any

class ExecutionVerificationPort(ABC):
    @abstractmethod
    def run_parallel_verification(self, context: Any) -> Any:
        pass
