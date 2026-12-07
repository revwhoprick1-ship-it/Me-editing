import sys,os,json,cv2,numpy as np,subprocess,multiprocessing as mp
os.chdir('/home/user/Me-editing'); sys.path.insert(0,'tools/textstyles'); import render_text as rt
from PIL import Image,ImageDraw,ImageFont
M={m['idx']:m for m in json.load(open('/tmp/neon16/refs/matches.json'))}
N=['yellow_shine','pink_italic','split_green_red','flag_tricolor','cyan_italic','white_yellow_accent','red_stroke_lime','aura_crimson_bevel','money_lime','checking_orange_type','ending_gold_sweep']
FPS=30; DUR=2.6; OW,OH=1080,1440
FONT=ImageFont.truetype('public/fonts/lemonmilk/LEMONMILK-Regular.otf',26) if os.path.exists('public/fonts/lemonmilk/LEMONMILK-Regular.otf') else ImageFont.truetype('public/fonts/lemonmilk/LEMONMILK-Bold.otf',26)
OUT='/tmp/claude-0/tx/mo/show'
def job(i):
    idx=i+1; name='deagzzz_'+N[i]; st=rt.load_style(name); src=None
    T0=[170,390,610,940,1160,1380,1820,2040,2150,2370,2590][i]
    cap=cv2.VideoCapture('footage/miami/miami1080.mp4'); sfps=cap.get(5); cap.set(0,T0*1000)
    BH=460; BW=1440; rc={'cx':720.0,'cy':BH/2}; yb=int(1920*0.42)-BH//2
    txt='*GAYLORD JORHO*' if idx>=8 else 'GAYLORD JORHO'
    nf=int(DUR*FPS); os.makedirs(f'{OUT}/{idx:02d}',exist_ok=True)
    for k in range(nf):
        t=k/FPS
        while cap.get(0) < (T0+t)*1000-1: ok,src=cap.read()
        c=src[:,555:1365]; fr=cv2.resize(c,(1440,1920),interpolation=cv2.INTER_CUBIC)
        pr,al=rt.render_frame_rgba(st,txt,BW,BH,t=t,dur=DUR,cx=rc['cx'],cy=rc['cy'],no_entry=False,ss=2,auto_fit=True)
        fr[yb:yb+BH]=rt.composite_over_bg(fr[yb:yb+BH].copy(),pr,al)
        z=1.0+0.04*k/nf; zw,zh=int(1440/z),int(1920/z); x0,yy=(1440-zw)//2,(1920-zh)//2
        o=cv2.resize(fr[yy:yy+zh,x0:x0+zw],(OW,OH),interpolation=cv2.INTER_AREA)
        im=Image.fromarray(o[:,:,::-1]); d=ImageDraw.Draw(im)
        lab=f"{idx:02d}  {N[i].replace('_',' ').upper()}"; d.text((32,OH-60),lab,font=FONT,fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
        im.save(f'{OUT}/{idx:02d}/{k:04d}.jpg',quality=95)
    return idx
if __name__=='__main__':
    with mp.Pool(4) as P:
        for r in P.imap_unordered(job,range(11)): print('style done',r,flush=True)
    lst=open(f'{OUT}/list.txt','w')
    for idx in range(1,12):
        for k in range(int(DUR*FPS)): lst.write(f"file '{OUT}/{idx:02d}/{k:04d}.jpg'\nduration {1/FPS}\n")
    lst.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-vf',f'fps={FPS},format=yuv420p','-c:v','libx264','-crf','16','-preset','medium','-movflags','+faststart','out/xs/deagzzz_text_styles_showcase.mp4'],check=True)
    print('VIDEO DONE',flush=True)
