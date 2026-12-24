"""ips.py ORIGINAL PATCHED OUT.ips: write an IPS patch and check that it applies back"""
import sys
o=open(sys.argv[1],'rb').read(); n=open(sys.argv[2],'rb').read()
same=lambda k:k<len(o) and o[k]==n[k]
out=bytearray(b'PATCH'); i=0
while i<len(n):
    if same(i): i+=1; continue
    j=i
    while j<len(n) and j-i<0xffff and not all(same(k) for k in range(j,min(j+8,len(n)))): j+=1
    assert i!=0x454f46   # an offset that spells "EOF" would end the patch early
    out+=i.to_bytes(3,'big')+(j-i).to_bytes(2,'big')+n[i:j]; i=j
out+=b'EOF'
r=bytearray(o); p=5
while p+3<len(out):
    off=int.from_bytes(out[p:p+3],'big'); ln=int.from_bytes(out[p+3:p+5],'big'); p+=5
    r+=b'\0'*max(0,off+ln-len(r)); r[off:off+ln]=out[p:p+ln]; p+=ln
assert bytes(r)==n
open(sys.argv[3],'wb').write(out); print(sys.argv[3],len(out),'bytes, applies cleanly')
