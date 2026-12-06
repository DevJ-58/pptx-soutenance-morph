import os,sys
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','scripts'));sys.path.insert(0,H)
from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import PP_ALIGN as AL,MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE as CT,XL_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree
from anim import timing
W,G,D,L,MIST,GREY=[C.from_string(h) for h in ('FFFFFF','0A9D52','06331D','B8F23C','EEF8F0','4F6357')]
u=lambda v:Emu(int(v*9525))
prs=Presentation();prs.slide_width,prs.slide_height=u(1280),u(720)
PAGES=[]
class Pg:
    def __init__(s,trans='morph'):
        s.s=prs.slides.add_slide(prs.slide_layouts[6]);s.n=len(prs.slides);s.an=[];s.life=[None,None];PAGES.append((s,trans))
        s.s.background.fill.solid();s.s.background.fill.fore_color.rgb=W
    def _a(s,sh,an,kind):
        if an:s.an.append((an[0],sh.shape_id,kind,an[1],an[2]))
        return sh
    def sh(s,b,col,kind=S.ROUNDED_RECTANGLE,name=None,an=None,rot=0,adj=(),line=None):
        x,y,w,h=b;q=s.s.shapes.add_shape(kind,u(x),u(y),u(w),u(h));q.shadow.inherit=False;q.rotation=rot
        if name:q.name='!!'+name
        if col is None:q.fill.background()
        else:q.fill.solid();q.fill.fore_color.rgb=col
        if line:q.line.color.rgb=line[0];q.line.width=Pt(line[1])
        else:q.line.fill.background()
        if kind==S.ROUNDED_RECTANGLE:q.adjustments[0]=min(.5,9/max(1,min(w,h)))
        for i,v in enumerate(adj):q.adjustments[i]=v
        return s._a(q,an,'shape')
    def tx(s,t,b,size,col=D,head=False,al=AL.LEFT,name=None,an=None,anchor=MSO_ANCHOR.TOP):
        x,y,w,h=b;q=s.s.shapes.add_textbox(u(x),u(y),u(w),u(h))
        if name:q.name='!!'+name
        f=q.text_frame;f.word_wrap=True;f.vertical_anchor=anchor;f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
        for i,l in enumerate(t.split('\n')):
            p=f.paragraphs[0] if i==0 else f.add_paragraph();p.alignment=al;p.line_spacing=.98 if head else 1.2
            r=p.add_run();r.text=l;r.font.size=Pt(size);r.font.color.rgb=col;r.font.name='Syne' if head else 'Manrope';r.font.bold=head
        return s._a(q,an,'text')
    def im(s,f,b,name=None,an=None,rot=0,oval=False):
        x,y,w,h=b;q=s.s.shapes.add_picture(os.path.join(H,'img',f),u(x),u(y),u(w),u(h));q.rotation=rot%360
        if name:q.name='!!'+name
        if oval:q.auto_shape_type=S.OVAL
        return s._a(q,an,'pic')
def sq(x,y,d):return (x-d/2,y-d/2,d,d)
def flora(p,**k):
    """Les six acteurs 3D : toujours présents, hors champ quand inutiles. k = nom:(x,y,diamètre,rotation)"""
    for i,n in enumerate(['halo','anneau','feuille','feuille2','goutte','sphere','galets']):
        x,y,d,r=k.get(n,(-250 if i%2 else 1530,-250 if i<4 else 970,120,0))
        q=p.im(n+('.png'),sq(x,y,d),name=n,rot=r)
        if n=='anneau' and 0<x<1280 and d<420:p.life[0]=q.shape_id
        if n in('feuille','goutte','sphere') and 0<x<1280 and p.life[1] is None:p.life[1]=q.shape_id
CH=['Le terrain','Le problème','La solution','Les preuves','Demain']
def chrome(p,k,col=D,acc=G):
    for i,n in enumerate(CH):
        p.sh((1216,262+i*42 if i<=k else 262+i*42+(26 if i>k else 0),8,56 if i==k else 28),acc if i==k else MIST,name=f'tige{i}')
    p.tx(f'{p.n:02d}',(1170,662,60,30),15,col,True,AL.RIGHT,'folio')
    p.tx(CH[k].upper(),(70,672,400,20),11,acc,True,name='chapitre')
