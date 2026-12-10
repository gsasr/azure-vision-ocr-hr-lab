from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json
ROOT=Path(__file__).resolve().parents[1]
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
CASES=[('01-treinamento',['TREINAMENTO INTERNO','Empresa fictícia | Unidade Alfa','Data: 18/12/2026','Horário: 09:00 às 11:00','Local: Sala 04','Tema: Integração e segurança','AMOSTRA FICTÍCIA'], 'clean'),('02-turno',['AVISO DE TURNO','Empresa fictícia | Unidade Beta','Turno B: 14:00 às 22:00','Pausa: 18:00 às 18:30','Vigência: 21/12/2026','AMOSTRA FICTÍCIA'], 'rotation'),('03-seguranca',['AVISO DE SEGURANÇA','Empresa fictícia | Unidade Gama','Use proteção auditiva.','Comunique ocorrências à liderança.','Ponto de encontro: Portão 2','AMOSTRA FICTÍCIA'],'low_contrast')]
for stem,lines,kind in CASES:
    im=Image.new('RGB',(1200,720),'#e7ebed' if kind=='low_contrast' else '#f7f8f6'); d=ImageDraw.Draw(im)
    d.rectangle((38,38,1162,682),outline='#a7b0b7' if kind=='low_contrast' else '#17374b',width=4)
    for i,line in enumerate(lines):
        size=50 if i==0 else 35
        d.text((80,85+i*78),line,font=ImageFont.truetype(BOLD if i==0 else FONT,size),fill='#7a858d' if kind=='low_contrast' else '#193544')
    if kind=='rotation': im=im.rotate(7,expand=True,fillcolor='#d6dadd')
    if kind=='low_contrast': im=im.resize((600,360)).filter(ImageFilter.GaussianBlur(.75))
    im.save(ROOT/'inputs'/f'{stem}.png')
    (ROOT/'reference'/f'{stem}.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
(ROOT/'reference'/'cases.json').write_text(json.dumps([{'id':s,'condition':k} for s,l,k in CASES],indent=2)+'\n')
