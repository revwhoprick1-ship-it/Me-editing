import sys,subprocess,numpy as np,cv2,torch
D=sys.argv[1]; times=sys.argv[2:]; sys.argv=[sys.argv[0],D]
exec(open(D+'/cnn.py').read().split("\nif __name__==")[0])
net=Net(); net.load_state_dict(torch.load(D+'/cnn.pt')); net.eval()
def G(a):
    x,_=inp(a)
    with torch.no_grad(): return np.clip(net(torch.from_numpy(x)[None])[0].numpy().transpose(1,2,0),0,1)
def lab(t,l):
    for c,w in (((0,0,0),5),((255,255,255),2)): cv2.putText(t,l,(12,40),cv2.FONT_HERSHEY_DUPLEX,1.1,c,w)
    return t
sm=lambda x:cv2.resize((x[...,::-1]*255).astype(np.uint8),(480,480),interpolation=cv2.INTER_AREA)
rows=[]
for f in (P[3],P[20],P[31]):
    a=load(f); b=load(f[:-6]+'_b.png'); g=G(a)
    rows.append(np.hstack([lab(sm(a),'SOURCE'),lab(sm(b),'YOUR AE'),lab(sm(g),'MINE')]))
cv2.imwrite('out/xs/cc/CLEAR_AE_VS_MINE_v2.jpg',np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,92])
out=[]
for t in times:
    raw=subprocess.run(['ffmpeg','-v','error','-ss',t,'-i','footage/aspire/ep.mp4','-frames:v','1','-vf','crop=1080:1080:420:0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(1080,1080,3).astype(np.float32)/255; g=G(a)
    cv2.imwrite(f'out/xs/cc/clear/CLEAR2_{t}.jpg',(g[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
    out.append(np.hstack([lab(sm(a),'BEFORE'),lab(sm(g),'CLEAR')]))
cv2.imwrite('out/xs/cc/clear/CLEAR2_BEFORE_AFTER.jpg',np.vstack(out),[cv2.IMWRITE_JPEG_QUALITY,90])