def head(p,k,t,x=70,y=56,w=1000,size=28):
    p.tx(t,(x,y,w,110),size,D,True,name='titre',an=(0,'wipe',150));chrome(p,k)
# ───── ouverture ─────
p=Pg(None);flora(p,sphere=(640,360,16,0),halo=(640,360,200,0))
p=Pg();flora(p,halo=(640,360,1100,0),anneau=(640,350,620,20),sphere=(640,350,250,0),feuille=(150,130,560,-20),feuille2=(1140,590,600,160),goutte=(1130,120,200,25),galets=(150,610,260,0))
p.tx('axi_power',(440,610,400,50),26,D,True,AL.CENTER,'marque',(0,'zoom',700))
p=Pg();flora(p,halo=(1000,200,760,0),feuille=(1060,200,640,35),feuille2=(770,70,330,-70),goutte=(1010,570,210,-12),anneau=(1180,470,230,60),sphere=(690,640,60,0))
p.tx('SOUTENANCE DE LICENCE · [FILIÈRE]',(70,300,600,22),13,G,True,name='sur',an=(0,'fade',200))
p.tx('Irriguer juste,\nrécolter mieux.',(70,336,900,190),44,D,True,name='titre',an=(0,'wipe',350))
p.sh((70,548,330,52),G,name='pastille',an=(0,'left',900));p.tx('Sujet entièrement fictif',(70,548,330,52),14,W,True,AL.CENTER,an=(0,'fade',1100),anchor=MSO_ANCHOR.MIDDLE)
p.tx('[Nom]  ·  Encadreur : [Nom]  ·  [Établissement]',(70,640,800,28),15,GREY,name='auteur',an=(0,'rise',1300))
# plan en constellation
p=Pg('circle');flora(p,halo=(640,380,700,0),anneau=(640,390,420,0),sphere=(640,390,190,0),feuille=(1230,70,230,60),feuille2=(50,680,240,-120))
p.tx('Cinq saisons,\nune histoire.',(70,50,560,130),38,D,True,name='titre',an=(0,'wipe',100))
p.tx('PLAN',(540,372,200,40),18,W,True,AL.CENTER,an=(0,'zoom',200))
for i,(x,y) in enumerate([(330,300),(430,580),(850,580),(960,330),(780,150)]):
    p.sh(sq(x,y,74),W,S.OVAL,f'noeud{i}',(0,'zoom',400+i*260),line=(G,2.5));p.tx(f'{i+1}',sq(x,y,74),22,G,True,AL.CENTER,an=(0,'zoom',400+i*260),anchor=MSO_ANCHOR.MIDDLE)
    lx,al=[(40,AL.RIGHT),(140,AL.RIGHT),(902,AL.LEFT),(1012,AL.LEFT),(832,AL.LEFT)][i]
    p.tx(CH[i],(lx-60 if al==AL.RIGHT else lx,y-14,300,32),16,D,True,al,an=(0,'fade',600+i*260))
