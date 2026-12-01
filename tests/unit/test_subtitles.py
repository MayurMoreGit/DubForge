from dubforge.models import Caption, Segment
from dubforge.services.subtitles import render_srt,timestamp

def test_timestamp():
    assert timestamp(3661.234)=="01:01:01,234"

def test_srt():
    caps=(Caption(Segment(0,0,1),"hello","नमस्ते"),Caption(Segment(1,1,2),"",""),Caption(Segment(2,2,3),"bye","hola"))
    assert render_srt(caps)=="1\n00:00:00,000 --> 00:00:01,000\nनमस्ते\n\n2\n00:00:02,000 --> 00:00:03,000\nhola\n"
