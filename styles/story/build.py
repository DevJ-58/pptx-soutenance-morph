import os,sys
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','scripts'))
from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import PP_ALIGN as AL,MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE,XL_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree
sys.path.insert(0,H)
from morph import appliquer
from anim import timing
hx=C.from_string
WHITE,INK=hx('FFFFFF'),hx('130A0C')
ACC={'rouge':'FF5A64','clair':'C8121F'}
BG={'rouge':'0C0305','clair':'F4F0EE'}
OBJ=['rouge','cube','cristal','noeud','capsule','billes','rouge']
REG=[]
u=lambda v:Emu(int(v*9525))
prs=Presentation();prs.slide_width,prs.slide_height=u(1280),u(720)
def alpha(el,a):etree.SubElement(el[0],qn('a:alpha')).set('val',str(int(a*100000)))
def box(s,name,b,color,a=1.0,line=0.0,kind=S.ROUNDED_RECTANGLE,lc=WHITE,an=None):
    x,y,w,h=b;sh=s.shapes.add_shape(kind,u(x),u(y),u(w),u(h));sh.name='!!'+name;sh.shadow.inherit=False
    if kind==S.ROUNDED_RECTANGLE:sh.adjustments[0]=min(.5,9/max(1,min(w,h)))
    sh.fill.solid();sh.fill.fore_color.rgb=color
    if a<1:alpha(sh._element.spPr.find(qn('a:solidFill')),a)
    if line:
        sh.line.color.rgb=lc;sh.line.width=Pt(.75);alpha(sh.line._get_or_add_ln().find(qn('a:solidFill')),line)
    else:sh.line.fill.background()
    if an:REG.append((s,sh.shape_id,'shape')+an)
    return sh
def pic(s,name,f,b,rot=0):
    x,y,w,h=b;p=s.shapes.add_picture(os.path.join(H,'img',f),u(x),u(y),u(w),u(h));p.name='!!'+name;p.rotation=rot%360
    return p
def text(s,t,b,size,color,head=False,al=AL.LEFT,name=None,a=None,anchor=MSO_ANCHOR.TOP,an=None):
    if an is None:an={'titre':(0,'wipe',100),'sur':(0,'fade',0),'sous':(0,'rise',600),'marque':(0,'rise',500),'chiffre':(2,'rise',0)}.get(name)
    x,y,w,h=b;tb=s.shapes.add_textbox(u(x),u(y),u(w),u(h))
    if name:tb.name='!!'+name
    f=tb.text_frame;f.word_wrap=True;f.vertical_anchor=anchor;f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
    for i,l in enumerate(t.split('\n')):
        p=f.paragraphs[0] if i==0 else f.add_paragraph();p.alignment=al;p.line_spacing=1.02 if head else 1.2
        r=p.add_run();r.text=l;r.font.size=Pt(size);r.font.name='Anton' if head else 'Archivo';r.font.color.rgb=color
        if a is not None:alpha(r._r.rPr.find(qn('a:solidFill')),a)
    if an:REG.append((s,tb.shape_id,'text')+an)
    return tb
