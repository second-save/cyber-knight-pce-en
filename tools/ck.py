# shared helpers for Cyber Knight text
ROM='orig.pce'
NARGS={0x03:0,0x02:0,0x01:0,0x00:0,0x09:1,0x13:2,0x14:2,0x10:1,0x0f:0,0x0b:2,0x0d:1,0x0e:1,0x16:2,0x18:3,0x17:0,0x05:1,0x06:1,0x0c:0,0x08:0,0x1c:1,0x07:1,0x04:1,0x1e:1,0x11:1,0x19:1,0x1a:1,0x1b:1}
def load(p=ROM): return bytearray(open(p,'rb').read())
def ch(c):
    if 0xa1<=c<=0xdf: return bytes([c]).decode('cp932')
    if 0x20<=c<0x7f and c not in (0x3c,0x3e,0x5c): return chr(c)
    if c==0x5c: return '\\'
    return '<%02x>'%c
def parse(d,o,end=None):
    """parse one string at file offset o; returns (text, nextoff, calls) ; stops after 00 terminator (not in raw mode)"""
    out='';calls=[]
    while True:
        if end is not None and o>=end: return out+'<EOF>',o,calls
        c=d[o];o+=1
        if c>=0x20: out+=ch(c);continue
        if c==0x15: # raw until 00
            out+='<15>'
            while d[o]!=0: out+='<%02x>'%d[o];o+=1
            out+='<00>';o+=1;continue
        if c==0x1d:
            n=d[o];out+='<1d><%02x>'%n;o+=1
            for i in range(n): out+='<%02x>'%d[o];o+=1   # heuristic, see skip code: lda ($30); tay; add
            continue
        if c==0:
            return out,o,calls
        n=NARGS.get(c)
        if n is None: out+='<%02x?>'%c;continue
        a=d[o:o+n];o+=n
        out+='<%02x'%c+''.join(' %02x'%x for x in a)+'>'
        if c in(0x13,0x14,0x16): calls.append((c,a[0]|a[1]<<8 if c!=0x14 else None,a))
