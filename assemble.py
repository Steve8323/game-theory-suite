"""Collect the checked sources, PDF editions and checksums without including unrelated files."""
from pathlib import Path as P
from hashlib import sha256
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import json,sys,shutil,subprocess,os,re
os.chdir(P(__file__).resolve().parent)
out=P(sys.argv[1]).resolve()
assets=out/'files'
papers=json.loads((out/'papers.json').read_text())
groups=json.loads(P('groups.json').read_text())
repo='https://github.com/Steve8323/'
hub='game-theory-suite'
base='https://stevehou.com/work/game-theory/2026-12-18'
downloads='https://stevehou.com/work/game-theory-files/2026-12-18'
repos=out/'repos'
index=repos/hub
assert len({t for _,_,ts in groups.values() for t in ts})==len(papers)
prefix='game-theory-2026-12-18/'
def h(p): return sha256(p.read_bytes()).hexdigest()
def copy(src,dest):
    assert not P(src).is_symlink()
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src,dest)
def save(p,content):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(content.strip()+'\n')
def tracked(path):
    return [p for p in sorted(path.rglob('*')) if p.is_file() and '.git' not in p.parts and p.name not in {'.DS_Store','SHA256SUMS'}]
def add(z,name,f):
    meta=ZipInfo(name,date_time=(2026,12,18,0,0,0))
    meta.external_attr=0o100644 << 16
    z.writestr(meta,f.read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=9)
def manifest(folder):
    save(folder/'SHA256SUMS',''.join(h(p)+'  '+p.relative_to(folder).as_posix()+'\n' for p in tracked(folder)))
def validate(f):
    if f.suffix=='.z':
        import zlib
        assert zlib.decompress(f.read_bytes())
        return
    if f.suffix=='.pdf':return
    assert f.suffix in {'.md','.txt','.c','.cpp','.py','.json','.log','.html','.js','.sh','.mjs','.cff','.sha256',''} and f.is_file() and not f.is_symlink(),f
def cff(name,title):
    save(repos/name/'CITATION.cff',f'''cff-version: 1.2.0
message: "Please cite the paper and the source revision used."
title: "{title}"
authors:
  - given-names: Steven
    family-names: Hou
date-released: 2026-12-18
version: "1.1"
repository-code: "{repo}{name}"
url: "{base}"
license:
  - MIT
  - CC-BY-4.0
''')
def note(x):
    return f'''### [{x["title"]}]({x["slug"]}/paper.md)

{x["summary"]}

[Web paper]({base}/{x["slug"]}) · [PDF]({x["slug"]}/paper.pdf) · [Source]({x["slug"]}/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd {x["slug"]} && {x["check"]})
```
'''
common="""## Status

These are AI-assisted research preprints with internal checks. Each paper identifies earlier work and states the scope of its contribution. Neither publication priority nor external peer review is claimed.

## Reproduction

Use Python 3.12 with assertions enabled. Some checks use a C11 or C++17 compiler with Clang or GCC extensions and Node.js 22 or later. Each paper gives its exact requirements. The commands given for each paper test the main certificates. Larger table rebuilds, optional solvers and independent comparisons are documented separately where applicable. Checks on sample inputs do not certify the infinite induction steps. Those require the proofs.

To check the files on macOS, run `shasum -a 256 -c SHA256SUMS` from this repository. On Linux use `sha256sum -c SHA256SUMS`.

## Reuse

See [LICENSE](LICENSE) for the MIT software license and CC BY 4.0 terms for the text and original data. Please cite the specific paper and revision you used."""
from pypdf import PdfWriter
book=PdfWriter()
for i,paper in enumerate(papers,1):
    book.append(str(assets/(paper['slug']+'.pdf')),outline_item=f"{i:02d}  {paper['title']}",import_outline=False)
