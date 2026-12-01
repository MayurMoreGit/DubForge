import wave
import pytest
from dubforge.media.audio import fit_audio,RATE
from dubforge.media.runner import CommandRunner

pytestmark=pytest.mark.media

@pytest.mark.parametrize("length",[0.2,3.0])
def test_audio_alignment(sample_video,tmp_path,length):
    raw=tmp_path/"raw.wav"; out=tmp_path/"fitted.wav"
    with wave.open(str(raw),"wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(16000)
        f.writeframes(b"\0\0"*round(16000*length))
    fit_audio(raw,out,1.0,CommandRunner())
    with wave.open(str(out),"rb") as f:
        assert f.getnframes()==RATE
        assert f.getframerate()==RATE
