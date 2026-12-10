from pathlib import Path
import json,sys,unicodedata
ROOT=Path(__file__).resolve().parents[1]
def normalize(s): return ' '.join(unicodedata.normalize('NFC',s).split())
def distance(a,b):
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        new=[i]
        for j,y in enumerate(b,1): new.append(min(new[-1]+1,row[j]+1,row[j-1]+(x!=y)))
        row=new
    return row[-1]
def evaluate(engine):
    rows=[]
    for ref in sorted((ROOT/'reference').glob('*.txt')):
        target=ROOT/'output'/engine/ref.name
        if not target.exists(): raise SystemExit(f'Resultado ausente: {target}')
        a=normalize(ref.read_text(encoding='utf-8'));b=normalize(target.read_text(encoding='utf-8'))
        ce=distance(a,b);we=distance(a.split(),b.split())
        rows.append({'case':ref.stem,'characters':len(a),'character_errors':ce,'CER':ce/len(a),'words':len(a.split()),'word_errors':we,'WER':we/len(a.split())})
    result={'engine':engine,'normalization':'NFC + whitespace; case, punctuation and accents retained','cases':rows,'micro_CER':sum(x['character_errors'] for x in rows)/sum(x['characters'] for x in rows),'micro_WER':sum(x['word_errors'] for x in rows)/sum(x['words'] for x in rows)}
    (ROOT/'output'/engine/'metrics.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in ('local','azure'): raise SystemExit('Use: python scripts/evaluate.py local|azure')
    evaluate(sys.argv[1])
