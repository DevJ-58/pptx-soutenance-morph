"""Objets 3D verts calculés pour fond blanc (images originales)."""
import numpy as np,os
from PIL import Image,ImageFilter
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img');os.makedirs(O,exist_ok=True)
norm=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
def march(name,sdf,tilt=(0,0,0),N=800,base=(.02,.60,.28),hot=(.75,1,.22),step=1.0):
    S=N*2;g=np.linspace(-1.25,1.25,S);x,y=np.meshgrid(g,-g);ax,ay,az=tilt
    Rx=np.array([[1,0,0],[0,np.cos(ax),-np.sin(ax)],[0,np.sin(ax),np.cos(ax)]]);Ry=np.array([[np.cos(ay),0,np.sin(ay)],[0,1,0],[-np.sin(ay),0,np.cos(ay)]]);Rz=np.array([[np.cos(az),-np.sin(az),0],[np.sin(az),np.cos(az),0],[0,0,1]])
    R=Rz@Rx@Ry;o=np.stack([x,y,np.full_like(x,3)],-1).reshape(-1,3)@R;d=np.array([0,0,-1.])@R
    t=np.zeros(len(o));hit=np.zeros(len(o),bool);al=np.arange(len(o))
    for _ in range(int(110/step)):
        q=sdf(o[al]+t[al,None]*d);t[al]+=q*step;h=q<1.5e-3;hit[al[h]]=True;al=al[(~h)&(t[al]<6)]
        if not len(al):break
    p=o[hit]+t[hit,None]*d;e=1e-3
    n=norm(np.stack([sdf(p+np.eye(3)[i]*e)-sdf(p-np.eye(3)[i]*e) for i in range(3)],-1))@R.T
    base=np.array(base);col=np.zeros((len(p),3))+base*.38
    col+=np.clip(n@norm(np.array([-.55,.75,.5])),0,1)[:,None]*base*.85
    r=2*n[:,2:3]*n-np.array([0,0,1.])
    for L,c,k in [((-.5,.7,.5),(1,1,.95),50),((.9,-.1,.35),hot,8),((.1,-.9,.25),hot,4),((-.2,.35,.9),(1,1,1),260)]:
        col+=np.clip(r@norm(np.array(L,float)),0,1)[:,None]**k*np.array(c)*.62
    col+=((1-np.clip(n[:,2],0,1))**2.5)[:,None]*np.array(hot)*.45
    img=np.zeros((S*S,4));img[hit,:3]=np.clip(col,0,1);img[hit,3]=1
    Image.fromarray((img.reshape(S,S,4)*255).astype('uint8'),'RGBA').resize((N,N),Image.LANCZOS).save(f'{O}/{name}.png')
def leaf(p):
    x,y,z=p[:,0],p[:,1],p[:,2];t=np.clip(y/1.12,-1,1)
    w=.62*(1-t*t)*(1-.18*t)
    zz=z-.42*x*x-.22*y*y+.18+.07*np.exp(-(x/.035)**2)-.014*np.sin((y-np.abs(x)*.9)*19)*np.clip(np.abs(x)*5,0,1)
    return np.maximum(np.maximum(np.abs(x)-w,np.abs(y)-1.12),np.abs(zz)-.035)*.55
ball=lambda p:np.linalg.norm(p,axis=1)-1.1
torus=lambda R,r:(lambda p:np.hypot(np.hypot(p[:,0],p[:,1])-R,p[:,2])-r)
def drop(p):
    q=p+np.array([0,.3,0]);a=np.linalg.norm(q,axis=1)-.7
    h=np.clip((q[:,1])/1.35,0,1);b=np.linalg.norm(q-np.outer(h*1.35,[0,1,0]),axis=1)-.7*(1-h)
    return np.minimum(a,b)*.8
def pebbles(p):
    d=np.full(len(p),9.)
    for c,r in [((-.25,-.15,0),.55),((.6,.45,.1),.34),((-.75,.62,-.1),.2),((.55,-.65,0),.26),((.05,.82,-.2),.13)]:d=np.minimum(d,np.linalg.norm(p-np.array(c),axis=1)-r)
    return d
march('feuille',leaf,(.5,-.35,-.6),step=.7)
march('feuille2',leaf,(-.35,.6,.75),base=(.25,.72,.08),hot=(.95,1,.35),step=.7)
march('goutte',drop,(0,0,-.15),step=.8)
march('anneau',torus(.9,.14),(.95,.35,0))
march('sphere',ball)
march('galets',pebbles,(.2,.3,0))
g=np.linspace(-1,1,500);x,y=np.meshgrid(g,g);a=np.clip(1-np.hypot(x,y),0,1)**2*.38
Image.fromarray((np.dstack([np.full_like(a,.25),np.full_like(a,.85),np.full_like(a,.3),a])*255).astype('uint8'),'RGBA').save(f'{O}/halo.png')
def champ(name,seed):
    """photo de substitution : sillons vus de dessus"""
    r=np.random.default_rng(seed);x,y=np.meshgrid(np.linspace(0,1,900),np.linspace(0,1,700))
    v=.5+.5*np.sin((x*np.cos(seed)+y*np.sin(seed)+.04*np.sin(y*9+seed))*90)
    n=np.asarray(Image.fromarray((r.random((70,90))*255).astype('uint8')).resize((900,700),Image.BICUBIC))/255
    c=np.array([.03,.22,.11])+(v**2)[...,None]*np.array([.2,.55,.12])+(n-.5)[...,None]*.18
    Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(f'{O}/{name}.jpg',quality=88)
for i in (1,2,3):champ(f'champ{i}',i)
