import json
from dubforge.cli import main


def test_cli_workflow(sample_video,tmp_path,capsys):
    out=tmp_path/'output.mp4'; srt=tmp_path/'out.srt'; db=tmp_path/'jobs.db'
    args=['dub',str(sample_video),'hi','--provider','demo','--output',str(out),'--subtitles',str(srt),'--db',str(db)]
    assert main(args)==0
    result=json.loads(capsys.readouterr().out)
    assert result['segments']==1 and result['job_id']
    assert out.is_file() and 'नमस्ते दुनिया' in srt.read_text(encoding='utf-8')
    assert main(['jobs','--db',str(db)])==0
    assert json.loads(capsys.readouterr().out)[0]['status']=='succeeded'
    assert main(args)==1
    assert 'exists' in capsys.readouterr().err
