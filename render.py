"""Render a checked local edition of the manuscripts. Requires Pandoc 3 and Python 3.11+."""
from pathlib import Path as P
from html import escape,unescape
from subprocess import run
import json,re,sys,os,shutil,hashlib
root=P(__file__).resolve().parent
os.chdir(root)
out=P(sys.argv[1]).resolve()
base='/work/game-theory/2026-12-18'
static='/work/game-theory-files/2026-12-18'
host='https://stevehou.com'
out.mkdir(exist_ok=True,parents=True)
assets=out/'files'
assets.mkdir(exist_ok=True)
def render(s):
    return run(['pandoc','--from=gfm+tex_math_dollars-raw_html','--to=html5','--mathml','--wrap=none'],input=s,encoding='utf8',stdout=-1,check=True).stdout
def htmlref(p):
    rel=p.resolve().relative_to(root)
    a=str(rel)
    if p.suffix not in {'.html','.z'}: a+='.html'
    return a
def linked(s,f):
    def replace(m):
        path=unescape(m[1])
        if path.startswith(('https://','http://','#')):return m[0]
        path,_,fragment=path.partition('#')
        p=(f.parent/path).resolve()
        if p.is_dir():p=p/'README.md'
        if not p.is_file():raise ValueError((f,path))
        link=base+'/'+p.parent.name if p.name=='paper.md' else static+'/'+htmlref(p)
        return 'href="'+escape(link+('#'+fragment if fragment else ''))+'"'
    doc=re.sub(r'href="([^"]+)"',replace,render(s))
    if re.search(r'<(?:script|iframe|object|embed|form|img)\b|\son\w+=|javascript:',doc,re.I):raise ValueError(f)
    return doc
def pages(s):
    anchors=[]
    def title(m):
        k='part-'+str(len(anchors)+1)
        label=unescape(re.sub('<[^>]*>','',m[1]))
        anchors.append(dict(id=k,label=label))
        return '<h2 id="'+k+'">'+m[1]+'</h2>'
    return re.sub('<h2[^>]*>(.*?)</h2>',title,s),anchors
def source_view(k,p):
    target=assets/htmlref(p)
    target.parent.mkdir(parents=True,exist_ok=True)
    if p.suffix in {'.html','.z'}:shutil.copyfile(p,target);return
    name=escape(str(p.relative_to(k)))
    body=linked(p.read_text(),p) if p.suffix=='.md' else '<pre><code>'+escape(p.read_text())+'</code></pre>'
    target.write_text(f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{name} · Game Theory Suite</title>
<style>body{{max-width:62rem;margin:36px auto;padding:0 20px 64px;background:#fffbf7;color:#281e27;font:17px/1.6 Georgia,serif;overflow-wrap:anywhere}}pre,code{{font:14px/1.6 ui-monospace,monospace;white-space:pre-wrap;overflow-wrap:anywhere}}a{{color:#a33b19}}nav{{font:14px/1.65 system-ui;border-bottom:1px solid #d4cbc4;padding-bottom:1rem;margin-bottom:2rem}}table{{border-collapse:collapse;display:block;overflow-x:auto}}td,th{{border-bottom:1px solid #d4cbc4;padding:.3rem .65rem;text-align:left}}@media(prefers-color-scheme:dark){{body{{background:#19141e;color:#fff3eb}}a{{color:#ff926c}}}}</style><nav><a href="{base}/{k}">← Paper</a> &nbsp;·&nbsp; <a href="{static}/{k}.zip">Download source</a> &nbsp;·&nbsp; {name}</nav>{body}</html>''')
groups=json.loads(P('groups.json').read_text())
repos={k:repo for repo,(_,_,members) in groups.items() for k in members}
papers=[]
for k,game,heading,summary,evidence,check in json.loads(P('lineup.json').read_text()):
    p=P(k)/'paper.md'
    if not p.is_file():
        if os.environ.get('PARTIAL'):continue
        raise ValueError(k)
    title,md=p.read_text().split('\n',1)
    assert title.startswith('# ')
    for f in sorted((P(k)/'source').rglob('*')):
        if f.is_file() and '__pycache__' not in str(f) and not f.name.startswith('.'):source_view(k,f)
    doc,toc=pages(linked(md,p))
    papers.append(dict(slug=k,repo=repos[k],title=title[2:],game=game,heading=heading,summary=summary,evidence=evidence,check=check,html=doc,toc=toc))
(out/'papers.json').write_text(json.dumps(papers,indent=2,ensure_ascii=False)+'\n')
(out/'method.json').write_text(json.dumps(render(P('method.md').read_text().split('\n',1)[1]),ensure_ascii=False)+'\n')
print('Rendered',len(papers),'articles and',len(list(assets.rglob('*.html'))),'support files')
