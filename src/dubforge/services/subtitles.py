from ..models import Caption

def timestamp(seconds: float) -> str:
    ms = round(seconds * 1000)
    hours, ms = divmod(ms, 3600000)
    minutes, ms = divmod(ms, 60000)
    secs, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{ms:03}"

def render_srt(captions: tuple[Caption, ...]) -> str:
    blocks = []
    for caption in captions:
        text = " ".join(caption.translated.split())
        if text:
            s = caption.segment
            blocks.append(f"{len(blocks)+1}\n{timestamp(s.start)} --> {timestamp(s.end)}\n{text}\n")
    return "\n".join(blocks)
