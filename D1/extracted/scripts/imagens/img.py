import numpy as np
from PIL import Image
import struct
def rgba(a):
    a=np.asarray(a).astype(np.uint32); o=np.empty(a.shape+(4,),'u1')
    for i in range(3): v=a>>(5*i)&31; o[...,i]=v<<3|v>>2
    o[...,3]=np.where(a==0,0,255); return o
def idx(a,bpp):
    a=np.asarray(a)
    if bpp==0: return np.stack([a&15,a>>4&15,a>>8&15,a>>12],-1).reshape(a.shape[0],-1)
    if bpp==1: return np.stack([a&255,a>>8],-1).reshape(a.shape[0],-1)
    return a
def save(arr,path): Image.fromarray(arr).save(path,compress_level=4)
