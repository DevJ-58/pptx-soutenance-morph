"""Usage : python build.py video.mp4  (découpe, habillage et PowerPoint)."""
import os,sys,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','scripts'));sys.path.insert(0,H)
from PIL import Image,ImageFilter,ImageDraw
from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import PP_ALIGN as AL
from pptx.oxml.ns import qn
from lxml import etree
from morph import appliquer
from anim import timing
V=sys.argv[1];I=os.path.join(H,'img');K=os.path.join(H,'clips');os.makedirs(I,exist_ok=True);os.makedirs(K,exist_ok=True)
IVORY,CHAR,TERRA,STONE=(243,238,231),(27,25,23),(181,86,43),(116,106,97)
hx=lambda c:C(*c)
def ff(*a):subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def frame(t):
    p=os.path.join(I,f'f{int(t*100)}.png')
    if not os.path.exists(p):ff('-ss',str(t),'-i',V,'-frames:v','1',p)
    return Image.open(p).convert('RGB')
def clip(n,a,b):
    p=os.path.join(K,f'{n}.mp4');ff('-ss',f'{a+.04:.2f}','-i',V,'-t',f'{b-a-.1:.2f}','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-movflags','+faststart',p)
    poster=os.path.join(I,f'poster_{n}.png');ff('-i',p,'-frames:v','1',poster);return p,poster,int((b-a-.1)*1000)
