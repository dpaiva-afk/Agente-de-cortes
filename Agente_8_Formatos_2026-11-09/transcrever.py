from pathlib import Path
import argparse,json
from faster_whisper import WhisperModel
p=argparse.ArgumentParser();p.add_argument('arquivo');p.add_argument('saida');a=p.parse_args()
r=Path(__file__).resolve().parent
m=WhisperModel(str(r/'Modelos/whisper-turbo'),device='cpu',compute_type='int8')
segments,info=m.transcribe(a.arquivo,language='pt',word_timestamps=True,vad_filter=True)
data=[dict(inicio=s.start,fim=s.end,texto=s.text,palavras=[dict(inicio=w.start,fim=w.end,texto=w.word) for w in (s.words or [])]) for s in segments]
Path(a.saida).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
print('Rascunho ASR salvo; conferir ouvindo o áudio original antes de editar')
