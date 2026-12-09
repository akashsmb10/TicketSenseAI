import pytest
from unittest.mock import patch,Mock
from core import analyze,priority,redact,evaluate,Draft
@pytest.mark.parametrize('text,expected',[('all users affected','Critical'),('unable to login','High'),('how to print','Low'),('printer jams','Medium')])
def test_priority(text,expected):assert priority(text)==expected
def test_redact():assert 'secret' not in redact('password=secret a@b.com') and 'a@b.com' not in redact('a@b.com')
def test_empty():
 with pytest.raises(ValueError):analyze(' ')
def test_long():
 with pytest.raises(ValueError):analyze('x'*4001)
def test_offline():
 r=analyze('VPN connection times out');assert r.category=='Network' and r.review_required and 'Offline' in r.mode
def test_missing_key():assert 'missing API key' in analyze('printer jams',True).mode
def test_schema():
 with pytest.raises(ValueError):Draft(summary='',response='ok')
@patch('core.requests.post')
def test_live_mock(post):
 post.return_value=Mock();post.return_value.json.return_value={'choices':[{'message':{'content':'{"summary":"VPN failure","response":"Check connectivity."}'}}]};r=analyze('VPN connection times out',True,'fake');assert r.mode=='Live LLM draft' and r.summary=='VPN failure';assert post.call_args.kwargs['timeout']==90
@patch('core.requests.post')
def test_bad_output(post):
 post.return_value=Mock();post.return_value.json.return_value={'choices':[{'message':{'content':'{}'}}]};assert 'fallback' in analyze('VPN connection times out',True,'fake').mode
def test_evaluation():
 r=evaluate();assert r['train_rows']==432 and r['test_rows']==144 and r['test_scenarios']==18

def test_groups_disjoint():
 from core import dataset,split_data
 d=dataset();a,b=split_data(d);assert not set(a.scenario)&set(b.scenario);assert not set(a.text)&set(b.text);assert len(d)==576

def test_comparison():
 r=evaluate();assert len(r['models'])==4
 for v in r['models'].values():assert 0<=v['cv_macro_f1']<=1 and sum(map(sum,v['confusion_matrix']))==144

def test_critical_precedence():assert priority('all users affected, how to login')=='Critical'

def test_no_secret_sent():
 with patch('core.requests.post') as post:
  post.return_value.json.return_value={'choices':[{'message':{'content':'{"summary":"Issue","response":"Review."}'}}]}
  analyze('VPN password=secret',True,'fake');assert 'secret' not in post.call_args.kwargs['json']['messages'][1]['content']
