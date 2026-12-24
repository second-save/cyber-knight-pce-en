#!/usr/bin/env python3
"""Validate script/gNN.en.txt against gNN.jp.txt.  usage: check.py NN [NN...]"""
import re,sys,os
OK=set(' !"\'()*+,-./:?=%&#0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz')
def read(p):
    res={};cur=None
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('@'): cur=l[1:];res[cur]={}
        elif l[:2] in('J ','E '): res[cur][l[0]]=l[2:]
        elif l in('J','E'): res[cur][l]=''
    return res
def codes(s,keep1d=False):
    r=[]
    for m in re.finditer(r'<([0-9a-f ]+)>',s):
        c=m.group(1)
        if c[:2] in('01','02','03','0e','0d','09','0b'): continue   # layout codes may legitimately change
        if c[:2]=='1d': continue
        r.append(c)
    return r
bad=0
for g in sys.argv[1:]:
    g=int(g); jp=read('script/g%02d.jp.txt'%g); p='script/g%02d.en.txt'%g
    if not os.path.exists(p): print(p,'missing'); bad+=1; continue
    en=read(p); n=0
    for k,v in jp.items():
        j=v['J']
        if j=='' : continue
        if k not in en or 'E' not in en[k]: print(k,'MISSING'); bad+=1; continue
        e=en[k]['E']; n+=1
        if codes(j)!=codes(e): print(k,'CODES DIFFER\n   J:',codes(j),'\n   E:',codes(e)); bad+=1
        txt=re.sub(r'<[^>]*>','',e).replace('{','').replace('}','')
        badc=set(txt)-OK
        if badc: print(k,'BAD CHARS',badc); bad+=1
        if e.count('{')!=e.count('}') or re.search(r'\{[^}]*\{',e): print(k,'BRACES'); bad+=1
        if re.search(r'<(?![0-9a-f]{2}( [0-9a-f]{2})*>)',e): print(k,'MALFORMED CODE'); bad+=1
    print('group %d: %d entries checked'%(g,n))
print('PROBLEMS:',bad)