def sq(cx,cy,d):return (cx-d/2,cy-d/2,d,d)
SEC=['Contexte','Problématique','Méthode','Réalisation','Résultats','Bilan']
class T:pass
LIFE={}
def scene(th,obj,ring,glow=None,pan=0,rot=0,ghost='',gbox=(1500,0,10,10),gsize=10,panels=(),k=None,note=''):
    s=prs.slides.add_slide(prs.slide_layouts[6]);n=len(prs.slides)
    base=th if th in BG else 'rouge';ok=th if th not in BG else None;th=base
    t=T();t.s=s;t.ob=None;t.n=n;t.light=th=='clair';t.fg=INK if t.light else WHITE;t.acc=hx(ACC[th])
    s.background.fill.solid();s.background.fill.fore_color.rgb=hx(BG[th])
    pic(s,'soie',f'soie_{th}.jpg',(-min(pan,1110),-90,2400,900))
    box(s,'voile',(-20,-20,1320,760),hx(BG[th]),.12 if t.light else .38,kind=S.RECTANGLE)
    pic(s,'lueur',f'lueur_{th}.png',glow or sq(obj[0]+obj[2]/2,obj[1]+obj[3]/2,obj[2]*2.2))
    text(s,ghost or ' ',gbox,gsize,t.fg,True,name='fantome',a=.08)
    for i in range(4):
        p=panels[i] if i<len(panels) else (1500+i*90,200,80,300)
        box(s,f'verre{i}',p,WHITE,.82 if t.light else .09,.25,lc=t.acc if t.light else WHITE)
    t.obj=pic(s,'objet',f'obj_{ok or th}.png',obj,rot).shape_id
    t.ring=pic(s,'anneau',f'anneau_{th}.png',ring,-rot*1.4).shape_id
    LIFE[n]=(t.ring if ring[2]<600 else None,t.obj if obj[2]<700 else None)
    if k is not None:
        x=70
        for i,name in enumerate(SEC):
            w=250 if i==k else 125
            box(s,f'rail{i}',(x,688,w-12,4),t.acc if i==k else t.fg,1 if i==k else .22)
            text(s,name.upper(),(x,664,w,18),9,t.fg,name=f'railtxt{i}',a=None if i==k else .6);x+=w
        text(s,f'{n:02d}',(1170,662,60,30),16,t.fg,True,AL.RIGHT,'folio')
    if note:s.notes_slide.notes_text_frame.text=note
    return t
def head(t,k,title):
    text(t.s,f'0{k+1}  /  {SEC[k].upper()}',(70,50,500,20),12,t.acc,name='sur')
    text(t.s,title,(70,78,930,70),38,t.fg,True,name='titre')
def divider(th,k,title,line,v):
    obj,ring=[(sq(1050,620,1300),sq(330,640,300)),(sq(180,600,900),sq(1120,130,330)),(sq(990,360,620),sq(990,360,860)),(sq(250,360,640),sq(250,360,880)),(sq(1100,120,820),sq(900,620,380)),(sq(640,-120,760),sq(1160,590,340))][v]
    t=scene(th,obj,ring,pan=k*230,rot=k*65+30,ghost=f'0{k+1}',gbox=([60,600,60,640,60,60][v],-40,700,700),gsize=470,k=k,note=f'Annoncer la partie {SEC[k]}.')
    x,y,al=[(80,230,AL.LEFT),(560,350,AL.LEFT),(80,250,AL.LEFT),(580,260,AL.LEFT),(80,250,AL.LEFT),(240,370,AL.CENTER)][v]
    w=800 if al==AL.CENTER else 660
    text(t.s,title,(x,y,w,110),66,t.fg,True,al,'titre')
    text(t.s,line,(x,y+125,w if al==AL.CENTER else 440,90),20,t.fg,False,al,'sous')
def bullets(th,k,title,items,v=0):
    panels=[(70,185+i*152,880,134) for i in range(3)]
    t=scene(th,sq(1215,[250,450,330][v%3],470),sq(1120,[560,190,580][v%3],220),pan=k*230+120+v*160,rot=len(prs.slides)*47,panels=panels,k=k);head(t,k,title)
    for i,(h,d) in enumerate(items):
        y=185+i*152
        text(t.s,f'{i+1:02d}',(98,y+32,90,70),40,t.acc,True,name=f'num{i}',an=(i+1,'rise',0))
        text(t.s,h.upper(),(205,y+28,720,34),22,t.fg,True,name=f'lt{i}',an=(i+1,'wipe',150))
        text(t.s,d,(205,y+70,720,52),17,t.fg,name=f'ld{i}',an=(i+1,'fade',450))
def columns(th,k,title,cols,sel):
    boxes=[];x=70
    for i in range(3):
        w=620 if i==sel else 250;boxes.append((x,220,w,405));x+=w+15
    cx=boxes[sel][0]+boxes[sel][2]-100
    t=scene(th,sq(cx,235,190),sq(cx,235,290),pan=k*230+sel*260,rot=sel*120+k*30,panels=boxes,k=k);head(t,k,title)
    for i,(h,d) in enumerate(cols):
        bx=boxes[i][0]
        text(t.s,f'{i+1:02d}',(bx+28,375,200,120),72 if i==sel else 48,t.acc if i==sel else t.fg,True,name=f'cn{i}')
        text(t.s,h.upper(),(bx+28,500,220,36),21,t.fg,True,name=f'ct{i}')
        if i==sel:text(t.s,d,(bx+28,548,560,60),17,t.fg,name=f'cd{i}',an=(0,'rise',900))
