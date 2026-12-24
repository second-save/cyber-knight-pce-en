"""Opening credits (two kanji tile screens) redrawn in English with the double-height game font."""
import font
def build(rom, fontraw, free):
    """free = file offset of free space in bank 17 for the two tilemaps; returns end offset"""
    def g(ch): return fontraw[(ord(ch)-0x10)*8:(ord(ch)-0x10)*8+8]
    def screen(lines, ntiles):
        # lines: (row, col, first tile, text). Each line keeps its own tile range (the fade-in works per range).
        tiles=bytearray(ntiles*8); bat=bytearray(32*30)
        for row,col,base,text in lines:
            seen={}
            for i,ch in enumerate(text):
                if ch==' ': continue
                if ch not in seen:
                    t=base+2*len(seen); seen[ch]=t; gl=g(ch)
                    tall=bytes(b for b in gl for _ in (0,1))
                    tiles[t*8:t*8+16]=tall
                bat[row*32+col+i]=seen[ch]; bat[(row+1)*32+col+i]=seen[ch]+1
        return bytes(tiles), font.rle(bytes(bat))+b'\x00'
    s1=[(12,6,0x10,'@ Group SNE'),(17,6,0x40,'@ TONKIN HOUSE')]
    s2=[(8,2,0x10,'Supervisor   Hitoshi Yasuda'),(12,2,0x30,'Game Design  Ryo Mizuno'),
        (16,2,0x50,'Scenario     Hiroshi Yamamoto'),(20,2,0x70,'Mecha Design Kunio Ohgawara')]
    for lines,nt,toff,tmax,ptr in ((s1,100,0x4b805,0x18f,0x2d60c),(s2,152,0x4b994,0x338,0x2d614)):
        tiles,m=screen(lines,nt)
        st=font.rle(tiles); assert len(st)<=tmax,(len(st),tmax)
        rom[toff:toff+len(st)]=st
        assert all(b==0xff for b in rom[free:free+len(m)]) and free+len(m)<=0x30000
        rom[free:free+len(m)]=m
        a=0x6000+free-0x2e000; rom[ptr]=a&255; rom[ptr+1]=a>>8
        free+=len(m)
    return free