# ───── intercalaires : cinq compositions différentes ─────
def divider(k,line,v,trans):
    p=Pg(trans)
    if v==0:
        p.sh((-420,-380,1480,1480),G,S.OVAL,'marée');flora(p,feuille=(1090,330,620,15),goutte=(960,110,170,20))
        x,y,al,w=80,250,AL.LEFT,760
    elif v==1:
        p.sh((520,-60,900,840),D,S.RECTANGLE,'marée',rot=0);flora(p,goutte=(300,350,520,0),anneau=(300,420,600,10),sphere=(520,110,110,0))
        x,y,al,w=590,250,AL.LEFT,620
    elif v==2:
        p.sh((-20,330,1320,420),G,S.RECTANGLE,'marée');flora(p,feuille=(300,230,430,-75),feuille2=(690,200,390,10),anneau=(1060,230,370,70),sphere=(1060,230,120,0))
        x,y,al,w=80,390,AL.LEFT,1000
    elif v==3:
        p.sh((290,-30,700,780),D,S.RECTANGLE,'marée');flora(p,galets=(110,150,420,0),feuille2=(1170,560,520,120),sphere=(1120,110,150,0),anneau=(150,600,260,40))
        x,y,al,w=340,240,AL.CENTER,600
    else:
        p.sh((-300,-780,1880,1180),G,S.OVAL,'marée');flora(p,feuille=(180,560,420,-35),goutte=(640,520,260,0),feuille2=(1090,560,430,70))
        x,y,al,w=240,40,AL.CENTER,800
    p.tx(f'0{k+1}',(x,y-20 if v!=4 else y,w,110),70,L,True,al,'num',(0,'down',200))
    p.tx(CH[k],(x,y+90 if v!=4 else y+100,w,80),40,W,True,al,'titre',(0,'wipe',450))
    p.tx(line,(x,y+165 if v!=4 else y+175,w,60),17,W,False,al,'ligne',(0,'rise',900))
    p.tx(f'{p.n:02d}',(1170,662,60,30),15,D if v in(0,3,4) else (D if v==2 else W),True,AL.RIGHT,'folio')
# 1 terrain
divider(0,'Des parcelles familiales et une eau comptée.',0,'ripple')
p=Pg();flora(p,feuille=(1200,60,260,45),goutte=(1180,640,90,0));head(p,0,'L’eau part avant d’arriver à la plante.')
cells=[(70,160,540,490),(630,160,560,235),(630,415,270,235),(920,415,270,235)]
p.im('champ1.jpg',cells[0],'tuile0',(0,'zoom',200))
p.tx('[ Photo du document ]',(70,590,540,30),14,W,True,AL.CENTER,an=(0,'fade',700))
p.sh(cells[1],G,name='tuile1',an=(1,'right',0));p.tx('40 %',(660,180,400,100),50,W,True,an=(1,'right',100));p.tx('de l’eau perdue par évaporation et ruissellement (fictif)',(660,300,430,60),16,W,an=(1,'fade',400))
for j,(v,l,c,f) in enumerate([('2 h','d’arrosage manuel par jour (fictif)',MIST,D),('0','mesure de l’humidité du sol',D,W)]):
    b=cells[2+j];p.sh(b,c,name=f'tuile{2+j}',an=(2+j,'rise',0));p.tx(v,(b[0]+24,440,220,80),38,G if j==0 else L,True,an=(2+j,'zoom',100));p.tx(l,(b[0]+24,540,225,80),15,f,an=(2+j,'fade',300))
p=Pg('push_u');flora(p,halo=(640,430,800,0),galets=(1160,110,200,0));head(p,0,'Trois personnes, trois attentes.')
for i,(n,r,a) in enumerate([('Productrice','Arrose et récolte','Perdre moins de temps'),('Coopérative','Achète et conseille','Prévoir les volumes'),('Technicien','Installe et répare','Un matériel simple')]):
    x=100+i*375;y=[250,200,250][i]
    p.sh((x,y,330,370),W,name=f'tuile{i}',an=(i+1,'up',0),line=(G,1.5))
    p.sh(sq(x+165,y,130),[G,D,G][i],S.OVAL,f'noeud{i}',(i+1,'zoom',200));p.tx(n[0],sq(x+165,y,130),36,L,True,AL.CENTER,an=(i+1,'zoom',300),anchor=MSO_ANCHOR.MIDDLE)
    p.tx(n,(x,y+100,330,40),19,D,True,AL.CENTER,an=(i+1,'fade',300));p.tx(r,(x,y+150,330,30),16,GREY,al=AL.CENTER,an=(i+1,'fade',450))
    p.sh((x+35,y+215,260,2),G,S.RECTANGLE,an=(i+1,'wipe',500));p.tx(a,(x+30,y+240,270,80),16,G,True,AL.CENTER,an=(i+1,'rise',600))
