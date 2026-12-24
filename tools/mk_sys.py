#!/usr/bin/env python3
"""Generate script/gNN.en.txt for the hand-translated system groups from sys_tr.py overrides (others copy J)."""
import re,sys
from sys_tr import TR
def read(p):
    res={};cur=None
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('@'): cur=l[1:];res[cur]=''
        elif l[:2]=='J ': res[cur]=l[2:]
    return res
for g in sorted(TR):
    jp=read('script/g%02d.jp.txt'%g); out=[]; miss=[]
    for k,j in jp.items():
        n=int(k.split(':')[1])
        if n in TR[g]: e=TR[g][n]
        else:
            e=j
            if re.search(r'[ｦ-ﾟ]',j): miss.append(n); continue   # not text: leave to the original bytes
        out.append('@%s\nE %s\n'%(k,e))
    open('script/g%02d.en.txt'%g,'w').write(''.join(out))
    print('g%02d: %d overrides, still Japanese: %s'%(g,len(TR[g]),miss))
