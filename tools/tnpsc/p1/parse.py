import re,json,sys
TA=re.compile(r'[஀-௿]')
JUNK=re.compile(r'^\s*(\d{1,3}|\[?Turn over|.*TAMIL ELIGIBILITY TEST.*|GENERAL STUDIES.*|APTITUDE.*|ABILITY TEST|503-.*|\f|[A-Z]{3,}/\d{2,4}.*|β|SPACE FOR ROUGH WORK.*|.*வரைவு வேலைக்கான இடம்.*)\s*$')
def parse(t,src):
    lines=[l.rstrip() for l in t.split('\n')]
    lines=[l for l in lines if l.strip() and not JUNK.match(l)]
    t='\n'.join(lines)
    Q={};exp=1;cur=None;buf=[]
    for l in t.split('\n'):
        m=re.match(r'\s*(\d{1,3})\.(\s|$)',l)
        if m and int(m[1])==exp:
            if cur: Q[cur]={'body':'\n'.join(buf)}
            cur=exp;exp+=1;buf=[l[m.end():]]
        elif cur: buf.append(l)
    if cur: Q[cur]={'body':'\n'.join(buf)}
    out=[]
    for n in sorted(Q):
        b=Q[n]['body']
        parts=re.split(r'\(([A-E])\)',b)
        stem=parts[0]; opts={}
        for k in range(1,len(parts)-1,2):
            opts.setdefault(parts[k],'')
            opts[parts[k]]+=' '+parts[k+1]
        def split(s):
            en=[];ta=[]
            for l in s.split('\n'):
                l=l.strip()
                if not l: continue
                (ta if TA.search(l) else en).append(l)
            return ' '.join(en).strip(), ' '.join(ta).strip()
        q_en,q_ta=split(stem)
        o={k:split(v) for k,v in opts.items() if k!='E'}
        out.append(dict(id=f'{src}.{n}',n=n,src=src,en=q_en,ta=q_ta,o={k:{'en':v[0],'ta':v[1]} for k,v in o.items()}))
    return out
if __name__=='__main__':
    allq=[]
    for p in sys.argv[1:]:
        f='f_'+p+'.txt'
        qs=parse(open(f).read(),p); allq+=qs
        miss=[n for n in range(1,201) if n not in {q['n'] for q in qs}]
        bad=[q['n'] for q in qs if len(q['o'])!=4]
        print(p,len(qs),'missing',miss[:20],'bad opts',bad[:20])
    json.dump(allq,open('digital.json','w'),ensure_ascii=False,indent=0)
