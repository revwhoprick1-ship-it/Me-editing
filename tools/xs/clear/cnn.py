import numpy as np,cv2,glob,sys,pickle,torch,torch.nn as nn,time
torch.set_num_threads(4)
D=sys.argv[1]; sys.argv=[sys.argv[0],D]
exec(open(D+'/fit4.py').read().split("if __name__")[0])
W4=pickle.load(open(D+'/clear_model4.pkl','rb'))['W']
BLC=(6,20,60,180)
def inp(a):
    H,Wd=a.shape[:2]; s=H/1080
    p=np.clip(X_of(a)@W4,0,1).reshape(a.shape)
    ch=[a,p]+[cv2.GaussianBlur(a,(0,0),sg*s) for sg in BLC]
    yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32); ch.append(np.stack([yy/H-.5,xx/Wd-.5],2))
    return np.concatenate(ch,2).transpose(2,0,1).astype(np.float32),p
class Net(nn.Module):
    def __init__(s,ci=20,c=32):
        super().__init__()
        s.f=nn.Sequential(nn.Conv2d(ci,c,3,padding=1),nn.GELU(),nn.Conv2d(c,c,3,padding=2,dilation=2),nn.GELU(),
            nn.Conv2d(c,c,3,padding=4,dilation=4),nn.GELU(),nn.Conv2d(c,c,3,padding=8,dilation=8),nn.GELU(),nn.Conv2d(c,c,3,padding=1),nn.GELU(),nn.Conv2d(c,3,1))
    def forward(s,x): return x[:,3:6]+0.3*s.f(x)
if __name__=='__main__':
    tr=P[0::2]; te=P[1::2]
    def prep(L):
        out=[]
        for f in L:
            a=load(f); b=load(f[:-6]+'_b.png'); x,_=inp(a); out.append((torch.from_numpy(x),torch.from_numpy(b.transpose(2,0,1).copy())))
        return out
    TR=prep(tr); TE=prep(te[::4]); print('prepped',flush=True)
    net=Net(); opt=torch.optim.Adam(net.parameters(),2e-3); t0=time.time(); it=0
    while time.time()-t0<1500:
        xs=[];ys=[]
        for _ in range(8):
            x,y=TR[np.random.randint(len(TR))]; i,j=np.random.randint(60,1080-60-160,2)
            xs.append(x[:,i:i+160,j:j+160]); ys.append(y[:,i:i+160,j:j+160])
        x=torch.stack(xs);y=torch.stack(ys); l=(net(x)-y)[:,:,20:-20,20:-20].abs().mean()
        opt.zero_grad(); l.backward(); opt.step(); it+=1
        if it==1200:
            for g in opt.param_groups: g['lr']=7e-4
        if it%200==0:
            with torch.no_grad():
                e=[(net(x[None])[0]-y)[:,60:-60,60:-60].abs().mean().item()*255 for x,y in TE]
            print(it,round(l.item()*255,2),'val',np.round(e,2),flush=True)
            torch.save(net.state_dict(),D+'/cnn.pt')
    torch.save(net.state_dict(),D+'/cnn.pt')
