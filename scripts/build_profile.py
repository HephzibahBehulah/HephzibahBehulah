"""Build public CV/resume and original film scenes from reviewed public facts only."""
import base64,json
from html import escape as E
from pathlib import Path
R=Path(__file__).resolve().parents[1]
D=json.loads((R/'profile_data.json').read_text())
OUT=R/'build';OUT.mkdir(exist_ok=True)
def image(path):
 p=R/path;return 'data:image/'+('jpeg' if p.suffix=='.jpg' else 'png')+';base64,'+base64.b64encode(p.read_bytes()).decode()
def heading(title):return '<h2>'+E(title)+'</h2>'
def block(title,sub,body=''):return '<article><h3>'+E(title)+'</h3><div class="meta">'+E(sub)+'</div>'+body+'</article>'
def bullets(items):return '<ul>'+''.join('<li>'+E(x)+'</li>' for x in items)+'</ul>'
def header():return '<header><div class="brand">HEPHZIBAH BEHULAH / PROFESSIONAL PROFILE</div><h1>'+E(D['name'])+'</h1><p class="role">'+E(D['headline'])+'</p><p>'+E(D['location'])+' · <a href="'+D['links']['portfolio']+'">hephzibahbehulah.com</a></p><p class="contacts"><a href="'+D['links']['linkedin']+'">linkedin.com/in/isaacoluwoleadigun</a> · <a href="'+D['links']['github']+'">github.com/HephzibahBehulah</a></p></header>'
def experience(short=False):
 items=D['experience'][:1] if short else D['experience']
 return heading('Professional experience')+''.join(block(x['role']+' · '+x['company'],x['dates']+' / '+x['place'],bullets(x['details'][:1] if short else x['details'])) for x in items)
def education():return heading('Education')+''.join(block(x['name'],x['institution']+' / '+x['dates'],'<p>'+E(x['note'])+'</p>' if x['note'] else '') for x in D['education'])
def skills():return heading('Technical focus')+''.join('<p class="skill"><strong>'+E(k)+':</strong> '+E(v)+'</p>' for k,v in D['skills'].items())
def courses(short=False):return heading('ReDI School · completed courses')+(''.join('<p class="compact"><strong>'+E(x['name'])+'</strong> · '+E(x['dates'])+'</p>' for x in D['courses']) if short else ''.join(block(x['name'],x['dates'],'<p>'+E(x['focus'])+'</p>') for x in D['courses']))
def projects(short=False):
 xs=D['projects'][:2] if short else D['projects']
 return heading('Selected personal projects')+''.join(block(x['name'],'','<p>'+E(x['description'])+'</p><a class="projectlink" href="'+E(x['url'])+'">'+E(x['url'].replace('https://',''))+'</a>') for x in xs)
style='''@page{size:A4;margin:15mm 17mm}*{box-sizing:border-box}body{font-family:Arial,sans-serif;color:#142536;margin:0;font-size:10pt;line-height:1.35}h1{font-size:27pt;line-height:1.1;margin:7px 0;color:#0B1220}header{padding-bottom:10px;border-bottom:3px solid #08788B;margin-bottom:12px}header p{margin:4px 0}.brand{font-size:8pt;letter-spacing:1.6px;color:#805D0B;font-weight:bold}.role{font-weight:bold;font-size:11.5pt}.contacts{font-size:9pt}h2{font-size:11pt;color:#08788B;border-bottom:1px solid #D6E1E9;margin:15px 0 7px;padding-bottom:3px;letter-spacing:.3px}h3{font-size:10.4pt;margin:0 0 2px;color:#0B1220}.meta{font-size:9pt;color:#4D6073}p{margin:5px 0}article{margin:0 0 10px;break-inside:avoid}ul{padding-left:17px;margin:5px 0}li{margin:2px 0}a{color:#155784;text-decoration:none}.projectlink{font-size:8.5pt;overflow-wrap:anywhere}.page{min-height:260mm;position:relative;break-after:page;padding-bottom:12mm}.page:last-child{break-after:auto}.footer{position:absolute;bottom:0;left:0;right:0;color:#607388;font-size:8pt;border-top:1px solid #D6E1E9;padding-top:5px;display:flex;justify-content:space-between}.skill{margin:5px 0}.compact{margin:4px 0}.resume{font-size:9.2pt;line-height:1.3}.resume h1{font-size:25pt}.resume h2{margin-top:11px}.resume article{margin-bottom:7px}.resume header{margin-bottom:9px}.resume .page{min-height:260mm}@media screen{body{max-width:176mm;margin:20px auto;background:#fff}}'''
def page(content,number):return '<section class="page">'+content+'<footer class="footer"><span>Isaac Oluwole Adigun · Public professional profile</span><span>'+str(number)+'</span></footer></section>'
cv1=header()+heading('Profile')+'<p>'+E(D['summary'])+'</p>'+experience()+education()+skills()
cv2='<div class="brand">ISAAC OLUWOLE ADIGUN / PROJECTS & CONTINUING LEARNING</div>'+projects()+courses()+heading('Workshops')+bullets(D['workshops'])+heading('Additional training & languages')+'<p>'+E(D['additional_training'])+'</p><p>Languages: '+E(' · '.join(D['languages']))+'</p>'
resume=header()+heading('Profile')+'<p>'+E(D['summary'])+'</p>'+experience(True)+education()+skills()+projects(True)+courses(True)
for name,body,cls in [('cv',page(cv1,1)+page(cv2,2),''),('resume',page(resume,1),'resume')]:
 (OUT/(name+'.html')).write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>'+E(D['name'])+' · '+name.upper()+'</title><style>'+style+'</style><body class="'+cls+'">'+body+'</body></html>')
