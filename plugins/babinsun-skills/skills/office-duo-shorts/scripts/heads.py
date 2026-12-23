"""Cut the two heads out of the character sheets. usage: python3 heads.py sharma_sheet.png chhotu_sheet.png"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
A=Path(__file__).resolve().parent.parent/'assets'; K=4
def art(path,box):
    g=Image.open(path).convert('L').crop(box); g=g.resize((g.width*K,g.height*K),Image.LANCZOS)
    return g.point(lambda v:0 if v<80 else 255 if v>190 else int((v-80)*255/110))
def cut(g):
    m=g.point(lambda v:255 if v>200 else 0); w,h=g.size
    for p in [(1,1),(w-2,1),(1,h-2),(w-2,h-2),(w//2,1),(1,h//2),(w-2,h//2)]:
        if m.getpixel(p)==255: ImageDraw.floodfill(m,p,128)
    r=g.convert('RGBA'); r.putalpha(m.point(lambda v:0 if v==128 else 255)); return r
def keep(img,shapes):
    m=Image.new('L',img.size,0); d=ImageDraw.Draw(m)
    for kind,box in shapes: getattr(d,kind)([v*K for v in box],fill=255)
    img.putalpha(ImageChops.multiply(img.getchannel('A'),m)); return img.crop(img.getbbox())
keep(cut(art(sys.argv[1],(40,15,290,315))),[('ellipse',(13,30,205,218)),('rectangle',(48,0,152,60))]).save(A/'head_sharma.png')
keep(cut(art(sys.argv[2],(30,30,310,725))),[('rectangle',(0,0,280,228))]).save(A/'head_chhotu.png')