p=Pg('split');flora(p,anneau=(1030,380,520,25),goutte=(1030,380,250,0),feuille=(1230,660,230,110));head(p,0,'Une journée type, heure par heure.')
for i,(h,t) in enumerate([('06:00','Marche jusqu’au point d’eau'),('08:00','Arrosage à la main, parcelle par parcelle'),('13:00','La chaleur évapore ce qui vient d’être versé'),('17:00','Second passage, à l’aveugle')]):
    y=170+i*122;x=70+i*38
    p.tx(h,(x,y,230,50),26,G,True,an=(i+1,'left',0));p.tx(t,(x+250,y+10,420,70),17,D,an=(i+1,'fade',250));p.sh((x,y+84,600,2),MIST,S.RECTANGLE,an=(i+1,'wipe',200))
# 2 problème
divider(1,'Quand arroser, et combien ?',1,'doors')
p=Pg();flora(p,goutte=(160,160,200,-20),sphere=(1130,140,110,0),feuille=(1140,620,380,130),feuille2=(110,610,300,-140),anneau=(1130,640,260,8))
p.tx('Comment donner à chaque plante\nl’eau qu’il lui faut,\nsans y passer ses journées ?',(240,245,800,230),28,D,True,AL.CENTER,'titre',(0,'zoom',200),MSO_ANCHOR.MIDDLE)
p.tx('La question de recherche',(340,520,600,30),16,G,True,AL.CENTER,an=(0,'rise',900));chrome(p,1)
p=Pg();flora(p,galets=(1180,100,190,0));head(p,1,'Les causes s’enchaînent en boucle.')
p.sh((400,170,480,480),None,S.OVAL,'cycle',(0,'zoom',200),line=(G,2.5))
p.im('sphere.png',sq(640,410,170),an=(0,'zoom',500))
for i,(x,y,t,tx,ty,al) in enumerate([(640,170,'Pas de mesure',690,150,AL.LEFT),(880,410,'Arrosage au jugé',915,396,AL.LEFT),(640,650,'Eau gaspillée',690,625,AL.LEFT),(400,410,'Rendement faible',60,396,AL.RIGHT)]):
    p.sh(sq(x,y,56),D,S.OVAL,f'noeud{i}',(i+1,'zoom',0));p.tx(str(i+1),sq(x,y,56),18,L,True,AL.CENTER,an=(i+1,'zoom',100),anchor=MSO_ANCHOR.MIDDLE)
    p.tx(t,(tx,ty,300,34),17,D,True,al,an=(i+1,'fade',250))
p=Pg('window');flora(p);head(p,1,'Existant : chacun laisse un manque.')
rows=[['','Arrosoir','Goutte à goutte','Station pro'],['Coût','Faible','Moyen','Élevé'],['Temps demandé','Élevé','Faible','Faible'],['Mesure du sol','Aucune','Aucune','Complète'],['Entretien local','Facile','Facile','Difficile']]
t=p.s.shapes.add_table(5,4,u(70),u(185),u(1100),u(420)).table;t.first_row=False;t.horz_banding=False
for i,r in enumerate(rows):
    for j,v in enumerate(r):
        c=t.cell(i,j);c.text=v or ' ';c.vertical_anchor=MSO_ANCHOR.MIDDLE;c.margin_left=u(24);c.fill.solid();c.fill.fore_color.rgb=G if i==0 else (MIST if i%2 else W)
        f=c.text_frame.paragraphs[0].runs[0].font;f.size=Pt(18);f.color.rgb=W if i==0 else D;f.name='Syne' if i==0 or j==0 else 'Manrope';f.bold=i==0 or j==0