# Plain-text Markdown companion for recruiters and accessible reuse.
md='# '+D['name']+'\n\n'+D['headline']+'\n\n'+D['location']+' · '+D['links']['linkedin']+' · '+D['links']['github']+'\n\n## Profile\n\n'+D['summary']+'\n\n## Experience\n\n'
for x in D['experience']:md+='### '+x['role']+' · '+x['company']+'\n'+x['dates']+' · '+x['place']+'\n\n'+'\n'.join('- '+d for d in x['details'])+'\n\n'
md+='## Education\n\n'
for x in D['education']:md+='- **'+x['name']+'** · '+x['institution']+' · '+x['dates']+('. '+x['note'] if x['note'] else '')+'\n'
md+='\n## ReDI School courses\n\n'+'\n'.join('- **'+x['name']+'** · '+x['dates']+'. '+x['focus'] for x in D['courses'])+'\n\n## Workshops\n\n'+'\n'.join('- '+x for x in D['workshops'])+'\n\n## Selected personal projects\n\n'+'\n'.join('- ['+x['name']+']('+x['url']+'): '+x['description'] for x in D['projects'])+'\n\n## Technical focus\n\n'+'\n'.join('- **'+k+':** '+v for k,v in D['skills'].items())+'\n\n## Additional training\n\n'+D['additional_training']+'\n'
(R/'documents/CV.md').write_text(md)
# Original career-film frames. No stock footage, synthesized face or employer footage.
filmcss='''*{box-sizing:border-box}body{margin:0;width:1280px;height:720px;overflow:hidden;background:#0B1220;color:#F8FAFC;font-family:Arial,sans-serif}body:before{content:"";position:absolute;inset:0;background:linear-gradient(125deg,#2563EB22,transparent 55%,#22D3EE16);border:1px solid #22D3EE44;margin:16px;border-radius:20px}.inner{position:relative;padding:46px 62px;height:100%}.top{display:flex;align-items:center;gap:22px;font-size:15px;letter-spacing:3px;color:#D4AF37}.logo{width:90px;height:48px;object-fit:contain}.number{margin-left:auto;color:#8BA8C1}.eyebrow{font:16px monospace;letter-spacing:2px;color:#22D3EE;margin:32px 0 18px}h1{font-size:58px;line-height:1.08;margin:0 0 26px;letter-spacing:-1px}h2{font-size:40px;margin:0 0 20px;line-height:1.14}h3{font-size:27px;margin:0 0 12px}.accent{color:#22D3EE}.muted{color:#B4C9DA}.body{max-width:740px;font-size:24px;line-height:1.5}.portrait{position:absolute;right:64px;top:137px;width:345px;height:450px;object-fit:cover;border:1px solid #22D3EE;border-radius:18px}.left{max-width:720px;padding-top:18px}.footer{position:absolute;bottom:34px;left:62px;right:62px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #28465C;padding-top:16px;font-size:16px;color:#AFC5D8}.gold{color:#D4AF37}.chip{padding:9px 14px;display:inline-block;border:1px solid #376078;border-radius:8px;font-size:18px;margin:4px}.timeline{display:grid;grid-template-columns:220px 1fr;gap:18px;margin:26px 0;font-size:24px}.year{font:19px monospace;color:#D4AF37}.cards{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:24px}.card{background:#102336;border:1px solid #2F556D;border-radius:12px;padding:20px}.card h3{font-size:25px}.card p{margin:10px 0 0;font-size:19px;color:#AFC5D8}.plot{position:absolute;right:58px;top:150px;width:554px;height:462px;object-fit:contain;background:white;border-radius:12px;padding:8px}.half{width:525px;padding-top:24px}.small{font-size:17px;line-height:1.4}.models{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:24px 0;color:#D4AF37;font-size:21px}.subtitle{font-size:19px;color:#AFC5D8;margin-top:22px}'''
frames=[
 '<div class="left"><div class="eyebrow">ENGINEERING ROOTS. DIGITAL HORIZONS.</div><h1>ISAAC OLUWOLE<br><span class="accent">ADIGUN</span></h1><p class="body">Elektroniker · Software · Data · AI<br><span class="muted">A practical path from circuits<br>to digital tools.</span></p><div class="chip">Hamburg</div><div class="chip">Hephzibah Behulah</div></div><img class="portrait" src="'+image('profile.jpg')+'">',
 '<div class="eyebrow">01 / THE ELECTRICAL FOUNDATION</div><h2>Understand the system.<br><span class="accent">Make the connections.</span></h2><div class="timeline"><div class="year">AUG 2022 → NOW</div><div><h3>Centerline Design GmbH</h3><span class="muted">Elektroniker · Installation & Electrics · Hamburg</span></div></div><div class="timeline"><div class="year">2017 / 2021</div><div><h3>University of Lagos</h3><span class="muted">Electrical internship experience · Nigeria</span></div></div><div class="timeline"><div class="year">2012 → 2019</div><div><h3>HND · Electrical & Electronics Engineering</h3><span class="muted">Kwara State Polytechnic · Nigeria</span></div></div>',
 '<div class="eyebrow">02 / CONTINUING LEARNING AT REDI SCHOOL</div><h2>Learn it. Build it.<br><span class="accent">Put it into practice.</span></h2><div class="cards">'+''.join('<div class="card"><h3>'+E(c['name'])+'</h3><p>'+E(c['dates'])+'</p></div>' for c in D['courses'])+'</div><p class="subtitle">Current focus: personal development, independent learning and home-lab practice.</p>',
 '<div class="half"><div class="eyebrow">03 / SELECTED PERSONAL WORK</div><h2>Loan approval.<br><span class="accent">Six-model study.</span></h2><p class="body">Data preparation.<br>Class imbalance.<br>Model evaluation.</p><div class="models"><span>Logistic Regression</span><span>Decision Tree</span><span>Random Forest</span><span>XGBoost</span><span>LightGBM</span><span>CatBoost</span></div><p class="small muted">The figure is recorded output from my published notebook, not a new experiment or a production lending system.</p></div><img class="plot" src="'+image('assets/loan-correlation.png')+'">'
]
for i,content in enumerate(frames):
 top='<div class="top"><img class="logo" src="'+image('assets/hb-official.jpg')+'"><span>HEPHZIBAH BEHULAH</span><span class="number">'+str(i+1).zfill(2)+' / 04</span></div>'
 footer='<footer class="footer"><span>Elektroniker · Trading · AI · Evangelist · Politics</span><span class="gold">hephzibahbehulah.com</span></footer>'
 (OUT/f'scene-{i}.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Original profile film</title><style>'+filmcss+'</style><body><main class="inner">'+top+content+footer+'</main></body></html>')
(R/'media/profile-intro.vtt').write_text('''WEBVTT

00:00.000 --> 00:05.000
Isaac Oluwole Adigun. Engineering roots, digital horizons.

00:05.000 --> 00:10.000
An electrical foundation: Centerline Design, earlier internship experience and an HND.

00:10.000 --> 00:15.000
Four completed ReDI courses. Continuing independent learning and home-lab practice.

00:15.000 --> 00:20.000
A personal six-model loan-approval study, with recorded notebook output.
''')
print('Built public document sources and four original profile-film scenes')
