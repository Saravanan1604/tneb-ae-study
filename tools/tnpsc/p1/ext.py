import pypdf,sys,re
sys.path.insert(0,'/tmp/claude-0/s/113493049848/scratchpad/ot/Open-Tamil-1.1')
import warnings;warnings.filterwarnings('ignore')
from tamil.txt2unicode import libi2unicode
r=pypdf.PdfReader(sys.argv[1])
out=[]
for pi,p in enumerate(r.pages):
    parts=[];last_y=None
    def v(text,cm,tm,fd,fs):
        global last_y
        if not text: return
        fn=(fd or {}).get('/BaseFont','') if fd else ''
        y=round((tm[5]*cm[3]+cm[5]),0) if tm else None
        if 'TAM' in str(fn): text=libi2unicode(text)
        if last_y is not None and y is not None and abs(y-last_y)>3 and not text.startswith('\n'): parts.append('\n')
        parts.append(text); last_y=y
    last_y=None
    p.extract_text(visitor_text=v)
    out.append(''.join(parts))
open(sys.argv[2],'w').write('\n\f\n'.join(out))