def flow(th,k,title,steps,act):
    boxes=[(70+i*288,(300 if i==act else 360),274,(320 if i==act else 260)) for i in range(4)]
    t=scene(th,sq(boxes[act][0]+137,235,190),sq(1240,90,220),pan=k*230+act*180,rot=act*90+20,panels=boxes,k=k);head(t,k,title)
    for i,(h,d) in enumerate(steps):
        bx,by=boxes[i][:2]
        text(t.s,str(i+1),(bx+24,by+24,100,90),54,t.acc if i<=act else t.fg,True,name=f'fn{i}')
        text(t.s,h.upper(),(bx+24,by+125,230,34),21,t.fg,True,name=f'ft{i}')
        text(t.s,d,(bx+24,by+170,230,80),16,t.fg,name=f'fd{i}',an=(0,'rise',300+i*250) if act==0 else None)
def statement(th,k,q,src,v):
    obj,ring=[(sq(1130,360,520),sq(1130,360,900)),(sq(1150,580,420),sq(1160,300,760))][v]
    t=scene(th,obj,ring,pan=900-v*500,rot=200+v*90,ghost=['?','“'][v],gbox=(80,360,300,420),gsize=360,k=k)
    text(t.s,f'0{k+1}  /  {SEC[k].upper()}',(80,90,500,20),12,t.acc,name='sur')
    text(t.s,q,(80,150,740,330),48,t.fg,True,name='titre',anchor=MSO_ANCHOR.MIDDLE)
    text(t.s,src,(80,525,600,40),19,t.acc,name='sous')
def table(th,k,title,rows):
    t=scene(th,sq(1190,90,190),sq(1190,90,270),pan=k*230+500,rot=len(prs.slides)*50,panels=[(55,175,1170,len(rows)*78+30)],k=k);head(t,k,title)
    for r,row in enumerate(rows):
        y=195+r*78
        if r:box(t.s,f'ligne{r}',(80,y-10,1120,1),t.fg,.25,kind=S.RECTANGLE)
        for j,v in enumerate(row):
            text(t.s,v,([90,420,720][j],y+10,300 if j<2 else 480,40),15 if r==0 else 20,t.acc if r==0 else t.fg,r==0 or j==0,name=f'c{r}_{j}',an=(max(0,r),'rise' if j==0 else 'fade',j*180))
def chart(th,k,title,cats,vals,big,label):
    t=scene(th,sq(1180,200,200),sq(1180,200,290),pan=len(prs.slides)*90,rot=len(prs.slides)*40,panels=[(60,175,800,465),(885,320,340,320)],k=k,note='Donnée fictive : remplacer par les mesures du document.');head(t,k,title)
    d=CategoryChartData();d.categories=cats;d.add_series('Valeur (fictive)',vals)
    gf=t.s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,u(80),u(195),u(760),u(425),d);g=gf.chart
    g.has_legend=False;g.has_title=False;g.font.size=Pt(14);g.font.name='Archivo';g.font.color.rgb=t.fg
    p=g.plots[0];p.gap_width=55;p.has_data_labels=True;p.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END
    p.series[0].format.fill.solid();p.series[0].format.fill.fore_color.rgb=t.acc
    g.value_axis.visible=False;g.value_axis.has_major_gridlines=False;g.value_axis.minimum_scale=0
    REG.append((t.s,gf.shape_id,'chart',1,'up',0))
    text(t.s,big,(900,365,310,130),80,t.acc,True,AL.CENTER,'chiffre')
    text(t.s,label,(920,525,270,80),17,t.fg,al=AL.CENTER,name='sous',an=(2,'fade',300))

