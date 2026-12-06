import numpy as np
from PIL import Image
from scipy import ndimage as nd
def threshold_otsu(v):
    import numpy as np
    h,e=np.histogram(v,256);c=(e[:-1]+e[1:])/2;w=np.cumsum(h);m=np.cumsum(h*c);mt=m[-1];wt=w[-1]
    sb=(mt*w-m*wt)**2/(w*(wt-w)+1e-9);return c[np.argmax(sb)]
im=np.asarray(Image.open('/home/user/Oladoyin/lumiere_candidates_histo/arctic_haemolysis2020/Image1_Fig2_FrontMicrobiol2020.jpg').convert('RGB')).astype(float)
H,W,_=im.shape
yy,xx=np.mgrid[:H,:W]
R,G,B=im[...,0],im[...,1],im[...,2]
plates={'A':(1121,413),'B':(434,1171),'C':(1771,1171)}
for k,(cx,cy) in plates.items():
    d=np.hypot(xx-cx,yy-cy); disk=d<0.80*415
    if k=='A': feat=-(R+G+B)   # growth darker
    elif k=='B': feat=G/(R+1)    # growth yellower
    else: feat=-(R+G+B)
    t=threshold_otsu(feat[disk]); grow=disk&(feat>t)
    grow=nd.binary_opening(grow,iterations=2)
    dist=nd.distance_transform_edt(~grow)
    def st(m,name):
        p=im[m]; print(f"  {name:22s} n={m.sum():7d} RGB={p.mean(0).round(0)} G/R={ (p[:,1]/p[:,0]).mean():.3f} sum={p.sum(1).mean():.0f}")
    print(k, 'growth frac %.2f'%(grow[disk].mean()))
    st(grow,'growth')
    st(disk&(dist>=3)&(dist<8),'margin 3-8 px')
    st(disk&(dist>=8)&(dist<15),'margin 8-15 px')
    st(disk&(dist>=30),'agar >=30 px away')
    rim=(d>0.86*415)&(d<0.93*415); st(rim,'rim band')
