from abc import ABC, abstractmethod
from typing import Any, List, TYPE_CHECKING

if TYPE_CHECKING:
    from ..application.request_document_change_suggestion_use_case import Document, Comment

class ScaffoldingPort(ABC):
    @abstractmethod
    def plan_agent_strategy(
        self, 
        document: "Document", 
        target_comment: "Comment", 
        comment_history: List["Comment"]
    ) -> Any:
        pass
