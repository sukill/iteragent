import sys
import os
from unittest.mock import MagicMock
from dataclasses import dataclass

# Add the project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.domain.agent.application.request_document_change_suggestion_use_case import (
    RequestDocumentChangeSuggestionUseCase,
    RequestDocumentChangeSuggestionCommand,
    Document,
    Comment
)

def test_use_case_execution():
    # Mock Ports
    scaffolding_port = MagicMock()
    resource_loading_port = MagicMock()
    execution_port = MagicMock()
    synthesis_port = MagicMock()

    # Mock return values
    scaffolding_port.plan_agent_strategy.return_value = "mock_plan"
    resource_loading_port.load_agent_resources.return_value = "mock_context"
    execution_port.run_parallel_verification.return_value = "mock_report"
    
    final_suggestion_mock = MagicMock()
    final_suggestion_mock.id = "suggestion-123"
    synthesis_port.synthesize_final_suggestion.return_value = final_suggestion_mock

    # Instantiate Use Case
    use_case = RequestDocumentChangeSuggestionUseCase(
        scaffolding_port=scaffolding_port,
        resource_loading_port=resource_loading_port,
        execution_port=execution_port,
        synthesis_port=synthesis_port
    )

    # Create Command
    doc = Document(id="doc1", content="Hello World")
    target_comment = Comment(id="c1", content="Change this", author_id="u1")
    history = [Comment(id="h1", content="Initial comment", author_id="u2")]
    
    command = RequestDocumentChangeSuggestionCommand(
        document=doc,
        target_comment=target_comment,
        comment_history=history,
        user_id="u1"
    )

    # Execute
    result = use_case.execute(command)

    # Verify
    print(f"Result suggestion_id: {result.suggestion_id}")
    assert result.suggestion_id == "suggestion-123"
    assert result.status == "COMPLETED"

    # Verify port call
    scaffolding_port.plan_agent_strategy.assert_called_once_with(
        document=doc,
        target_comment=target_comment,
        comment_history=history
    )
    print("Verification successful!")

if __name__ == "__main__":
    try:
        test_use_case_execution()
    except Exception as e:
        print(f"Verification failed: {e}")
        sys.exit(1)
