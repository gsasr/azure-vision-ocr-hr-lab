from pathlib import Path
import json,os,urllib.request,urllib.error,urllib.parse
from evaluate import evaluate
ROOT=Path(__file__).resolve().parents[1]
endpoint=os.environ.get('VISION_ENDPOINT','').rstrip('/')
key=os.environ.get('VISION_KEY','')
url=urllib.parse.urlsplit(endpoint)
if not key or url.scheme!='https' or not url.hostname or not url.hostname.endswith('.cognitiveservices.azure.com') or url.path or url.query or url.fragment or url.username or url.password or url.port:
    raise SystemExit('Configure VISION_ENDPOINT (HTTPS do recurso Azure) e VISION_KEY no ambiente local. Nunca publique a chave.')
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None
opener=urllib.request.build_opener(NoRedirect())
out=ROOT/'output'/'azure';out.mkdir(exist_ok=True,parents=True)
for img in sorted((ROOT/'inputs').glob('*.png')):
    req=urllib.request.Request(endpoint+'/computervision/imageanalysis:analyze?api-version=2024-02-01&features=read',data=img.read_bytes(),headers={'Ocp-Apim-Subscription-Key':key,'Content-Type':'application/octet-stream'},method='POST')
    try:
        with opener.open(req,timeout=60) as r:
            status = r.status
            data=json.load(r)
    except urllib.error.HTTPError as e: raise SystemExit(f'{img.name}: HTTP {e.code}; interrompido sem publicar credenciais.')
    lines=[line['text'] for block in data['readResult']['blocks'] for line in block['lines']]
    (out/f'{img.stem}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (out/f'{img.stem}.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'{img.name} | HTTP {status} | {len(lines)} linhas | modelo {data.get("modelVersion", "não informado")}')
evaluate('azure')
