from pathlib import Path
from urllib.request import Request,urlopen
from html.parser import HTMLParser
from collections import Counter
import json,os
P=Path('assets')
user='Amal-Anojan'
def fetch(url):
 headers={'User-Agent':'Amal-profile-readme'}
 if 'api.github.com/' in url and os.getenv('GITHUB_TOKEN'): headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
 return urlopen(Request(url,headers=headers),timeout=30).read()
def text(x,y,s,size=16,c='#dce8ff'):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-family="monospace">{s}</text>'
def save(name,h,b):
 (P/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {h}"><rect x="1" y="1" width="878" height="{h-2}" rx="14" fill="#0c1324" stroke="#344663"/>{b}</svg>',encoding='utf8')
profile=json.loads(fetch('https://api.github.com/users/'+user))
repos=[]
for pg in range(1,2+profile['public_repos']//100):
 repos+=json.loads(fetch(f'https://api.github.com/users/{user}/repos?per_page=100&page={pg}'))
langs=Counter(r['language'] for r in repos if r['language'] and not r['fork'])
b=text(26,34,'LANGUAGE STACK',16,'#72d9cd')+text(26,62,'Primary language by public, non-fork repository',16)
for j,(lang,count) in enumerate(langs.most_common(5)):
 y=99+31*j
 b+=text(26,y,lang)+f'<rect x="240" y="{y-13}" width="520" height="10" rx="5" fill="#253048"/><rect x="240" y="{y-13}" width="{520*count/sum(langs.values()):.1f}" height="10" rx="5" fill="#85aaff"/>'+text(780,y,round(100*count/sum(langs.values())) .__str__()+'%')
save('languages.svg',100+31*min(5,len(langs)),b)
b=text(26,34,'PROFILE SIGNAL',16,'#72d9cd')
for j,(label,value) in enumerate([('Public repos',profile['public_repos']),('Stars received',sum(r['stargazers_count'] for r in repos if not r['fork'])),('Followers',profile['followers'])]):
 x=26+j*285;b+=text(x,80,value,32,'#9db9ff')+text(x,110,label)
save('signal.svg',135,b)
class Calendar(HTMLParser):
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if a.get('data-date') and a.get('data-level') is not None: days[a['data-date']]=int(a['data-level'])
days={}
Calendar().feed(fetch(f'https://github.com/users/{user}/contributions').decode())
if not days: raise RuntimeError('Calendar missing')
import datetime
dates=sorted(days)
first=datetime.date.fromisoformat(dates[0])
b=text(26,32,'CONTRIBUTION GALAXY',16,'#72d9cd')+text(26,63,'The trail behind my work',23)
shots=''
for d in dates:
 date=datetime.date.fromisoformat(d);row=(date.weekday()+1)%7;col=((date-first).days+(first.weekday()+1)%7)//7
 level=days[d];x=32+col*15;y=96+row*15
 b+=f'<circle cx="{x}" cy="{y}" r="{2+level*.8}" fill="{["#28304a","#505786","#7787cf","#a4b4ff","#80edd1"][level]}"><title>{d}</title></circle>'
b+=text(26,225,dates[0]+'  /  '+dates[-1],14,'#aabbd6')
save('galaxy.svg',245,b)
save('jet.svg',112,'<g fill="#294236">'+''.join(f'<rect x="{30+i*15}" y="{12+j*11}" width="9" height="7" rx="2" fill="{["#152c29","#224c3d","#348c5e","#67d582"][v]}"/>' for i,d in enumerate(dates[-53:]) for j in range(4) for v in [min(3,days[d]) if j==1 else 0])+'</g><g><animateTransform attributeName="transform" type="translate" values="40 85;810 85;40 85" dur="12s" repeatCount="indefinite"/><path d="M0 -15L10 7 2 3 0 10 -2 3 -10 7Z" fill="#90b8ff"/><path d="M-2 6L0 14 2 6" fill="#ffbd78"/><circle r="2" fill="#fff"><animate attributeName="cy" values="-18;-68" dur=".85s" repeatCount="indefinite"/></circle></g>')
