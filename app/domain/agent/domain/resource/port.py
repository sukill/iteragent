from abc import ABC, abstractmethod
from typing import Any

class ResourceLoadingPort(ABC):
    @abstractmethod
    def load_agent_resources(self, plan: Any) -> Any:
        pass
