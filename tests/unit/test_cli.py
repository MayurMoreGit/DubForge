from dubforge.cli import main

def test_network_consent(capsys):
    assert main(["dub","missing.mp4","hi"])==1
    assert "--allow-network" in capsys.readouterr().err

def test_eval_cli(capsys):
    assert main(["eval"])==0
    assert '"passed": 3' in capsys.readouterr().out

def test_path_collision(tmp_path,capsys):
    p=tmp_path/"test.mp4"
    assert main(["dub",str(p),"hi","--provider","demo","--output",str(p)])==1
    assert "different files" in capsys.readouterr().err