book.add_metadata({"/Title":"Game Theory Suite","/Author":"Steven Hou","/Subject":"17 research preprints, December 18, 2026"})
book.page_mode="/UseOutlines"
book.write(assets/'collected-papers.pdf')
toc=[]
for i,x in enumerate(papers,1):
    k=x['slug']
    name=x['repo']
    d=repos/name/k
    assert k in groups[name][2]
    for f in [P(k)/'paper.md',*sorted((P(k)/'source').rglob('*'))]:
        if f.is_dir() or '__pycache__' in f.parts or f.name.startswith('.'):continue
        validate(f)
        copy(f,repos/name/f)
    copy(assets/(k+'.pdf'),d/'paper.pdf')
    save(d/'README.md',f'''# {x["game"]}

Steven Hou · December 18, 2026 · {x["evidence"]}

{x["summary"]}

[Paper](paper.md) · [PDF](paper.pdf) · [Website]({base}/{k}) · [Code and data](source/) · [Suite index]({repo}{hub})

Run the following from this directory. See the paper for dependencies, optional checks and any additional proof steps.

```sh
{x["check"].replace(" && "," &&" + chr(10))}
```

AI-assisted research preprint. Internal verification only. See the repository license for reuse.''')
    with ZipFile(assets/(k+'.zip'),'w') as z:
        add(z,k+'/LICENSE',P('LICENSE'))
        for f in tracked(d):add(z,k+'/'+str(f.relative_to(d)),f)
    toc.append(f'{i}. **[{x["title"]}]({base}/{k})** · [PDF]({downloads}/{k}.pdf) · [Source]({repo}{name}/tree/main/{k})\n\n   {x["summary"]}')
for name,(title,desc,keys) in groups.items():
    selected=[p for p in papers if p['repo']==name]
    assert {p['slug'] for p in selected}==set(keys)
    copy('LICENSE',repos/name/'LICENSE')
    cff(name,title)
    save(repos/name/'README.md',f'''# {title}

{desc}

Steven Hou · December 18, 2026 · [Game Theory Suite]({base}) · [All repositories]({repo}{hub}) · [Research process]({repo}{hub}/blob/main/method.md)

'''+'\n'.join(note(x) for x in selected)+'\n'+common)
    manifest(repos/name)
for file in ('method.md','LICENSE','lineup.json','groups.json','assemble.py','render.py','collect.py','typeset/print.mjs','typeset/package.json','typeset/package-lock.json'):
    copy(file,index/file)
copy(assets/'collected-papers.pdf',index/'collected-papers.pdf')
cff(hub,'Game Theory Suite')
sources='\n'.join('- ['+title+']('+repo+name+') — '+desc for name,(title,desc,_) in groups.items())
save(index/'README.md',f'''# Game Theory Suite

Steven Hou · December 18, 2026

[Read the collection]({base}) · [Collected PDF](collected-papers.pdf) · [Download all sources]({downloads}/game-theory-suite.zip) · [Methods and limits](method.md)

**{len(papers)} papers in {len(groups)} topic repositories · v1.1** Start with Building Nim. On an odd number L ≥ 5 of empty stacks, the first player wins exactly when the token supply T is even and T ≥ L + 5. For a hands-on example, try to defeat the [6×6 Hex pairing strategy]({downloads}/hex/source/play.html) or [explore the six-dot game]({downloads}/sim/source/patterns/explore.html). The unrestricted Wythoff conjecture and efficient winning play on all square Hex boards remain open here.

## Papers in reading order

'''+'\n\n'.join(toc)+f'''

## Research repositories

{sources}

## Recreate this edition

The ZIP includes all eight topic directories alongside this index. If you cloned just the index, clone the eight repositories listed in [groups.json](groups.json) beside it. Use each project's version 1.1 or match its source files against [the source manifest](SOURCES.sha256). Run the following from the index in a fresh checkout with Python 3.12, Pandoc 3, Node 24, Chrome and pypdf 7.4.1 installed. Set CHROME_PATH to your browser executable outside macOS. Printing uses local fonts, so PDF bytes can vary by system.

```sh
python3 collect.py
npm ci --prefix typeset --ignore-scripts
python3 render.py build
node typeset/print.mjs build
python3 assemble.py build
```

The collection step creates the seventeen article directories from checked local sources. It never fetches or executes their code. The render step creates article HTML, source views and the table of contents. The final steps produce the print editions and archives. Research checks run separately using each project’s README.

'''+common.replace('Commands above','The commands in each topic repository'))
save(index/'SOURCES.sha256',''.join(h(f)+'  '+str(f.relative_to(repos))+'\n' for name in groups for f in tracked(repos/name) if f.suffix!='.pdf'))
manifest(index)
with ZipFile(assets/(hub+'.zip'),'w') as z:
    for name in [hub,*groups]:
        d=repos/name
        for f in [*tracked(d),d/'SHA256SUMS']:
            validate(f)
            add(z,prefix+str(f.relative_to(repos)),f)
save(assets/'SHA256SUMS.txt',''.join(h(f)+'  '+f.name+'\n' for f in sorted(assets.iterdir()) if f.suffix in {'.pdf','.zip'}))
print(len(papers),'papers,',len(groups),'topic repositories,',sum(x['pages'] for x in papers),'pages')
