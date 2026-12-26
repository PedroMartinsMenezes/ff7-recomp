import struct,zlib
def u32(b,o=0): return struct.unpack_from('<I',b,o)[0]
def u16(b,o=0): return struct.unpack_from('<H',b,o)[0]
import ctypes,os
import caminhos
_L=ctypes.CDLL(caminhos.lib('lzs')).lzs;_L.restype=ctypes.c_long;_L.argtypes=[ctypes.c_char_p,ctypes.c_long,ctypes.c_char_p,ctypes.c_long]
def lzs(d,off=0,size=None):
    if size is None: size=u32(d,off);off+=4
    i=d[off:off+size];cap=len(i)*9+64;o=ctypes.create_string_buffer(cap);n=_L(i,len(i),o,cap)
    assert n>=0;return o.raw[:n]
def is_lzs(d):
    return len(d)>8 and 0<=len(d)-4-u32(d)<=2048 and u32(d)>0
def gz(d,off):
    o=zlib.decompressobj(31); r=o.decompress(d[off:]); return r,len(d)-len(o.unused_data)
def tims(d):
    """strict TIM scan -> list of (off,bpp,clut(list rows raw,w,h,x,y)|None,(x,y,w16,h),pixels,end)"""
    r=[];p=0
    while True:
        p=d.find(b'\x10\0\0\0',p)
        if p<0: return r
        t=parse_tim(d,p)
        if t: r.append(t);p=t[-1]
        else: p+=1
def parse_tim(d,p):
    if p+20>len(d): return
    f=u32(d,p+4)
    if f not in(0,1,2,3,8,9): return
    bpp=f&7;q=p+8;cl=None
    if f&8:
        L,x,y,w,h=struct.unpack_from('<IHHHH',d,q)
        if L!=12+w*h*2 or not w or not h or q+L>len(d) or x+w>1024 or y+h>512 or w not in(16,256,32,48,64,80,96,112,128,144,160,176,192,208,224,240,320,512): return
        cl=(d[q+12:q+L],w,h,x,y);q+=L
    if q+12>len(d): return
    L,x,y,w,h=struct.unpack_from('<IHHHH',d,q)
    if (L<12 or L-12-w*h*2 not in(0,2)) and q+12+w*h*2==len(d) and p==0: L=12+w*h*2  # fonte de WINDOW.BIN: campo de tamanho errado
    if L<12 or L-12-w*h*2 not in(0,2) or not w or not h or q+L>len(d) or x+w>1024 or (y+h>512 and h!=1024): return
    return (p,bpp,cl,(x,y,w,h),d[q+12:q+12+w*h*2],q+L)