def backdrop(n,t,night):
    im=frame(t);w,h=im.size;c=int(w*9/16);im=im.crop((0,(h-c)//2,w,(h+c)//2)).resize((640,360)).filter(ImageFilter.GaussianBlur(18))
    im=Image.blend(im,Image.new('RGB',im.size,CHAR if night else IVORY),.80 if night else .84).resize((1280,720))
    p=os.path.join(I,f'bg_{n}.jpg');im.save(p,quality=90);return p
def detail(n,t,cx,cy,r):
    im=frame(t);w,h=im.size;R=r*w
    p=os.path.join(I,f'd_{n}.jpg');im.crop((int(cx*w-R),int(cy*h-R),int(cx*w+R),int(cy*h+R))).resize((500,500),Image.LANCZOS).save(p,quality=93);return p
def ring3d():
    """Anneau suspendu, repris du luminaire du salon (image calculée)."""
    S_=1400;a=np.zeros((S_,S_,4));g=np.linspace(-1.2,1.2,S_);x,y=np.meshgrid(g,g)
    def band(dy,ry):
        d=np.hypot(x,(y-dy)/ry);return d
    ry=.36
    out=np.clip((1.02-band(.06,ry))*220,0,1)*np.clip((band(.06,ry*.93)-.86)*220,0,1)
    light=np.clip(1-np.abs(np.hypot(x,(y-.085)/ry)-.935)/.05,0,1)
    top=np.clip((1.02-band(-.015,ry))*220,0,1)*np.clip((band(-.015,ry*.93)-.86)*220,0,1)
    def over(m,col):
        m=m[...,None];col=np.zeros((S_,S_,3))+np.array(col)/255 if np.ndim(col)==1 else col
        na=m+a[...,3:]*(1-m);a[...,:3]=np.where(na>0,(col*m+a[...,:3]*a[...,3:]*(1-m))/np.maximum(na,1e-6),0);a[...,3:]=na
    glow=Image.fromarray((light*255).astype('uint8')).filter(ImageFilter.GaussianBlur(28))
    over(np.asarray(glow)/255*.9,(255,196,128));over(out,(22,20,19));over(light**.6,(255,236,205))
    sheen=(.12+.2*np.clip(np.sin(x*3.4+1),0,1)**6)[...,None]*np.ones(3)
    over(top,sheen)
    p=os.path.join(I,'anneau.png');Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).resize((900,900),Image.LANCZOS).save(p);return p
RING=ring3d()
u=lambda v:Emu(int(v*9525))
prs=Presentation();prs.slide_width,prs.slide_height=u(1280),u(720)
def rect(s,name,b,col,kind=S.ROUNDED_RECTANGLE,a=1):
    x,y,w,h=b;sh=s.shapes.add_shape(kind,u(x),u(y),u(w),u(h));sh.name='!!'+name;sh.shadow.inherit=False;sh.line.fill.background()
    if kind==S.ROUNDED_RECTANGLE:sh.adjustments[0]=min(.5,9/max(1,min(w,h)))
    sh.fill.solid();sh.fill.fore_color.rgb=hx(col)
    if a<1:etree.SubElement(sh._element.spPr.find(qn('a:solidFill'))[0],qn('a:alpha')).set('val',str(int(a*1e5)))
    return sh
def pic(s,name,f,b):
    x,y,w,h=b;p=s.shapes.add_picture(f,u(x),u(y),u(w),u(h));p.name=name;return p
def text(s,t,b,size,col,serif=False,al=AL.LEFT,name=None,italic=False):
    x,y,w,h=b;tb=s.shapes.add_textbox(u(x),u(y),u(w),u(h))
    if name:tb.name='!!'+name
    f=tb.text_frame;f.word_wrap=True;f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
    for i,l in enumerate(t.split('\n')):
        p=f.paragraphs[0] if i==0 else f.add_paragraph();p.alignment=al;p.line_spacing=.92 if serif and size>40 else 1.15
        r=p.add_run();r.text=l;r.font.size=Pt(size);r.font.color.rgb=hx(col);r.font.name='Instrument Serif' if serif else 'Archivo';r.font.italic=italic
    return tb
ROOMS=['SÉJOUR','REPAS','CUISINE','NUIT','EAU']
def page(n,seg,side,night,ringbox,room=None):
    """Une diapo = un extrait. Fond tiré de l'image, vidéo en lecture automatique, anneau signature."""
    a,b=seg;path,poster,ms=clip(n,a,b)
    s=prs.slides.add_slide(prs.slide_layouts[6])
    class P:pass
    t=P();t.s=s;t.night=night;t.fg=IVORY if night else CHAR;t.sub=(205,195,185) if night else STONE;t.anim=[];t.ms=ms
    pic(s,'!!fond',backdrop(n,(a+b)/2,night),(0,0,1280,720))
    t.x=90 if side=='R' else 560
    vx={'R':820,'L':80,'C':455}[side]
    rect(s,'socle',(vx+(34 if side!='L' else -34),58,371,640),TERRA)
    m=s.shapes.add_movie(path,u(vx),u(30),u(371),u(660),poster_frame_image=poster,mime_type='video/mp4');m.name='!!video';t.movie=m.shape_id
    t.ring=pic(s,'!!anneau',RING,ringbox).shape_id
    if room is not None:
        for i,r in enumerate(ROOMS):
            x=t.x+i*112
            rect(s,f'rail{i}',(x,672,100 ,3 if i!=room else 6),TERRA if i==room else t.sub,S.RECTANGLE,1 if i==room else .45)
            text(s,r,(x,646,100,20),10,t.fg if i==room else t.sub,name=f'railtxt{i}')
    return t
def head(t,kicker,title,line):
    k=text(t.s,kicker,(t.x,76,560,22),12,TERRA);h=text(t.s,title,(t.x,104,600,190),66,t.fg,True);l=text(t.s,line,(t.x,298,540,70),17,t.sub)
    t.anim+=[(0,k,'fade',200),(0,h,'wipe',350),(0,l,'rise',900)]
def points(t,items,medal=None):
    for i,v in enumerate(items):
        y=392+i*62
        bar=rect(t.s,f'puce{i}',(t.x,y+4,5,30),TERRA,S.RECTANGLE)
        tx=text(t.s,v,(t.x+24,y+4,360,40),21,t.fg,True)
        t.anim+=[(i+1,tx,'wipe',0)]
    if medal:
        mx=t.x+440
        rect(t.s,'cercle',(mx-9,396,188,188),TERRA,S.OVAL)
        p=pic(t.s,'!!loupe',medal[0],(mx,405,170,170));p.auto_shape_type=S.OVAL
        c=text(t.s,medal[1],(mx-10,596,190,40),13,t.sub,al=AL.CENTER,italic=True)
        t.anim+=[(len(items),p,'fade',300),(len(items),c,'fade',500)]
def done(t,float_ring=True):
    groups={}
    for g,sh,e,d in t.anim:
        kind='pic' if sh.shape_type==13 else 'text'
        groups.setdefault(g,[]).append((sh.shape_id,kind,e,d))
    t.meta=(t.s,[groups.get(0,[])]+[groups[g] for g in sorted(groups) if g],t.ring if float_ring else None,(t.movie,t.ms))
    ALL.append(t.meta)
ALL=[]
# ---- découpe : bornes = changements de plan détectés dans la vidéo ----
t=page('01',(0,2.43),'R',False,(420,-260,520,520))
a=[text(t.s,'VISITE EN IMAGES',(90,150,500,24),13,TERRA),text(t.s,'Entrer,\net se sentir\nchez soi.',(90,190,700,330),84,CHAR,True),text(t.s,'[Nom du bien]  ·  [Quartier, ville]',(90,545,600,34),18,STONE)]
t.anim=[(0,a[0],'fade',300),(0,a[1],'wipe',500),(0,a[2],'rise',1300)];done(t)
t=page('02',(2.43,6.03),'L',False,(920,-190,480,480),0)
head(t,'LE SÉJOUR','Un cercle\nde lumière.','La suspension circulaire dessine le centre de la pièce.')
points(t,['Corniches éclairées','Canapé aux lignes courbes','Touches de terre cuite'],(detail('lampe',1.2,.40,.24,.27),'La suspension'));done(t)
t=page('03',(6.03,9.37),'R',False,(520,-250,460,460),0)
head(t,'UN SEUL VOLUME','Tout se\nrépond.','Le salon, le coin repas et la cuisine se répondent du regard.')
points(t,['Meuble télé suspendu','Grands rideaux','Tapis ton sable']);done(t)
t=page('04',(9.37,12.1),'L',False,(940,-230,420,420),0)
head(t,'LES DÉTAILS','La matière,\nde près.','Un plateau veiné, un miroir sombre, une console au piètement doré.')
points(t,['Table basse effet marbre','Miroir rond','Console bois et métal'],(detail('miroir',11.4,.47,.28,.24),'Le miroir'));done(t)
t=page('05',(12.1,13.37),'R',False,(470,-290,430,430),1)
head(t,'LE COIN REPAS','La table\nest prête.','Près de la baie, à la lumière filtrée par les voilages.')
points(t,['Plateau en bois','Assises enveloppantes','Tableau graphique']);done(t)
t=page('06',(13.37,14.97),'L',False,(930,-220,470,470),2)
head(t,'LA CUISINE','Compacte,\néquipée.','Une implantation en angle, entre bois et gris.')
points(t,['Four encastré','Plaque de cuisson','Évier noir'],(detail('evier',14.2,.70,.67,.22),'Le coin évier'));done(t)
# passage côté nuit : changement de lumière
t=page('07',(14.97,18.03),'C',True,(190,-520,900,900))
a=[text(t.s,'Côté',(60,250,370,120),96,IVORY,True,AL.RIGHT),text(t.s,'nuit.',(870,350,370,120),96,TERRA,True,italic=True)]
t.anim=[(0,a[0],'wipe',500),(0,a[1],'wipe',1100)];done(t)
t=page('08',(18.03,21.33),'R',True,(480,-270,430,430),3)
head(t,'CHAMBRE AUX FLEURS','Le calme\nen rose.','Un grand tableau floral veille sur le lit.')
points(t,['Tête de lit habillée','Suspension filaire','Chevet en bois'],(detail('fleurs',19.0,.38,.34,.2),'Le tableau'));done(t)
t=page('09',(21.33,24.33),'L',True,(940,-230,420,420),3)
head(t,'MÊME CHAMBRE','Une touche\nde vert.','La grande plante répond au bois de l’armoire.')
points(t,['Armoire ton bois','Rideaux jusqu’au sol','Voilages clairs']);done(t)
t=page('10',(24.33,30.33),'R',True,(470,-260,470,470),3)
head(t,'CHAMBRE AU PAYSAGE','Des tons\nde dune.','Tableau panoramique, tête de lit capitonnée, lumière chaude.')
points(t,['Coussins assortis','Chevet éclairé','Porte et rangement bois'],(detail('dune',25.3,.54,.22,.24),'Le panorama'));done(t)
t=page('11',(30.33,31.83),'L',False,(940,-230,450,450),4)
head(t,'LA SALLE D’EAU','Net et\nminéral.','Des tons sable et des lignes simples.')
points(t,['Douche vitrée','WC suspendu','Meuble vasque']);done(t)
# récapitulatif en images
s=prs.slides.add_slide(prs.slide_layouts[6]);pic(s,'!!fond',backdrop('12',8.6,False),(0,0,1280,720))
a=[(0,text(s,'La visite, en un regard.',(70,56,1100,90),56,CHAR,True),'wipe',100)]
for i,(tm,n) in enumerate([(8.6,'Séjour'),(12.7,'Repas'),(14.2,'Cuisine'),(19.0,'Chambre rose'),(25.3,'Chambre dune'),(31.1,'Salle d’eau')]):
    im=frame(tm);w,h=im.size;c=int(w*1.25);p=os.path.join(I,f'v{i}.jpg');im.crop((0,int(h*.46-c/2),w,int(h*.46+c/2))).save(p,quality=92)
    x=70+(i%6)*192;y=180+(i%2)*40
    q=pic(s,f'vignette{i}',p,(x,y,180,225*1.0));lb=text(s,n,(x,y+240,180,30),19,CHAR,True)
    a+=[(0,q,'up',300+i*220),(0,lb,'fade',500+i*220)]
rg=pic(s,'!!anneau',RING,(490,420,300,300));ALL.append((s,[[(sh.shape_id,'pic' if sh.shape_type==13 else 'text',e,d) for g,sh,e,d in a]],rg.shape_id,None))
t=page('13',(6.03,9.37),'R',True,(430,-250,480,480))
a=[text(t.s,'Et si vous\nveniez la voir ?',(90,170,700,230),66,IVORY,True),text(t.s,'Surface : [à compléter]\nPrix : [à compléter]\nAdresse : [à compléter]',(90,420,600,120),20,IVORY),text(t.s,'Visite sur rendez-vous  ·  [Téléphone / WhatsApp]',(90,575,640,34),18,TERRA)]
t.anim=[(0,a[0],'wipe',300),(1,a[1],'rise',0),(2,a[2],'fade',0)];done(t)
appliquer(prs)
for s,groups,fl,video in ALL:timing(s,groups,None,fl,video)
out=os.path.join(H,'Visite maison.pptx');prs.save(out);print(len(prs.slides))
