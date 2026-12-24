#!/usr/bin/env python3
# usage: d.py fileoff(hex) base(hex) len(dec) [rom]  -> compact disassembly
import sys,subprocess,re
off,base,n=sys.argv[1:4]; rom=sys.argv[4] if len(sys.argv)>4 else 'orig.pce'
o=subprocess.run(['unidasm','-arch','h6280','-basepc','0x'+base,'-skip','0x'+off,'-count',n,rom],capture_output=True,text=True).stdout
for l in o.splitlines():
    m=re.match(r'0?([0-9a-f]{4}): ((?:[0-9a-f]{2} )+) *(.*)',l)
    print(m.group(1),m.group(3)) if m else print(l)
