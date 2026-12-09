import pytest
from unittest.mock import patch
from core import Draft, validate_draft, analyze

@pytest.mark.parametrize("response", [
    "We have escalated your ticket.",
    "Our team is following the approved incident runbook.",
    "We are consulting the troubleshooting guide.",
    "The account has been unlocked.",
])
def test_unsupported_claim(response):
    with pytest.raises(ValueError):
        validate_draft(Draft(summary="Issue reported", response=response))

def test_recommended_action_allowed():
    draft = Draft(summary="VPN issue", response="Please check connectivity and contact support.")
    assert validate_draft(draft) == draft

@patch("core.requests.post")
def test_unsafe_draft_falls_back(post):
    post.return_value.json.return_value = {"choices": [{"message": {"content": '{"summary":"VPN issue","response":"We have escalated your ticket."}'}}]}
    result = analyze("VPN connection times out", True, "fake")
    assert "fallback" in result.mode
    assert result.review_required
