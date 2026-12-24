"""Formatter: expands {flow blocks} in EN strings into wrapped single-spaced lines."""
import re,os
from ck import NARGS
ROM=open('orig.pce','rb').read()
WIN=0x256a4
GROUP_DEFAULT={8:(28,2)}  # group -> (w, rows) when no window code precedes a block
NOUP={8}                  # groups whose window has no spare row above the first line (battle message box)
PLAYER_MAX=6; CREW_MAX=6; ENEMY_MAX=12
_names=None
def names():
    global _names
    if _names is None:
        _names={}
        p='script/g01.en.txt'
        cur=None
        for l in open(p):
            l=l.rstrip('\n')
            if l.startswith('@'): cur=int(l.split(':')[1])
            elif l.startswith('E '): _names[cur]=l[2:]
    return _names
def codewidth(code,args):
    if code==0x10:
        a=args[0]
        if a>=0x20:
            s=names().get(a,'')
            return PLAYER_MAX if '<13' in s else len(s)
        return CREW_MAX
    if code==0x0f: return ENEMY_MAX
    if code==0x18: return (args[2]&0x0f) or 3
    if code==0x14: return 12
    if code==0x13: return PLAYER_MAX
    if code==0x17: return 5
    return 0
TOK=re.compile(r'<([0-9a-f ]+)>|(\{)|(\})|([^<{}]+)')
def format_string(s,key,report,jp=None):
    g=int(key.split(':')[0])
    out=[]; w,rows=GROUP_DEFAULT.get(g,(26,None)); row=0 if g in NOUP else None
    UP='' if g in NOUP else '<0e ff>'  # row: current row index inside window (0 = top sub-row), None unknown
    inblk=False; words=[]; pend_space=False
    toks=[m for m in TOK.finditer(s)]
    i=0
    def pageend(j):
        # look ahead for the code that ends this page, to reuse when auto-splitting
        depth=0
        for m in toks[j:]:
            if m.group(1):
                c=int(m.group(1).split()[0],16)
                if c in(0x08,0x1c,0x04): return '<'+m.group(1)+'>'
                if c in(0x0c,0x1a,0x19,0x00): break
        return '<08>'
    while i<len(toks):
        m=toks[i]
        if m.group(2):   # {
            assert not inblk,key
            inblk=True; out.append(UP); col=0; line=[]; lines_used=0
            if row is not None and UP: row-=1
            blkstart=len(out); curline=[]; col=0
            def newline():
                nonlocal col,row
                out.append('<01>'); col=0
                if row is not None: row+=1
            def put(tokstr,width):
                nonlocal col,row
                if col+width>w and col>0:
                    # wrap
                    if rows is not None and row is not None and row+1>=rows:
                        out.append(pageend(i)+'<0c>'+UP); row=0; col=0
                    else: newline()
                if width>w: report.append('%s WIDE token %r (%d>%d)'%(key,tokstr,width,w))
                out.append(tokstr); col+=width
            pending=''   # zero-width codes / text glued to next word
        elif m.group(3): # }
            assert inblk,key
            inblk=False
        elif m.group(1):
            body=m.group(1); b=[int(x,16) for x in body.split()]; c=b[0]
            if inblk:
                if c in(1,2,3):
                    if rows is not None and row is not None and row+1>=rows:
                        out.append(pageend(i+1)+'<0c>'+UP); row=0; col=0
                    else: newline()
                else:
                    wd=codewidth(c,b[1:])
                    if wd: put('<'+body+'>',wd)
                    else: out.append('<'+body+'>')
            else:
                out.append('<'+body+'>')
                if c in(0x1a,0x19):
                    r=ROM[WIN+b[1]*7:WIN+b[1]*7+7]
                    w=r[5]; rows=r[6]*2; row=1
                elif c==0x0c: row=1 if rows is not None else None
                elif c in(2,3):
                    if row is not None: row+=2
                elif c==1:
                    if row is not None: row+=1
                elif c==0x0e and row is not None: row+=b[1]-256 if b[1]>127 else b[1]
                elif c==0x0b: row=None
        else:
            t=m.group(4)
            if not inblk: out.append(t)
            else:
                # split into words keeping spaces
                for part in re.findall(r' +|[^ ]+',t):
                    if part[0]==' ':
                        if col>0 and col+len(part)<w: out.append(part); col+=len(part)
                        elif col>0: pass   # space at wrap point dropped
                    else:
                        # glue: a word directly following a width code (e.g. name + ':') must not wrap alone
                        put(part,len(part))
        i+=1
    if rows is not None and row is not None and row>rows:
        report.append('%s OVERFLOW rows %d>%d'%(key,row,rows))
    res=''.join(out)
    # trailing-space cleanup before newlines
    res=re.sub(r' +(<01>)',r'\1',res)
    return res
