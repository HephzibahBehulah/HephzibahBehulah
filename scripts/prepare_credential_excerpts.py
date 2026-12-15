"""Make irreversible public top-of-page excerpts; originals stay outside the repo.
Run with an owner-supplied local manifest of key/path pairs. Inspect every result.
"""
import argparse,json,subprocess,tempfile
from pathlib import Path
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--sources',required=True);a=p.parse_args()
items=json.loads(Path(a.sources).read_text())
for item in items:
 with tempfile.TemporaryDirectory(prefix='private-credential-render-') as tmp:
  prefix=Path(tmp)/'page'
  subprocess.run(['pdftoppm','-f','1','-singlefile','-r','110','-png',item['path'],str(prefix)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  with Image.open(str(prefix)+'.png') as im:
   # Courses have long outlines; the excerpt intentionally retains only the top.
   limit=.58 if item['key'] in ['python','data','ml','cyber'] else .66
   crop=im.convert('RGB').crop((0,0,im.width,int(im.height*limit)))
   crop.thumbnail((960,1100))
   out=Image.new('RGB',(crop.width,crop.height+42),'#0B1220');out.paste(crop,(0,0))
   ImageDraw.Draw(out).text((15,crop.height+14),'PUBLIC EXCERPT / FOOTER & SIGNATURES EXCLUDED',fill='#E5C46C')
   out.save(R/'assets/credentials'/f'{item["key"]}.png',optimize=True)
print('Prepared eight public certificate excerpts; visually review before publication')
