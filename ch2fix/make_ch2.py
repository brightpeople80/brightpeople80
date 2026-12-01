from PIL import Image, ImageDraw, ImageFont
import numpy as np, glob
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs=sorted(glob.glob('blk/*.png'))
def arr(p): return np.asarray(Image.open(p).convert('RGB')).astype(float)
plate=arr(fs[20]); full=arr(fs[100])
def draw_text(img,txt,size,cx=None,left=None,top=0,fill=(0,0,0),track=0,stroke=0,scol=(0,0,0)):
    d=ImageDraw.Draw(img); f=ImageFont.truetype(F,size)
    ws=[f.getbbox(c)[2]-f.getbbox(c)[0] if c!=' ' else f.getlength(' ') for c in txt]
    adv=[f.getlength(c) for c in txt]; total=sum(adv)+track*(len(txt)-1)
    x=(cx-total/2) if cx is not None else left
    oy=f.getbbox('H')[1]
    for c,a in zip(txt,adv):
        d.text((x,top-oy),c,font=f,fill=fill,stroke_width=stroke,stroke_fill=scol); x+=a+track
def clear_rows(a,x0,x1,y0,y1,sx=None):
    t=np.linspace(0,1,x1-x0)[:,None]
    for y in range(y0,y1):
        L=a[y,x0-3:x0].mean(0);R=a[y,x1:x1+3].mean(0);a[y,x0:x1]=L*(1-t)+R*t
# 'on' sub card with new text
on=full.copy(); clear_rows(on,150,920,1150,1205)
onim=Image.fromarray(on.astype(np.uint8)); draw_text(onim,'USE A STOPPING RULE',42,cx=534,top=1160,fill=(252,253,255),track=1.1)
on=np.asarray(onim).astype(float)
SUB=(slice(1100,1215),slice(85,985))
den=np.abs(full[1105:1150,120:200]-plate[1105:1150,120:200]).mean()
LAB=(slice(388,470),slice(0,340))
for k,i in enumerate(range(3,108)):
    a=arr(fs[i])
    # title card text
    clear_rows(a,330,750,742,774); clear_rows(a,130,950,846,996)
    # sub card
    al=min(1,np.abs(a[1105:1150,120:200]-plate[1105:1150,120:200]).mean()/den)
    a[SUB]=plate[SUB]*(1-al)+on[SUB]*al
    # label
    lab=a[LAB]; dl=np.abs(lab-plate[LAB]).mean()
    goldish=((lab[:,:,0]>190)&(lab[:,:,2]<110)).sum()>300
    a[LAB]=plate[LAB]
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    draw_text(im,'CHAPTER 2',26,cx=540,top=748,fill=(18,29,52))
    draw_text(im,'WHY PLANNING FEELS',53,cx=540,top=854,fill=(14,30,54),track=1)
    draw_text(im,'LIKE PROGRESS',56,cx=540,top=942,fill=(243,184,23),track=1,stroke=2,scol=(21,18,33))
    if dl>3:
        if goldish: draw_text(im,'PREPARATION',38,left=29,top=413,fill=(232,180,60),stroke=2,scol=(60,40,30))
        else: draw_text(im,'EVIDENCE',38,left=29,top=415,fill=(236,224,216),stroke=2,scol=(60,40,30))
    im.save(f'out/{k:03d}.png')
print('done',k+1)
