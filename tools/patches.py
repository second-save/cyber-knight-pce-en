import font,credits
BOLD=False
def put(rom,off,data,expect=None):
    if expect is not None: assert rom[off:off+len(expect)]==expect,(hex(off),rom[off:off+len(expect)].hex())
    rom[off:off+len(data)]=data
def apply(rom):
    # 1. no dakuten row handling: D012 -> clc; rts
    put(rom,0x3012,b'\x18\x60',b'\x93\x01')
    # 2. new ASCII font: stream 16:401f (107 tiles from char 0x10) re-encoded into free space of bank 17
    raw,_=font.unrle(rom,0x2c01f,107*8); raw=bytearray(raw)
    for ch in font.F:
        o=(ord(ch)-0x10)*8; raw[o:o+8]=font.glyph(ch,BOLD)
    s=font.rle(bytes(raw)); dst=0x2f697
    assert all(b==0xff for b in rom[dst:dst+len(s)])
    rom[dst:dst+len(s)]=s
    put(rom,0x2c001,bytes([(0x4000+dst-0x2c000)&0xff,(0x4000+dst-0x2c000)>>8]),b'\x1f\x40')
    # 3. name entry: all three pages = alphabet page; 6-letter names; no dakuten bytes
    put(rom,0xac1e,b'\x32\x32',b'\x36\x36'); put(rom,0xac22,b'\xad\xad',b'\xac\xac'); put(rom,0xac32,b'\x0a\x0a',b'\x0c\x0c')
    put(rom,0xac13,b'\x06',b'\x04'); put(rom,0xac16,b'\x06',b'\x04')      # row length / max length
    put(rom,0xaba9,b'\x05',b'\x06')                                        # 6th cursor column
    put(rom,0xa601,b'\xc0\x06',b'\xc0\x04')
    put(rom,0xa5f7,b'\xa9\x00\xea',b'\xb9\x80\x2f')
    put(rom,0xac11,b'\x14',b'\x15')   # name field x
    # 4. opening credits screens in English
    credits.build(rom,bytes(raw),dst+len(s))
    # 5. widen menu windows for English labels: id -> (new x or None, new w)
    for wid,(x,w) in {0x40:(None,8),0x43:(None,8),0x45:(None,8),0x47:(None,7),0x62:(None,6),0x41:(22,8),0x42:(22,8),0x46:(22,8),0x6c:(22,8),0x03:(None,6),0x05:(None,7)}.items():
        o=0x256a4+wid*7
        if x is not None: rom[o+3]=x
        rom[o+5]=w
    # 6. weapon/option/field info panel templates (RLE tilemaps, 28 cols x 8 rows) with English labels.
    # The three streams are read as one, so each keeps its exact byte length; runs stay under 64 (count bit 6 is special).
    B=' '*28; P='  Power:'.ljust(28)
    for off,size,row in ((0x2d709,0x45,'   Type:      Hnd:   Size:  '),(0x2d74e,0x45,'   Type:             Size:  '),(0x2d793,0x29,'   Type:'.ljust(28))):
        assert rom[off+size-1]==0 and len(row)==28
        import re
        tok=[]
        for part in (B+B,B+row[:20],row[20:]+B,P,B+B):
            for m in re.finditer(r' {3,}|(?:(?! {3}).)+',part):
                t=m.group()
                tok.append(('r',len(t)) if t.strip()=='' else ('l',t))
        need=size-1-sum(2 if k=='r' else 1+len(v) for k,v in tok)
        assert need>=0,(hex(off),need)
        while need>=2:                      # split the longest run: +2 bytes
            j=max((j for j,(k,v) in enumerate(tok) if k=='r'),key=lambda j:tok[j][1]); n=tok[j][1]; assert n>=2
            tok[j:j+1]=[('r',n//2),('r',n-n//2)]; need-=2
        if need:                            # move one blank from a run into the literal after it: +1 byte
            j=next(j for j,(k,v) in enumerate(tok) if k=='l' and j and tok[j-1][0]=='r' and tok[j-1][1]>1)
            tok[j-1]=('r',tok[j-1][1]-1); tok[j]=('l',' '+tok[j][1])
        out=b''.join(bytes([0x80|v,0x20]) if k=='r' else bytes([len(v)])+v.encode() for k,v in tok)+b'\x00'
        assert len(out)==size and font.unrle(out,0,224)[0]==(B+B+B+row+B+P+B+B).encode()
        rom[off:off+size]=out
    # 7. default hero names (picked at random when the name is left empty): 10 strings packed in 41 bytes
    names=['Tonkin','Pochi','Shin','Ryo','Ken','Jin','Akira','Yuki','Sho','Kanta']
    assert sum(map(len,names))==41 and rom[0xa64e:0xa650]==b'\x79\xa6'
    a=0xa650
    for i,n in enumerate(names):
        rom[0xa63a+2*i]=a&255; rom[0xa63b+2*i]=0xa6; rom[a:a+len(n)]=n.encode(); a+=len(n)
