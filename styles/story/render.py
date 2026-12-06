"""Images originales calculées (aucun problème de droits)."""
import numpy as np, os
from PIL import Image, ImageFilter
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img');os.makedirs(O,exist_ok=True)
def norm(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def march(name,sdf,N=800,tilt=(0,0),base=(.78,.05,.09),hot=(1,.35,.3)):
    S=N*2;g=np.linspace(-1.25,1.25,S);x,y=np.meshgrid(g,-g)
    ax,ay=tilt
    Rx=np.array([[1,0,0],[0,np.cos(ax),-np.sin(ax)],[0,np.sin(ax),np.cos(ax)]]);Ry=np.array([[np.cos(ay),0,np.sin(ay)],[0,1,0],[-np.sin(ay),0,np.cos(ay)]]);R=Rx@Ry
    o=np.stack([x,y,np.full_like(x,3)],-1).reshape(-1,3)@R.T;d=np.array([0,0,-1.])@R.T
    t=np.zeros(len(o));hit=np.zeros(len(o),bool);alive=np.arange(len(o))
    for _ in range(90):
        dist=sdf(o[alive]+t[alive,None]*d)
        t[alive]+=dist;h=dist<1e-3;hit[alive[h]]=True;alive=alive[(~h)&(t[alive]<6)]
    p=o[hit]+t[hit,None]*d;e=1e-3
    n=norm(np.stack([sdf(p+np.eye(3)[i]*e)-sdf(p-np.eye(3)[i]*e) for i in range(3)],-1))@R
    v=np.array([0,0,1.])
    col=np.zeros((len(p),3))+np.array(base)*.09
    dif=np.clip(n@norm(np.array([-.6,.7,.55])),0,1);col+=dif[:,None]*np.array(base)
    r=2*(n@v)[:,None]*n-v
    for L,c,k in [((-.5,.7,.5),(1,.93,.9),60),((.9,-.1,.35),hot,14),((.1,-.9,.2),tuple(np.array(base)*.9),6),((-.2,.35,.9),(1,1,1),300)]:
        col+=np.clip(r@norm(np.array(L,float)),0,1)[:,None]**k*np.array(c)*(.9)
    col+=((1-np.clip(n@v,0,1))**3)[:,None]*np.array(hot)*.8
    img=np.zeros((S*S,4));img[hit,:3]=np.clip(col,0,1)**.9;img[hit,3]=1
    Image.fromarray((img.reshape(S,S,4)*255).astype('uint8')).resize((N,N),Image.LANCZOS).save(f'{O}/{name}.png')
def silk(name,W=2400,H=900,seed=3,base=(.82,.04,.09),hot=(1,.45,.4),light=False):
    r=np.random.default_rng(seed);x,y=np.meshgrid(np.linspace(0,8,W//2),np.linspace(0,3,H//2))
    img=np.zeros(x.shape+(3,))+(np.array([.95,.93,.92]) if light else np.array(base)*.045+.008)
    for i in range(7):
        c=.35+i*.38+.45*np.sin(x*r.uniform(.5,1.1)+r.uniform(0,6))+.2*np.sin(x*r.uniform(1.3,2.2)+r.uniform(0,6))
        w=.10+.12*(.5+.5*np.sin(x*r.uniform(.4,1)+i))
        q=(y-c)/w;a=np.exp(-q**4)
        shade=.12+.6*np.clip(np.sin(q*1.7+x*.9+i),0,1)**3
        colr=shade[...,None]*np.array(base)+(np.exp(-((q-.62)/.07)**2)*.5)[...,None]*np.array(hot)
        img=img*(1-a[...,None]*.93)+colr*a[...,None]*.93
    vig=np.clip(1.1-((y-1.5)/(30 if light else 2.3))**2,0,1)[...,None]
    Image.fromarray((np.clip(img*vig,0,1)*255).astype('uint8')).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1)).save(f'{O}/{name}.jpg',quality=88)
def torus(R,r):return lambda p:np.hypot(np.hypot(p[:,0],p[:,1])-R,p[:,2])-r
ball=lambda p:np.linalg.norm(p,axis=1)-1.1
def box(p):
    q=np.abs(p)-.52;return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-.14
def gem(p):return (np.abs(p*np.array([1.25,.9,1.25])).sum(1)-1.15)*.5
def capsule(p):
    q=p.copy();q[:,1]-=np.clip(q[:,1],-.55,.55);return np.linalg.norm(q,axis=1)-.42
def knot(p):return np.minimum(torus(.78,.13)(p),torus(.78,.13)(p[:,[2,0,1]]))
def beads(p):
    d=np.full(len(p),9.)
    for c,r in [((0,0,0),.55),((.68,.5,.1),.3),((-.7,.35,-.2),.24),((-.35,-.7,.2),.33),((.6,-.55,-.1),.18)]:d=np.minimum(d,np.linalg.norm(p-np.array(c),axis=1)-r)
    return d
TH={'rouge':((.78,.05,.09),(1,.35,.3),ball,(0,0)),'ambre':((.85,.38,.02),(1,.72,.2),box,(.6,.7)),
'violet':((.36,.12,.85),(.75,.45,1),gem,(.35,.6)),'bleu':((.03,.3,.82),(.25,.85,1),knot,(.5,.5)),
'vert':((.0,.55,.34),(.3,1,.65),capsule,(.2,.4)),'clair':((.86,.07,.11),(1,.4,.35),beads,(.2,.3)),'or':((.72,.52,.18),(1,.86,.5),torus(.88,.2),(.9,-.4))}
for k,(base,hot,sdf,tilt) in TH.items():
    march('obj_'+k,sdf,tilt=tilt,base=base,hot=hot)
    march('anneau_'+k,torus(.88,.17),tilt=(.95,.35),base=base,hot=hot)
    silk('soie_'+k,seed=len(k)+int(base[0]*10),base=base,hot=hot,light=k=='clair')
    g=np.linspace(-1,1,500);x,y=np.meshgrid(g,g);a=np.clip(1-np.hypot(x,y),0,1)**2.2*(.35 if k=='clair' else .7)
    Image.fromarray((np.dstack([np.full_like(a,base[0]),np.full_like(a,base[1]),np.full_like(a,base[2]),a])*255).astype('uint8')).save(f'{O}/lueur_{k}.png')
p=f'{O}/soie_clair.jpg';im=Image.open(p).convert('RGB')
Image.blend(Image.new('RGB',im.size,(246,242,240)),im,.16).save(p,quality=90)
# variantes d'objets, toutes dans le même rouge
for k,sdf,tilt in [('cube',box,(.6,.7)),('cristal',gem,(.35,.6)),('noeud',knot,(.5,.5)),('capsule',capsule,(.2,.4)),('billes',beads,(.2,.3))]:
    march('obj_'+k,sdf,tilt=tilt)
