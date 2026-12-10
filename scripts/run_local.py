from pathlib import Path
import subprocess,json
from evaluate import evaluate
ROOT=Path(__file__).resolve().parents[1]
out=ROOT/'output'/'local';out.mkdir(exist_ok=True,parents=True)
for image in sorted((ROOT/'inputs').glob('*.png')):
    p=subprocess.run(['tesseract',str(image),'stdout','-l','por','--psm','6'],capture_output=True,check=True)
    (out/f'{image.stem}.txt').write_text(p.stdout.decode('utf-8'),encoding='utf-8')
(out/'run.json').write_text(json.dumps({'engine':subprocess.check_output(['tesseract','--version'],text=True).splitlines()[0],'language':'por','psm':6},indent=2)+'\n')
evaluate('local')