p=Pg();flora(p,feuille=(1150,430,520,20),halo=(1150,430,700,0));head(p,1,'Le cahier des charges tient en quatre mots.')
for i,(w_,d) in enumerate([('Sobre','Chaque litre compte.'),('Simple','Utilisable sans formation longue.'),('Robuste','Résiste à la chaleur et à la poussière.'),('Abordable','Réparable avec des pièces courantes.')]):
    y=175+i*122
    p.tx(w_,(70,y,430,80),36,[G,D,G,D][i],True,an=(i+1,'left',0));p.tx(d,(510,y+26,390,60),17,GREY,an=(i+1,'fade',300));p.sh((70,y+100,830,1.5),G,S.RECTANGLE,an=(i+1,'wipe',200))
# 3 solution
divider(2,'Un capteur, une règle, une vanne.',2,'flythrough')
p=Pg();flora(p,halo=(640,400,760,0),goutte=(640,390,360,0),anneau=(640,430,560,0));head(p,2,'Le sol parle, la vanne répond.')
for i,(x,y,t,d,al) in enumerate([(70,220,'Mesurer','Un capteur lit l’humidité.',AL.LEFT),(930,220,'Décider','Un seuil réglé par culture.',AL.LEFT),(70,500,'Prévenir','Un message à la productrice.',AL.LEFT),(930,500,'Arroser','La vanne s’ouvre, puis se ferme.',AL.LEFT)]):
    p.sh((x,y,260,5),G,S.RECTANGLE,an=(i+1,'wipe',0));p.tx(t,(x,y+22,270,40),26,D,True,an=(i+1,'rise',150));p.tx(d,(x,y+70,250,60),16,GREY,an=(i+1,'fade',350))
steps=[('Capteur','Humidité du sol, toutes les heures.'),('Boîtier','Compare au seuil et enregistre.'),('Réseau','Envoie les données quand il passe.'),('Vanne','Arrose la durée nécessaire.'),('Écran','Résume la journée en une phrase.')]
for act in (0,2,4):
    p=Pg();flora(p,sphere=(150+act*235,205,120,0),anneau=(150+act*235,205,200,act*40),feuille=(1200,50,200,50));head(p,2,'La chaîne complète, maillon par maillon.',w=980)
    for i,(n,d) in enumerate(steps):
        x=60+i*235;y=560-i*55-(40 if i==act else 0)
        p.sh((x,y,215,660-y),G if i==act else MIST,name=f'marche{i}',an=(0,'up',i*150) if act==0 else None)
        p.tx(f'0{i+1}',(x+18,y+14,100,40),24,L if i==act else G,True,name=f'mn{i}');p.tx(n,(x+18,y-44,200,32),16,D,True,name=f'mt{i}')
    p.tx(steps[act][1],(780,150,240,90),17,GREY,name=f'md',an=(0,'rise',700))
p=Pg('prism');flora(p,galets=(1150,620,150,0));head(p,2,'Avant, après : le geste change.')
p.sh((-60,170,720,470),MIST,S.PARALLELOGRAM,'avant',(0,'left',150),adj=(.2,));p.sh((600,170,740,470),G,S.PARALLELOGRAM,'apres',(1,'right',0),adj=(.2,))
for x,t,items,c,g_ in [(90,'Avant',['Arroser à heures fixes','Estimer à l’œil','Revenir vérifier'],D,0),(780,'Après',['Arroser quand le sol le demande','Lire une mesure','Recevoir un résumé'],W,1)]:
    p.tx(t,(x,215,400,70),34,G if g_==0 else L,True,an=(g_,'fade',300))
    for i,s_ in enumerate(items):p.tx(s_,(x,325+i*85,400,60),17,c,True,an=(g_,'rise',500+i*220))
