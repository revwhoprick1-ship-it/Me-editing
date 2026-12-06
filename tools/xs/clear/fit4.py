import numpy as np,cv2,glob,sys,pickle
sys.path.insert(0,'tools/xs'); from fit_cc import feats
D=sys.argv[1]; P=sorted(glob.glob(D+'/pairs/*_a.png'))
mask=np.zeros((1080,1080),bool); mask[60:-60,60:-60]=True
BL=(4,12,40,120,300); SIG=(0.7,1.5,3,6)
def load(f): return cv2.imread(f)[...,::-1].astype(np.float32)/255
def X_of(a):
    H=a.shape[0]; s=H/1080; f=a.reshape(-1,3); cols=[feats(f)]
    Ly=a.mean(2)
    for sg in BL:
        g=cv2.GaussianBlur(a,(0,0),sg*s).reshape(-1,3); cols+= [g, g*f, (g.mean(1,keepdims=True)**2)]
    prev=Ly
    for sg in SIG:
        g=cv2.GaussianBlur(Ly,(0,0),sg*s); d=(prev-g).reshape(-1,1); cols+=[d, d*f]; prev=g
    yy,xx=np.mgrid[0:H,0:a.shape[1]]; r2=(((xx-a.shape[1]/2)/(a.shape[1]/2))**2+((yy-H/2)/(H/2))**2).reshape(-1,1).astype(np.float32)
    cols+=[r2,r2*f]
    return np.concatenate(cols,1).astype(np.float32)
if __name__=='__main__':
    XtX=0;XtY=0
    for f in P[0::2]:
        a=load(f); b=load(f[:-6]+'_b.png'); X=X_of(a)[mask.reshape(-1)][::3]; Y=b[mask][::3]
        XtX=XtX+X.T@X; XtY=XtY+X.T@Y
    W=np.linalg.solve(XtX+1e-3*np.eye(len(XtX)),XtY)
    for f in P[1::2][:6]:
        a=load(f); b=load(f[:-6]+'_b.png'); p=np.clip(X_of(a)@W,0,1).reshape(a.shape)
        print('err',round(np.abs(p-b)[mask].mean()*255,2))
    pickle.dump({'W':W},open(D+'/clear_model4.pkl','wb'))
