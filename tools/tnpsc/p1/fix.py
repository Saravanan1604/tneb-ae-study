import re
B={'μ':'ர','|':'ந','^':'சீ'}
def fix(t):
    T=r'(?<=[஀-௿\s(‘“\'"])'  # context: legacy only appears in Tamil
    # prefix vowel + base (+ õ)
    def pre(m):
        v,b,a=m[1],B[m[2]],m[3]
        if v=='ö': return b+('ொ' if a else 'ெ')
        if v=='÷': return b+('ோ' if a else 'ே')
        return b+'ை'
    t=re.sub(r'([ö÷ø])([μ|])(õ?)',pre,t)
    t=re.sub(r'([μ|])õ',lambda m:B[m[1]]+'ா',t)
    t=re.sub(r'(?<=[஀-௿])\[|\[(?=[஀-௿])','ங்',t)
    t=re.sub(r'(?<=[஀-௿ ])[μ|](?=[஀-௿ ]|$)',lambda m:B[m[0]],t,flags=re.M)
    t=re.sub(r'[μ|](?=[஀-௿])',lambda m:B[m[0]],t)
    t=re.sub(r'(?<=[஀-௿])[μ|]',lambda m:B[m[0]],t)
    t=re.sub(r'\^(?=[஀-௿μ])|(?<=\s)\^(?=ர்)','சீ',t)
    t=re.sub(r'\^(?=[஀-௿])','சீ',t)
    t=t.replace('×','றூ')
    C='[க-ஹ]'
    t=re.sub(r'ø ?('+C+')',r'\1ை',t)
    t=re.sub(r'ö ?('+C+')(ா?)',lambda m:m[1]+('ொ' if m[2] else 'ெ'),t)
    t=re.sub(r'÷ ?('+C+')(ா?)',lambda m:m[1]+('ோ' if m[2] else 'ே'),t)
    t=t.replace('õ','ா')
    return t
if __name__=='__main__':
    import sys,collections
    for p in sys.argv[1:]:
        t=fix(open(f't_{p}.txt').read()); open(f'f_{p}.txt','w').write(t)
    c=collections.Counter()
    for p in sys.argv[1:]:
        t=open(f'f_{p}.txt').read()
        for m in re.finditer(r'[஀-௿]([μ\[|\]^öø÷õ×]+)|([μ\[|\]^öø÷õ×]+)[஀-௿]',t): c[m[0]]+=1
    print(c.most_common(30))
