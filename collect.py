"""Gather topic manuscript files from sibling directories after verifying the recorded hashes."""
from hashlib import sha256
from pathlib import Path
import os,shutil
os.chdir(Path(__file__).resolve().parent)
files=[]
for line in Path('SOURCES.sha256').read_text().splitlines():
    expected,name=line.split('  ',1)
    p=Path(name)
    if p.is_absolute() or '..' in p.parts: raise SystemExit('Bad file name')
    f=Path('..')/p
    if sha256(f.read_bytes()).hexdigest()!=expected:raise SystemExit('Source mismatch for '+name)
    if len(p.parts)>=3 and (p.parts[2]=='source' or p.parts[2]=='paper.md'):
        to=Path(*p.parts[1:])
        if to.exists() and to.read_bytes()!=f.read_bytes():raise SystemExit('Local changes in '+str(to))
        files.append((f,to))
for f,to in files:
    to.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(f,to)
print('Verified and collected',len(files),'files')