# 28 diapos, contenu fictif ; une ambiance par partie
scene('rouge',sq(640,360,14),sq(640,360,24),sq(640,360,200))
t=scene('rouge',sq(640,330,340),sq(640,330,660),sq(640,330,1100),rot=40)
text(t.s,'axi_power',(340,610,600,60),30,WHITE,True,AL.CENTER,'marque')
t=scene('rouge',sq(1050,350,560),sq(1070,340,880),pan=420,rot=125,ghost='2026',gbox=(40,440,900,300),gsize=220)
text(t.s,'SOUTENANCE DE LICENCE · GÉNIE LOGICIEL',(80,120,620,26),13,t.acc,name='sur')
text(t.s,'GESTION DES\nDEMANDES',(80,165,760,260),76,WHITE,True,name='titre')
text(t.s,'Présenté par [Nom]  ·  Encadreur : [Nom]',(80,440,600,30),18,WHITE,name='sous')
pl=[(70+(i%3)*385,200+(i//3)*220,370,200) for i in range(4)]
t=scene('rouge',sq(1180,90,150),sq(1180,90,230),pan=700,rot=210,panels=pl)
text(t.s,'LE PARCOURS',(70,70,800,80),48,WHITE,True,name='titre')
pos=[(70+(i%3)*385,200+(i//3)*220) for i in range(6)]
for i,(x,y) in enumerate(pos):
    if i>=4:box(t.s,f'plan{i}',(x,y,370,200),WHITE,.09,.25)
    text(t.s,f'0{i+1}',(x+28,y+30,120,70),44,t.acc,True,name=f'p{i}',an=(0,'rise',i*220))
    text(t.s,SEC[i].upper(),(x+28,y+130,320,40),24,WHITE,True,name=f'pt{i}',an=(0,'fade',i*220+200))
divider('cube',0,'LE DÉCOR','Voici Aya (personnage fictif). Elle attend une attestation.',0)
bullets('cube',0,'AYA REVIENT UNE TROISIÈME FOIS',[('Lundi : elle dépose','Son dossier rejoint une pile de papiers.'),('Jeudi : elle revient','Personne ne sait où en est sa demande.'),('Douze jours plus tard','La pièce est retrouvée dans un autre registre.')],0)
t=scene('cube',sq(1240,80,200),sq(1240,80,290),pan=640,rot=70,panels=[(690,175,520,450)],k=0)
head(t,0,'LÀ OÙ LES DOSSIERS DORMENT')
ph=t.s.shapes.add_picture(os.path.join(H,'img','soie_rouge.jpg'),u(705),u(190),u(490),u(420));ph.name='!!photo';ph.crop_left=.3;ph.crop_right=.3;REG.append((t.s,ph.shape_id,'pic',1,'up',0))
text(t.s,'[ PHOTO DU DOCUMENT ]',(720,385,460,30),16,WHITE,True,AL.CENTER,an=(1,'fade',300))
text(t.s,'1',(70,200,300,150),110,t.acc,True,an=(0,'rise',500))
text(t.s,'seul classeur pour tout un service (fictif)',(70,365,540,40),20,WHITE,an=(0,'fade',800))
text(t.s,'Une image du document, une idée,\nun chiffre : le jury comprend sans lire.',(70,470,560,90),22,WHITE,True,an=(2,'wipe',0))
table('cube',0,'AYA N’EST PAS SEULE',[['ACTEUR','RÔLE','ATTENTE PRINCIPALE'],['Étudiant','Dépose la demande','Connaître l’avancement'],['Agent','Traite le dossier','Retrouver vite les pièces'],['Responsable','Valide','Suivre la charge'],['Direction','Pilote','Disposer d’indicateurs']])
divider('cristal',1,'LE NŒUD','Que faudrait-il changer pour qu’elle ne revienne plus ?',1)
statement('cristal',1,'COMMENT RÉDUIRE LES DÉLAIS SANS ALOURDIR LE TRAVAIL DES AGENTS ?','Question centrale de l’étude',0)
obj3=[('Centraliser','Réunir toutes les demandes dans une base unique.'),('Suivre','Afficher à chacun l’état de son dossier.'),('Mesurer','Produire des indicateurs de délai.')]
columns('cristal',1,'TROIS PROMESSES FAITES À AYA',obj3,0)
bullets('cristal',1,'CE QUE NOUS NE PROMETTONS PAS',[('Inclus','Dépôt, traitement, validation et suivi des demandes.'),('Exclus','Paiement en ligne et archivage légal.'),('Contrainte','Équipements modestes et connexion instable.')],1)
divider('noeud',2,'L’ENQUÊTE','Comprendre avant de construire.',2)
steps=[('Observer','Entretiens et lecture des procédures'),('Analyser','Besoins et cas d’utilisation'),('Concevoir','Modèles et maquettes'),('Réaliser','Développement et essais')]
for a in (0,1,3):flow('noeud',2,'QUATRE TEMPS',steps,a)
table('noeud',2,'OUTILS RETENUS',[['BESOIN','OUTIL','RAISON DU CHOIX'],['Modélisation','UML','Langage connu du jury'],['Interface','React','Composants réutilisables'],['Données','PostgreSQL','Fiable et libre'],['Suivi du code','Git','Historique des versions']])
divider('capsule',3,'LA RÉPONSE','Ce que nous avons construit pour elle.',3)
arch=[('Interface','Écrans adaptés au téléphone et à l’ordinateur.'),('Services','Règles de gestion, droits et notifications.'),('Données','Dossiers, pièces et journal des actions.')]
for a in (0,1,2):columns('capsule',3,'TROIS COUCHES',arch,a)
divider('clair',4,'LE DÉNOUEMENT','Et pour Aya, qu’est-ce qui change ?',4)
chart('clair',4,'DE 12 JOURS À 4 JOURS',['Avant','Essai 1','Essai 2','Version finale'],(12,9,6,4),'÷ 3','Réduction du délai (donnée fictive)')
chart('clair',4,'LES ÉTUDIANTS SONT LES PLUS CONVAINCUS',['Étudiants','Agents','Responsables'],(86,74,81),'80%','Moyenne arrondie (donnée fictive)')
bullets('clair',4,'TOUT N’EST PAS ENCORE GAGNÉ',[('Prise en main rapide','Les agents réalisent les tâches courantes sans aide.'),('Suivi apprécié','L’état du dossier limite les déplacements.'),('Point faible','L’envoi de pièces reste lent sur réseau faible.')],2)
divider('rouge',5,'ET DEMAIN','Ce que nous retenons, ce qui reste à faire.',5)
columns('rouge',5,'APPORTS, LIMITES, SUITE',[('Apports','Un circuit unique et un suivi lisible.'),('Limites','Essais courts, sur un seul service.'),('Suite','Mode hors ligne et extension à d’autres services.')],2)
statement('rouge',5,'LA PROCHAINE FOIS, AYA N’AURA PAS À REVENIR POUR SAVOIR.','Retour au point de départ',1)
t=scene('rouge',sq(640,260,300),sq(640,260,580),sq(640,270,1100),pan=300,rot=300)
text(t.s,'MERCI',(240,470,800,130),88,WHITE,True,AL.CENTER,'titre')
text(t.s,'Vos questions ?',(340,625,600,40),20,t.acc,al=AL.CENTER,name='sous')
appliquer(prs)
P='http://schemas.openxmlformats.org/presentationml/2006/main'
for i,sl in enumerate(prs.slides):
    for tr in sl._element.iter(qn('p:transition')):
        if tr.getparent().tag.endswith('Choice'):tr.set('{http://schemas.microsoft.com/office/powerpoint/2010/main}dur','1800' if i in (1,4,7,11,16,20,24) else '1200')
prs.slides[0]._element.find(qn('p:clrMapOvr')).addnext(etree.fromstring(f'<p:transition xmlns:p="{P}" advTm="600"/>'))
prev={}
for idx,sl in enumerate(prs.slides,1):
    cur={sh.shape_id:(sh.name,sh.text_frame.text if sh.has_text_frame else '',(sh.left,sh.top)) for sh in sl.shapes}
    seen={(v[0],v[1]) for v in prev.values() if v[0].startswith('!!') and -u(100)<v[2][0]<u(1280)}
    groups={}
    for sh_s,sid,kind,g,e,d in REG:
        if sh_s.part is not sl.part:continue
        nm,tx,_=cur[sid]
        if nm.startswith('!!') and (nm,tx) in seen:continue
        groups.setdefault(g,[]).append((sid,kind,e,d))
    spin,fl=LIFE.get(idx,(None,None))
    if idx>1:timing(sl,[groups.get(0,[])]+[groups[g] for g in sorted(groups) if g],spin,fl)
    prev=cur
prs.save(os.path.join(H,'axi_power Story.pptx'));print(len(prs.slides))