# 4 preuves
divider(3,'Ce que l’essai fictif a mesuré.',3,'vortex')
def chart(k,title,kind,cats,vals,pos,big,lab,bx,trans='morph'):
    p=Pg(trans);flora(p,feuille=(1190,60,210,55));head(p,k,title)
    d=CategoryChartData();d.categories=cats;d.add_series('Valeur (fictive)',vals)
    gf=p.s.shapes.add_chart(kind,*[u(v) for v in pos],d);p.an.append((1,gf.shape_id,'chart','up' if kind!=CT.DOUGHNUT else 'zoom',0));g=gf.chart
    g.has_title=False;g.font.size=Pt(15);g.font.name='Manrope';g.font.color.rgb=D
    pl=g.plots[0];s_=pl.series[0]
    if kind==CT.DOUGHNUT:
        g.has_legend=True;g.legend.include_in_layout=False
        from pptx.enum.chart import XL_LEGEND_POSITION as LP;g.legend.position=LP.BOTTOM
        h=pl._element.find(qn('c:holeSize'))
        if h is None:h=etree.SubElement(pl._element,qn('c:holeSize'))
        h.set('val','68')
        for i,c in enumerate([G,L,D]):q=s_.points[i];q.format.fill.solid();q.format.fill.fore_color.rgb=c
    else:
        g.has_legend=False;pl.has_data_labels=True;g.value_axis.visible=False;g.value_axis.has_major_gridlines=False;g.value_axis.minimum_scale=0
        if kind!=CT.LINE_MARKERS:pl.gap_width=45;s_.format.fill.solid();s_.format.fill.fore_color.rgb=G;pl.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END
        else:s_.format.line.color.rgb=G;s_.format.line.width=Pt(4);s_.smooth=True;pl.data_labels.position=XL_LABEL_POSITION.ABOVE
    p.tx(big,(bx[0],bx[1],400,110),44,G,True,AL.CENTER,'chiffre',(2,'zoom',0));p.tx(lab,(bx[0]+30,bx[1]+120,300,70),16,GREY,al=AL.CENTER,name='lab',an=(2,'fade',300))
chart(3,'La consommation d’eau recule semaine après semaine.',CT.LINE_MARKERS,['S1','S2','S3','S4','S5','S6'],(100,92,81,74,69,66),(60,180,780,450),'−34 %','d’eau en six semaines (fictif, base 100)',(845,300))
chart(3,'Où va désormais chaque litre ?',CT.DOUGHNUT,['Absorbé','Évaporé','Ruisselé'],(78,15,7),(500,160,660,500),'78 %','de l’eau atteint la plante (fictif)',(70,300),'wheel')
chart(3,'Le temps libéré change la journée.',CT.BAR_CLUSTERED,['Avec le système','Semaine 3','Avant'],(25,60,120),(480,190,690,420),'95 min','gagnées par jour (fictif)',(70,290),'cover')
p=Pg();flora(p,anneau=(1150,110,200,30),goutte=(1150,110,90,0));head(p,3,'Sur le terrain, trois images.')
for i,b in enumerate([(70,200,350,420),(445,250,350,370),(820,200,350,420)]):
    p.im(f'champ{i+1}.jpg',b,f'tuile{i}',(i+1,['left','up','right'][i],0));p.sh((b[0],b[1]+b[3]-64,350,64),W,S.RECTANGLE,an=(i+1,'wipe',300));p.tx(['Pose du capteur','Premier arrosage','Lecture du résumé'][i],(b[0]+18,b[1]+b[3]-44,320,32),15,D,True,an=(i+1,'fade',500))
p.tx('Photos à remplacer par celles du document',(70,640,600,24),13,GREY)
p=Pg('diamond');flora(p,feuille=(120,640,330,-130),feuille2=(1170,120,360,40));chrome(p,3)
p.tx('Ce qui a résisté',(70,60,800,60),30,D,True,name='titre',an=(0,'wipe',150))
for i,(t,d,c) in enumerate([('Réseau','Les messages arrivent en retard hors couverture.',D),('Énergie','La batterie faiblit après des jours couverts.',G),('Poussière','Le boîtier demande un nettoyage régulier.',D)]):
    x=170+i*330;p.sh(sq(x+130,370,290),c,S.OVAL,f'noeud{i}',(i+1,'zoom',0));p.tx(t,(x+10,300,240,40),22,L,True,AL.CENTER,an=(i+1,'fade',300));p.tx(d,(x+40,350,180,110),14,W,al=AL.CENTER,an=(i+1,'fade',500))
