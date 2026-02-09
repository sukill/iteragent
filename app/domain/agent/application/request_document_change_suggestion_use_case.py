from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any

from ..domain.scaffolding.port import ScaffoldingPort
from ..domain.resource.port import ResourceLoadingPort
from ..domain.execution.port import ExecutionVerificationPort
from ..domain.synthesis.port import SynthesisDisclosurePort

@dataclass(frozen=True)
class Comment:
    """
    피드백 댓글 정보를 담는 데이터 클래스
    """
    id: str
    content: str
    author_id: str
    created_at: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass(frozen=True)
class Document:
    """
    문서 정보를 담는 데이터 클래스
    """
    id: str
    content: str
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass(frozen=True)
class RequestDocumentChangeSuggestionCommand:
    """
    유즈케이스 실행을 위한 입력 커맨드 (Input DTO)
    """
    document: Document
    target_comment: Comment
    comment_history: List[Comment]
    user_id: str

@dataclass(frozen=True)
class DocumentChangeSuggestionResult:
    """
    유즈케이스 실행 결과 (Output DTO)
    """
    suggestion_id: str
    status: str  # ex: "PENDING", "COMPLETED", "FAILED"
    message: Optional[str] = None


class RequestDocumentChangeSuggestionUseCase:
    """
    문서 변경 제안 요청을 처리하는 유즈케이스 구현체.
    User Request -> [ UseCase ] -> Domain Scenarios (Ports)
    """
    
    def __init__(
        self,
        scaffolding_port: ScaffoldingPort,
        resource_loading_port: ResourceLoadingPort,
        execution_port: ExecutionVerificationPort,
        synthesis_port: SynthesisDisclosurePort
    ):
        self._scaffolding = scaffolding_port
        self._resource_loading = resource_loading_port
        self._execution = execution_port
        self._synthesis = synthesis_port

    def execute(self, command: RequestDocumentChangeSuggestionCommand) -> DocumentChangeSuggestionResult:
        """
        사용자의 피드백을 바탕으로 문서 변경 제안 프로세스를 실행합니다.
        (Scaffolding -> Loading -> Execution -> Synthesis)
        """
        
        # 1. [Phase 1] Scaffolding: 전략 및 에이전트 설계
        agent_plan = self._scaffolding.plan_agent_strategy(
            document=command.document,
            target_comment=command.target_comment,
            comment_history=command.comment_history
        )

        # 2. [Phase 2] Resource Loading: 컨텍스트 및 자원 로드
        agent_context = self._resource_loading.load_agent_resources(agent_plan)

        # 3. [Phase 3] Execution & Verification: 실행 및 교차 검증
        verification_report = self._execution.run_parallel_verification(agent_context)

        # 4. [Phase 4] Synthesis: 최종 제안 통합 및 결과 생성
        final_suggestion = self._synthesis.synthesize_final_suggestion(verification_report)

        return DocumentChangeSuggestionResult(
            suggestion_id=str(final_suggestion.id) if hasattr(final_suggestion, 'id') else "generated-id",
            status="COMPLETED",
            message="Suggestion created successfully."
        )
