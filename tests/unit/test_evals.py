import pytest
from dubforge.evals.metrics import word_error_rate,exact_match
from dubforge.evals.dataset import load_cases
from dubforge.harness.runner import evaluate
from dubforge.providers.demo import demo_providers

def test_metrics():
    assert exact_match(" HELLO, world! ","hello world")
    assert word_error_rate("a b c","a x c")==pytest.approx(1/3)
    assert word_error_rate("","a b")==2
    assert word_error_rate("नमस्ते दुनिया","नमस्ते दुनिया")==0

def test_smoke():
    report=evaluate(load_cases(),demo_providers())
    assert report["passed"]==report["total"]==3

def test_bad_dataset(tmp_path):
    path=tmp_path/"bad.json"; path.write_text('[{}]')
    with pytest.raises(ValueError): load_cases(path)

def test_failure_count():
    cases=load_cases(); cases[0]["expected"]="wrong"
    assert evaluate(cases,demo_providers())["passed"]==2


def test_asr_case(tmp_path):
    import json
    path=tmp_path/'cases.json'
    path.write_text(json.dumps([{'id':'a','kind':'asr','source':'en-US','audio':'demo.wav','expected':'Hello world'}]))
    cases=load_cases(path)
    assert cases[0]['audio']==str(tmp_path/'demo.wav')
    result=evaluate(cases,demo_providers())
    assert result['cases'][0]['wer']==0