# 5 demain
divider(4,'Faire grandir sans compliquer.',4,'ripple')
p=Pg();flora(p,galets=(1160,600,200,0));head(p,4,'Une feuille de route en trois pousses.')
p.sh((90,520,1060,4),G,S.RECTANGLE,'sol',(0,'wipe',200))
for i,(q,t,d,s_) in enumerate([('Trimestre 1','Fiabiliser','Batterie et boîtier.',150),('Trimestre 2','Étendre','Dix parcelles pilotes.',230),('Trimestre 3','Partager','Un guide en images.',320)]):
    x=230+i*390;p.im('feuille.png' if i!=1 else 'feuille2.png',(x-s_/2,520-s_,s_,s_),an=(i+1,'zoom',0),rot=[-30,25,-5][i])
    p.tx(q.upper(),(x-130,542,260,22),12,G,True,AL.CENTER,an=(i+1,'fade',200));p.tx(t,(x-130,566,260,36),24,D,True,AL.CENTER,an=(i+1,'rise',300));p.tx(d,(x-130,608,260,30),15,GREY,al=AL.CENTER,an=(i+1,'fade',500))
p=Pg('circle');p.sh((-310,-590,1900,1900),G,S.OVAL,'marée');flora(p,feuille=(1160,560,480,110),goutte=(150,150,230,-15),sphere=(1120,130,90,0))
p.tx('Chaque goutte\nutile est une récolte\nqui commence.',(190,180,900,330),38,W,True,AL.CENTER,'titre',(0,'wipe',300),MSO_ANCHOR.MIDDLE)
p.tx('Conclusion',(440,550,400,30),18,L,True,AL.CENTER,an=(0,'rise',1100))
p=Pg();flora(p,halo=(640,300,900,0),anneau=(640,260,470,15),sphere=(640,260,200,0),feuille=(200,520,460,-45),feuille2=(1080,520,470,55),goutte=(1140,110,130,20),galets=(150,130,220,0))
p.tx('Merci.',(340,460,600,110),60,D,True,AL.CENTER,'titre',(0,'zoom',300));p.tx('Vos questions ?',(340,600,600,36),22,G,True,AL.CENTER,'auteur',(0,'rise',900))
# ───── transitions variées ─────
P='http://schemas.openxmlformats.org/presentationml/2006/main';P14='http://schemas.microsoft.com/office/powerpoint/2010/main'
BODY={'circle':'<p:circle/>','diamond':'<p:diamond/>','wheel':'<p:wheel spokes="1"/>','split':'<p:split orient="vert" dir="out"/>','push_u':'<p:push dir="u"/>','cover':'<p:cover dir="l"/>',
'ripple':'<p14:ripple/>','doors':'<p14:doors dir="vert"/>','window':'<p14:window dir="vert"/>','flythrough':'<p14:flythrough/>','prism':'<p14:prism/>','vortex':'<p14:vortex dir="r"/>'}
NS=f'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:p="{P}"'
for p,tr in PAGES:
    root=p.s._element
    if tr is None:x=f'<p:transition xmlns:p="{P}" advTm="500"/>'
    else:
        if tr=='morph':req,ns,body='p159','http://schemas.microsoft.com/office/powerpoint/2015/09/main','<p159:morph option="byObject"/>'
        else:req,ns,body='p14',P14,BODY[tr]
        x=(f'<mc:AlternateContent {NS}><mc:Choice xmlns:{req}="{ns}" Requires="{req}"><p:transition xmlns:p14="{P14}" spd="slow" p14:dur="{1500 if tr=="morph" else 1200}">{body}</p:transition></mc:Choice>'
           '<mc:Fallback><p:transition spd="slow"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')
    root.find(qn('p:clrMapOvr')).addnext(etree.fromstring(x))
    g={}
    for n,sid,kind,e,dl in p.an:g.setdefault(n,[]).append((sid,kind,e,dl))
    if p.n>1:timing(p.s,[g.get(0,[])]+[g[k] for k in sorted(g) if k],p.life[0],p.life[1])
prs.save(os.path.join(H,'axi_power Seve.pptx'));print(len(prs.slides))
