import pytest
import requests
from unittest.mock import Mock, patch
from core import analyze


def success_response():
    r = Mock()
    r.json.return_value = {'choices': [{'message': {'content': '{"summary":"VPN issue","response":"Check connectivity."}'}}]}
    return r


def error_response(status):
    r = Mock()
    r.status_code = status
    r.raise_for_status.side_effect = requests.HTTPError(response=r)
    return r


@pytest.mark.parametrize('status', [503, 429])
def test_retry_then_success(status):
    with patch('core.requests.post') as post, patch('core.time.sleep') as sleep:
        post.side_effect = [error_response(status), success_response()]
        assert analyze('VPN connection times out', True, 'fake').mode == 'Live LLM draft'
        assert post.call_count == 2
        sleep.assert_called_once_with(2)


def test_no_retry_on_404():
    with patch('core.requests.post') as post, patch('core.time.sleep') as sleep:
        post.return_value = error_response(404)
        assert 'fallback' in analyze('VPN connection times out', True, 'fake').mode
        assert post.call_count == 1
        sleep.assert_not_called()


def test_retry_exhaustion():
    with patch('core.requests.post') as post, patch('core.time.sleep') as sleep:
        post.return_value = error_response(503)
        assert 'fallback' in analyze('VPN connection times out', True, 'fake').mode
        assert post.call_count == 3
        assert [c.args[0] for c in sleep.call_args_list] == [2, 4]


def test_timeout_recovery():
    with patch('core.requests.post') as post, patch('core.time.sleep') as sleep:
        post.side_effect = [requests.Timeout(), success_response()]
        assert analyze('VPN connection times out', True, 'fake').mode == 'Live LLM draft'
        assert post.call_count == 2
        sleep.assert_called_once_with(2)


def test_invalid_schema_no_retry():
    with patch('core.requests.post') as post, patch('core.time.sleep') as sleep:
        r = Mock()
        r.json.return_value = {'choices': [{'message': {'content': '{}'}}]}
        post.return_value = r
        assert 'fallback' in analyze('VPN connection times out', True, 'fake').mode
        assert post.call_count == 1
        sleep.assert_not_called()
