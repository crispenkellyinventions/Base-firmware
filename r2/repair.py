from pathlib import Path
import hashlib,sys
p=Path(sys.argv[1])
with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()=='e5cf698b569fd6b2e119ccbcd524726fb279aa789ca7d679532ead99591bc42a'
with p.open('r+b') as f:
 def readat(offset,n):
  f.seek(offset)
  return f.read(n)
 def readsetup():return readat(43438080,16384)+readat(50900992,1165)
 orig=readsetup()
 Path('setup_before.py').write_bytes(orig)
 Path('qrcodegen.py').write_bytes(readat(43397120,39337))
 new=Path('setup_after.py').read_bytes().ljust(len(orig),b' ')
 assert len(new)==len(orig)
 compile(new,'setup.py','exec')
 for pos,part in [(43438080,new[:16384]),(50900992,new[16384:])]:
  f.seek(pos);f.write(part)
 assert readsetup()==new
with p.open('rb') as f:print(hashlib.file_digest(f,'sha256').hexdigest())
