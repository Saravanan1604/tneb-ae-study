import subprocess,re,sys,os,html
from PIL import Image
def words(pdf):
    x=subprocess.run(['pdftotext','-bbox',pdf,'-'],capture_output=True,text=True).stdout
    pages=[];cur=None
    for l in x.split('\n'):
        m=re.match(r'\s*<page width="([\d.]+)" height="([\d.]+)"',l)
        if m: cur=dict(w=float(m[1]),h=float(m[2]),ws=[]);pages.append(cur);continue
        m=re.match(r'\s*<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*)</word>',l)
        if m and cur is not None: cur['ws'].append((float(m[1]),float(m[2]),float(m[3]),float(m[4]),html.unescape(m[5])))
    return pages
def locate(pages):
    """question number -> (page index, y) of its 'NNN.' label, in sequence"""
    loc={};exp=1
    for pi,p in enumerate(pages):
        for (x0,y0,x1,y1,t) in sorted(p['ws'],key=lambda w:(w[1],w[0])):
            if t==f'{exp}.' and x0<p['w']*0.2: loc[exp]=(pi,y0);exp+=1
    return loc
def crop(pdf,n,out,dpi=150):
    pages=words(pdf);loc=locate(pages)
    pi,y=loc[n];p=pages[pi]
    if n+1 in loc and loc[n+1][0]==pi: y2=loc[n+1][1]-4
    else:
        ys=[w[3] for w in p['ws'] if w[1]>y and not re.match(r'^(\d+|\[Turn|over|TAMIL|ELIGIBILITY|TEST|&|GENERAL|STUDIES|APTITUDE|MENTAL|ABILITY|503-.*)$',w[4])]
        y2=max(ys)+4 if ys else p['h']-40
    s=dpi/72
    subprocess.run(['pdftoppm','-f',str(pi+1),'-l',str(pi+1),'-r',str(dpi),'-png','-singlefile',pdf,'/tmp/claude-0/s/113493049848/scratchpad/p1/_pg'],check=True)
    im=Image.open('/tmp/claude-0/s/113493049848/scratchpad/p1/_pg.png')
    im.crop((int(30*s),int((y-6)*s),int((p['w']-30)*s),int(y2*s))).save(out)
if __name__=='__main__':
    pdf=sys.argv[1]
    for n in sys.argv[2:]: crop(pdf,int(n),f'cq/{os.path.basename(pdf)[:-4]}-{n}.png')
