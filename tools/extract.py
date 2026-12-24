#!/usr/bin/env python3
"""Extract all text groups to script/gNN.jp.txt (calls to in-bank substrings inlined)."""
from ck import *
d=load()
TB=list(d[0x2939:0x2939+33]); TO=list(d[0x295a:0x295a+33])
def tokens(d,o,depth=0):
    """yield tokens for one string at file offset o (bank base inferred), inlining 13-calls into $4000-$7FFF."""
    base=(o>>13)&~1 if False else None
    out=[]
    bank=o>>13
    pairbase=(bank&~1)*0x2000 if bank!=0x15 and bank!=0x14 else 0x28000
    pairbase=(bank - (bank&1))*0x2000
    while True:
        c=d[o];o+=1
        if c>=0x20: out.append(ch(c));continue
        if c==0x15:
            s='<15'
            while d[o]!=0: s+=' %02x'%d[o];o+=1
            o+=1; out.append(s+'>');continue
        if c==0x1d:
            n=d[o];o+=1
            out.append('<1d'+''.join(' %02x'%x for x in d[o:o+n])+'>');o+=n;continue
        if c==0: return out,o
        n=NARGS.get(c)
        if n is None: out.append('<%02x!>'%c);continue
        a=d[o:o+n];o+=n
        if c==0x13:
            t=a[0]|a[1]<<8
            if 0x4000<=t<0x8000 and depth<4:
                sub,_=tokens(d,pairbase+t-0x4000,depth+1)
                out+=sub;continue
        out.append('<%02x'%c+''.join(' %02x'%x for x in a)+'>')
def groups():
    res={}
    for g in range(33):
        if not TB[g]: continue
        base=TB[g]*0x2000
        p=d[base+TO[g]]|d[base+TO[g]+1]<<8
        # section end = next larger pointer in header or known end
        res[g]=(base,p)
    return res
if __name__=='__main__':
    G=groups()
    ends={}
    for g,(base,p) in G.items():
        cands=[q for h,(b2,q) in G.items() if b2==base and q>p]
        ends[g]=min(cands) if cands else (0x6a15 if g==16 else 0x8000)
    tot=0
    for g,(base,p) in sorted(G.items()):
        o=base+p-0x4000; end=base+ends[g]-0x4000; n=0
        f=open('script/g%02d.jp.txt'%g,'w')
        while o<end:
            t,o=tokens(d,o); s=''.join(t)
            f.write('@%d:%d\nJ %s\n'%(g,n,s)); n+=1
        f.close(); tot+=n
        print('group %2d bank %02x @%04x-%04x %4d strings'%(g,TB[g],p,ends[g],n))
    print(tot)
