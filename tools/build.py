#!/usr/bin/env python3
"""Build translated ROM: script/gNN.jp.txt (+ script/gNN.en.txt overrides) -> cyberknight_en.pce"""
import re,sys,os,glob
from ck import *
from fmt import format_string
d=load()
TBL_BANK=0x2939; TBL_OFF=0x295a
rom=bytearray(d)+bytearray(b'\xff'*0x80000)
def enc(s):
    out=bytearray(); i=0
    while i<len(s):
        c=s[i]
        if c=='<':
            j=s.index('>',i); body=s[i+1:j]
            out+=bytes(int(x,16) for x in body.split())
            if body[:2]=='15': out.append(0)
            if body[:2]=='1d': out.insert(len(out)-len(body.split())+1,len(body.split())-1)
            i=j+1;continue
        b=c.encode('cp932')
        assert len(b)==1,(c,s)
        out+=b;i+=1
    return bytes(out)
def readfile(p):
    res={};cur=None
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('@'): cur=l[1:];res[cur]={}
        elif l[:2] in('J ','E ') : res[cur][l[0]]=l[2:]
        elif l in('J','E'): res[cur][l]=''
    return res
report=[]
nbank=0x40
for p in sorted(glob.glob('script/g*.jp.txt')):
    g=int(re.search(r'g(\d+)',p).group(1))
    jp=readfile(p)
    enp=p.replace('.jp.','.en.')
    en=readfile(enp) if os.path.exists(enp) else {}
    blob=bytearray()
    for n in range(len(jp)):
        k='%d:%d'%(g,n)
        if k in en and 'E' in en[k] and (en[k]['E']!='' or jp[k]['J']==''):
            s=format_string(en[k]['E'],k,report,jp[k]['J'])
        else:
            s=jp[k]['J']
            if s and en: report.append('%s UNTRANSLATED'%k)
        blob+=enc(s)+b'\0'
    assert len(blob)<=0x4000-3,(g,len(blob))
    base=nbank*0x2000
    rom[base]=nbank; rom[base+1]=3; rom[base+2]=0x40
    rom[base+3:base+3+len(blob)]=blob
    rom[TBL_BANK+g]=nbank; rom[TBL_OFF+g]=1
    print('group %2d -> bank %02x, %5d bytes'%(g,nbank,len(blob)))
    nbank+=2
import patches
patches.apply(rom)
open('cyberknight_en.pce','wb').write(rom)
open('build_report.txt','w').write('\n'.join(report)+'\n')
print(len(report),'report lines')
