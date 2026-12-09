from unittest.mock import patch
from core import analyze


def test_low_confidence_manual_triage():
    result = analyze("Something is wrong. Please help.")
    assert result.confidence < 0.45
    assert result.team == "Manual triage"


def test_low_confidence_skips_external_llm():
    with patch("core.llm_draft") as mock_llm:
        result = analyze(
            "Something is wrong. Please help.",
            use_llm=True,
            api_key="test-key"
        )
        mock_llm.assert_not_called()
        assert result.team == "Manual triage"
        assert "Offline clarification" in result.mode


def test_low_confidence_requests_clarification():
    result = analyze("Something is wrong. Please help.")
    assert "more details" in result.response.lower()
    assert "clarification" in " ".join(result.steps).lower()


def test_low_confidence_summary_is_grounded():
    text = "Something is wrong. Please help."
    result = analyze(text)
    assert result.summary == text


def test_high_confidence_allows_llm():
    from core import Draft

    with patch("core.llm_draft") as mock_llm:
        mock_llm.return_value = Draft(
            summary="VPN connectivity issue.",
            response="Check connectivity and VPN status."
        )

        result = analyze(
            "My VPN keeps disconnecting and I cannot access the audit portal.",
            use_llm=True,
            api_key="test-key"
        )

        assert result.confidence >= 0.45
        mock_llm.assert_called_once()
        assert result.mode == "Live LLM draft"
        assert result.team == "Network Support"


def test_critical_incident_priority_preserved():
    result = analyze(
        "The production database is down and all employees are affected."
    )

    assert result.priority == "Critical"
    assert result.category == "Infrastructure"
    assert result.team == "Infrastructure Support"
