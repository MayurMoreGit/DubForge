import pytest
from dubforge.config import DubConfig
from dubforge.services.pipeline import DubbingPipeline
from dubforge.providers.demo import demo_providers
from dubforge.providers.base import Providers
from dubforge.storage.jobs import JobStore
from dubforge.media.probe import probe
from dubforge.media.runner import CommandRunner
from dubforge.errors import ProviderError

pytestmark=pytest.mark.media

def test_full_video_duration(sample_video,tmp_path):
    out=tmp_path/"out.mp4"
    store=JobStore(tmp_path/"jobs.db")
    result=DubbingPipeline(demo_providers(),DubConfig(segment_seconds=1),store).run(sample_video,out)
    before=probe(sample_video,CommandRunner()); after=probe(out,CommandRunner())
    assert after.has_audio and after.has_video
    assert abs(after.duration-before.duration)<0.08
    assert len(result.captions)==3
    assert store.recent()[0]["status"]=="succeeded"
    assert not list(tmp_path.glob("dubforge-*"))

def test_failure_cleanup(sample_video,tmp_path):
    class Broken:
        def translate(self,*args): raise ProviderError("test error")
    base=demo_providers(); providers=Providers(base.transcriber,Broken(),base.synthesizer)
    store=JobStore(tmp_path/"jobs.db"); out=tmp_path/"out.mp4"
    with pytest.raises(ProviderError):
        DubbingPipeline(providers,DubConfig(),store).run(sample_video,out)
    assert not out.exists() and not list(tmp_path.glob("dubforge-*"))
    assert store.recent()[0]["status"]=="failed"

def test_silence(sample_video,tmp_path):
    class Silent:
        def transcribe(self,*args): return ""
    base=demo_providers(); providers=Providers(Silent(),base.translator,base.synthesizer)
    result=DubbingPipeline(providers,DubConfig()).run(sample_video,tmp_path/"silent.mp4")
    assert all(not c.translated for c in result.captions)
