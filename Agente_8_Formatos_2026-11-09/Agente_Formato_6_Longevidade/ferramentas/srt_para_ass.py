"""Converte SRT revisado para o estilo aprovado. Python3, sem dependências."""
from pathlib import Path
import re,sys
def tc(s):
 h,m,z=re.split(':',s);sec,ms=re.split('[,.]',z)
 cent=round((int(h)*3600+int(m)*60+int(sec)+int(ms)/1000)*100)
 h,cent=divmod(cent,360000);m,cent=divmod(cent,6000);s,cs=divmod(cent,100)
 return f'{h}:{m:02}:{s:02}.{cs:02}'
def convert(source,target):
 root=Path(__file__).resolve().parents[1]
 header=(root/'referencias/legendas_aprovadas.ass').read_text(encoding='utf8').split('Dialogue:')[0]
 lines=[]
 for block in re.split(r'\n\s*\n',Path(source).read_text(encoding='utf-8-sig').replace('\r','').strip()):
  parts=block.splitlines();idx=next((i for i,l in enumerate(parts) if '-->' in l),None)
  if idx is None:raise ValueError('Bloco sem tempos SRT')
  a,b=parts[idx].split('-->');a=tc(a.strip());b=tc(b.strip().split()[0])
  text=' '.join(parts[idx+1:]).strip()
  if any(c in text for c in '{}\\'):raise ValueError('Remova tags e escapes do SRT')
  for layer,pos,extra in [(0,'543,964',r'\c&H000000&\alpha&H00&\bord0\shad0\blur3'),(1,'540,960','')]:
   lines.append(f'Dialogue: {layer},{a},{b},Default,,0,0,0,,{{\\pos({pos}){extra}}}{text}')
 Path(target).parent.mkdir(parents=True,exist_ok=True)
 Path(target).write_text(header+'\n'.join(lines)+'\n',encoding='utf8')
if __name__=='__main__':
 if len(sys.argv)!=3:raise SystemExit('Uso: python srt_para_ass.py entrada.srt saida.ass')
 convert(sys.argv[1],sys.argv[2])
