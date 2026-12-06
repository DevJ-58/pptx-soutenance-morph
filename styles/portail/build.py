import os,sys
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','scripts'))
from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN as AL, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from morph import appliquer
RED,DEEP,INK,WHITE,BLUSH,CORAL,GREY=[C.from_string(h) for h in ('C8121F','8F0D16','141010','FFFFFF','F6E7E4','FF6B6B','6E6262')]
u=lambda v:Emu(int(v*9525))
prs=Presentation();prs.slide_width,prs.slide_height=u(1280),u(720)

def shape(s,name,kind,box,color,rot=0,adj=(),line=None):
    x,y,w,h=box
    sh=s.shapes.add_shape(kind,u(x),u(y),u(w),u(h));sh.name='!!'+name;sh.rotation=rot
    if color is None:sh.fill.background()
    else:sh.fill.solid();sh.fill.fore_color.rgb=color
    if line:sh.line.color.rgb=line;sh.line.width=Pt(1)
    else:sh.line.fill.background()
    sh.shadow.inherit=False
    if kind==S.ROUNDED_RECTANGLE:sh.adjustments[0]=min(.5,9/max(1,min(w,h)))
    for i,v in enumerate(adj):sh.adjustments[i]=v
    return sh
def text(s,t,box,size,color=INK,head=False,al=AL.LEFT,name=None,anchor=MSO_ANCHOR.TOP,spacing=None):
    x,y,w,h=box
    tb=s.shapes.add_textbox(u(x),u(y),u(w),u(h))
    if name:tb.name='!!'+name
    f=tb.text_frame;f.word_wrap=True;f.vertical_anchor=anchor
    f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
    for i,l in enumerate(t.split('\n')):
        p=f.paragraphs[0] if i==0 else f.add_paragraph();p.alignment=al;p.line_spacing=spacing or (1.08 if head else 1.2)
        r=p.add_run();r.text=l;r.font.size=Pt(size);r.font.color.rgb=color;r.font.name='Anton' if head else 'Archivo'
    return tb
def rule(s,x,y,w,color=INK):
    return shape(s,f'filet{x}_{y}',S.RECTANGLE,(x,y,w,1.5),color)
def new(note=''):
    s=prs.slides.add_slide(prs.slide_layouts[6])
    if note:s.notes_slide.notes_text_frame.text=note
    return s

def dial(s,cx,cy,r,turn,main=RED,soft=BLUSH,core=WHITE):
    """Signature : cadran de précision. Mêmes objets sur toutes les diapos."""
    box=lambda k:(cx-r*k,cy-r*k,2*r*k,2*r*k)
    shape(s,'halo',S.DONUT,box(1.42),soft,adj=(.012,))
    shape(s,'arcA',S.BLOCK_ARC,box(1.28),main,rot=turn%360,adj=(108.0,0.0,.045))
    shape(s,'arcB',S.BLOCK_ARC,box(1.14),INK,rot=(-turn*1.6)%360,adj=(162.0,108.0,.022))
    shape(s,'disque',S.OVAL,box(1.0),main)
    shape(s,'liseret',S.DONUT,box(.88),soft,adj=(.014,))
    shape(s,'coeur',S.OVAL,box(.74),core)
    import math
    a=math.radians(turn*1.3)
    shape(s,'satellite',S.OVAL,(cx+r*1.42*math.cos(a)-7,cy+r*1.42*math.sin(a)-7,14,14),INK)

SECTIONS=['Contexte','Problématique','Méthode','Réalisation','Résultats','Bilan']
def rail(s,k,color=INK,on=RED):
    x=70
    for i,n in enumerate(SECTIONS):
        w=250 if i==k else 110
        shape(s,f'rail{i}',S.ROUNDED_RECTANGLE,(x,682,w,5),on if i==k else BLUSH)
        text(s,n.upper(),(x,654,w+14,18),9,color if (i==k or color==WHITE) else GREY,name=f'railtxt{i}')
        x+=w+14
page=[0]
def content(k,title,note=''):
    s=new(note);n=len(prs.slides)
    shape(s,'fond',S.RECTANGLE,(0,0,1280,720),WHITE)
    shape(s,'bloc',S.RECTANGLE,(0,0,18,720),RED)
    dial(s,1214,66,26,n*37)
    text(s,f'0{k+1}  /  {SECTIONS[k].upper()}',(70,42,500,20),11,RED,name='surtitre')
    text(s,title,(70,68,1040,64),36,head=True,name='titre')
    rail(s,k)
    text(s,f'{n:02d}',(1170,654,60,30),16,INK,True,AL.RIGHT,name='folio')
    return s

def divider(k,line):
    s=new(f'Annoncer la partie {SECTIONS[k]}.');n=len(prs.slides)
    shape(s,'fond',S.RECTANGLE,(0,0,1280,720),RED)
    shape(s,'bloc',S.RECTANGLE,(0,0,520,720),INK)
    dial(s,520,360,170,n*53,RED,CORAL)
    text(s,f'0{k+1}',(370,285,300,150),80,INK,True,AL.CENTER,'numero',MSO_ANCHOR.MIDDLE)
    text(s,SECTIONS[k].upper(),(850,270,390,90),44,WHITE,True,name='titre')
    shape(s,'trait',S.RECTANGLE,(850,376,90,3),WHITE)
    text(s,line,(850,400,360,110),18,WHITE)
    rail(s,k,WHITE,WHITE)

def bullets(k,title,items,aside,label):
    s=content(k,title)
    for i,(h,d) in enumerate(items):
        y=185+i*140
        text(s,f'{i+1:02d}',(70,y,80,50),28,RED,True)
        text(s,h,(165,y+4,560,30),20,INK,True)
        text(s,d,(165,y+40,590,70),18,GREY)
        if i:rule(s,70,y-22,660,BLUSH)
    shape(s,'carte1',S.ROUNDED_RECTANGLE,(800,175,400,440),BLUSH)
    shape(s,'accent',S.PIE,(1040,175,160,160),RED,rot=0,adj=(162.0,0.0))
    text(s,aside,(835,350,340,130),80,RED,True,name='chiffre')
    text(s,label,(835,500,320,80),17,INK)

def columns(k,title,cols,sel):
    s=content(k,title);x=70
    for i,(h,d) in enumerate(cols):
        w=1140-(len(cols)-1)*(190+14) if i==sel else 190
        shape(s,f'carte{i+1}',S.ROUNDED_RECTANGLE,(x,175,w,445),INK if i==sel else BLUSH)
        c=WHITE if i==sel else INK
        text(s,f'{i+1:02d}',(x+24,200,120,70),42,CORAL if i==sel else RED,True,name=f'cnum{i}')
        text(s,h.upper(),(x+24,470,w-40,36),19,c,True,name=f'ctit{i}')
        if i==sel:text(s,d,(x+24,525,w-60,70),16,c,name=f'cdesc{i}')
        shape(s,f'cmark{i}',S.CHEVRON,(x+w-50,210,24,28),CORAL if i==sel else RED)
        x+=w+14

def flow(k,title,steps,active):
    s=content(k,title)
    shape(s,'axe',S.RECTANGLE,(110,380,1060,2),BLUSH)
    shape(s,'avance',S.RECTANGLE,(110,379,max(4,active*353),4),RED)
    for i,(h,d) in enumerate(steps):
        cx=140+i*250 if len(steps)==5 else 140+i*265
        cx=110+i*353
        r=44 if i==active else 22
        shape(s,f'noeudH{i}',S.DONUT,(cx-r-10,381-r-10,2*r+20,2*r+20),RED if i==active else BLUSH,adj=(.03,))
        shape(s,f'noeud{i}',S.OVAL,(cx-r,381-r,2*r,2*r),RED if i<=active else INK)
        text(s,str(i+1),(cx-30,361,60,40),18,WHITE,True,AL.CENTER,f'nn{i}',MSO_ANCHOR.MIDDLE)
        tx=min(max(cx-110,40),1000)
        al=AL.LEFT if i==0 else AL.CENTER
        if i==0:tx=cx-44
        if i==3:tx,al=cx-176,AL.RIGHT
        text(s,h.upper(),(tx,220 if i%2 else 470,220,32),18,INK,True,al)
        text(s,d,(tx,255 if i%2 else 508,220,60),16,GREY,al=al)

def statement(k,quote,source):
    s=new();n=len(prs.slides)
    shape(s,'fond',S.RECTANGLE,(0,0,1280,720),INK)
    shape(s,'bloc',S.RECTANGLE,(0,0,18,720),RED)
    dial(s,1200,360,230,n*41,RED,DEEP,INK)
    text(s,'0%d  /  %s'%(k+1,SECTIONS[k].upper()),(100,110,500,20),11,CORAL,name='surtitre')
    text(s,quote,(100,190,770,300),44,WHITE,True,name='titre',anchor=MSO_ANCHOR.MIDDLE)
    shape(s,'trait',S.RECTANGLE,(100,520,90,3),CORAL)
    text(s,source,(100,545,700,50),16,WHITE)
    rail(s,k,WHITE,CORAL)

def chart(k,title,cats,vals,big,label,kind=XL_CHART_TYPE.COLUMN_CLUSTERED):
    s=content(k,title,'Donnée fictive : remplacer par les mesures du document.')
    d=CategoryChartData();d.categories=cats;d.add_series('Valeur (fictive)',vals)
    g=s.shapes.add_chart(kind,u(60),u(170),u(760),u(450),d).chart
    g.has_legend=False;g.has_title=False;g.font.size=Pt(13);g.font.name='Archivo'
    p=g.plots[0];p.gap_width=60;p.has_data_labels=True;p.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END
    sr=p.series[0];sr.format.fill.solid();sr.format.fill.fore_color.rgb=RED
    g.value_axis.visible=False;g.value_axis.has_major_gridlines=False;g.value_axis.minimum_scale=0
    shape(s,'carte1',S.ROUNDED_RECTANGLE,(870,175,330,440),INK)
    shape(s,'accent',S.BLOCK_ARC,(965,210,140,140),CORAL,rot=len(prs.slides)*40%360,adj=(162.0,0.0,.09))
    text(s,big,(895,375,280,110),64,WHITE,True,AL.CENTER,'chiffre')
    text(s,label,(905,505,260,80),15,WHITE,al=AL.CENTER)

def table(k,title,rows):
    s=content(k,title)
    t=s.shapes.add_table(len(rows),len(rows[0]),u(70),u(185),u(1130),u(70*len(rows))).table
    t.first_row=False;t.horz_banding=False
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            c=t.cell(i,j);c.text=v;c.vertical_anchor=MSO_ANCHOR.MIDDLE;c.margin_left=u(22)
            c.fill.solid();c.fill.fore_color.rgb=INK if i==0 else (BLUSH if i%2 else WHITE)
            f=c.text_frame.paragraphs[0].runs[0].font;f.size=Pt(18);f.name='Anton' if i==0 or j==0 else 'Archivo';f.color.rgb=WHITE if i==0 else INK

def portal(r,cy,word,sub,turn,size):
    s=new();shape(s,'fond',S.RECTANGLE,(0,0,1280,720),RED);shape(s,'bloc',S.RECTANGLE,(0,0,0.5,720),INK)
    dial(s,640,cy,r,turn,RED,CORAL)
    if word:text(s,word,(640-r*.7,cy-50,r*1.4,100),size,INK,True,AL.CENTER,'numero',MSO_ANCHOR.MIDDLE)
    if sub:text(s,sub,(240,642,800,40),18,WHITE,al=AL.CENTER)

# ---- 28 diapos, contenu entièrement fictif ----
portal(14,360,'','',0,10)
portal(155,360,'axi_power','',140,30)
s=new();shape(s,'fond',S.RECTANGLE,(0,0,1280,720),WHITE);shape(s,'bloc',S.RECTANGLE,(0,0,380,720),RED)
dial(s,380,360,150,250,RED,CORAL)
text(s,'2026',(280,320,200,80),40,INK,True,AL.CENTER,'numero',MSO_ANCHOR.MIDDLE)
text(s,'SOUTENANCE DE LICENCE · GÉNIE LOGICIEL',(660,170,560,24),12,RED,name='surtitre')
text(s,'GESTION\nDES DEMANDES\nADMINISTRATIVES',(660,210,590,250),48,INK,True,name='titre')
shape(s,'trait',S.RECTANGLE,(660,490,90,3),RED)
text(s,'Présenté par [Nom]\nEncadreur : [Nom] · [Établissement]',(660,515,540,70),17,GREY)
s=new();shape(s,'fond',S.RECTANGLE,(0,0,1280,720),WHITE);shape(s,'bloc',S.RECTANGLE,(0,0,440,720),INK)
dial(s,440,360,135,330,RED,CORAL)
text(s,'PLAN',(340,325,200,70),36,INK,True,AL.CENTER,'numero',MSO_ANCHOR.MIDDLE)
for i,n in enumerate(SECTIONS):
    y=75+i*100;x=[690,745,775,775,745,690][i]
    shape(s,f'rail{i}',S.ROUNDED_RECTANGLE,(x,y,58,58),RED)
    text(s,f'0{i+1}',(x,y,58,58),18,WHITE,True,AL.CENTER,f'idx{i}',MSO_ANCHOR.MIDDLE)
    text(s,n.upper(),(x+82,y+12,360,40),24,INK,True,name=f'railtxt{i}')
divider(0,'Le terrain, ses acteurs et le besoin observé.')
bullets(0,'UN SERVICE SOUS PRESSION',[('DES DEMANDES SUR PAPIER','Chaque dossier est déposé puis classé à la main.'),('UN SUIVI PEU VISIBLE','Le demandeur doit se déplacer pour avoir une réponse.'),('DES INFORMATIONS DISPERSÉES','Plusieurs registres coexistent sans lien entre eux.')],'12 j','Délai moyen observé (donnée fictive)')
table(0,'LES ACTEURS CONCERNÉS',[['ACTEUR','RÔLE','ATTENTE PRINCIPALE'],['Étudiant','Dépose la demande','Connaître l’avancement'],['Agent','Traite le dossier','Retrouver vite les pièces'],['Responsable','Valide','Suivre la charge'],['Direction','Pilote','Disposer d’indicateurs']])
divider(1,'La question à laquelle ce travail répond.')
statement(1,'COMMENT RÉDUIRE LES DÉLAIS SANS ALOURDIR LE TRAVAIL DES AGENTS ?','Question centrale de l’étude')
columns(1,'TROIS OBJECTIFS',[('Centraliser','Réunir toutes les demandes dans une base unique.'),('Suivre','Afficher à chacun l’état de son dossier.'),('Mesurer','Produire des indicateurs de délai.')],0)
bullets(1,'PÉRIMÈTRE DE L’ÉTUDE',[('INCLUS','Dépôt, traitement, validation et suivi des demandes.'),('EXCLUS','Paiement en ligne et archivage légal.'),('CONTRAINTE','Équipements modestes et connexion instable.')],'3','Profils d’utilisateurs retenus')
divider(2,'La démarche suivie, de l’observation aux tests.')
flow(2,'QUATRE TEMPS',[('Observer','Entretiens et lecture des procédures'),('Analyser','Besoins et cas d’utilisation'),('Concevoir','Modèles et maquettes'),('Réaliser','Développement et essais')],0)
flow(2,'QUATRE TEMPS',[('Observer','Entretiens et lecture des procédures'),('Analyser','Besoins et cas d’utilisation'),('Concevoir','Modèles et maquettes'),('Réaliser','Développement et essais')],2)
table(2,'OUTILS RETENUS',[['BESOIN','OUTIL','RAISON DU CHOIX'],['Modélisation','UML','Langage connu du jury'],['Interface','React','Composants réutilisables'],['Données','PostgreSQL','Fiable et libre'],['Suivi du code','Git','Historique des versions']])
divider(3,'L’architecture et les écrans produits.')
columns(3,'ARCHITECTURE EN TROIS COUCHES',[('Interface','Écrans web adaptés au téléphone et à l’ordinateur.'),('Services','Règles de gestion, droits et notifications.'),('Données','Dossiers, pièces et journal des actions.')],0)
columns(3,'ARCHITECTURE EN TROIS COUCHES',[('Interface','Écrans web adaptés au téléphone et à l’ordinateur.'),('Services','Règles de gestion, droits et notifications.'),('Données','Dossiers, pièces et journal des actions.')],1)
columns(3,'ARCHITECTURE EN TROIS COUCHES',[('Interface','Écrans web adaptés au téléphone et à l’ordinateur.'),('Services','Règles de gestion, droits et notifications.'),('Données','Dossiers, pièces et journal des actions.')],2)
flow(3,'PARCOURS D’UNE DEMANDE',[('Dépôt','Formulaire et pièces jointes'),('Contrôle','Vérification par un agent'),('Validation','Décision du responsable'),('Retrait','Notification au demandeur')],3)
divider(4,'Ce que les essais ont permis de mesurer.')
chart(4,'DÉLAI DE TRAITEMENT (JOURS)',['Avant','Essai 1','Essai 2','Version finale'],(12,9,6,4),'÷ 3','Réduction du délai (donnée fictive)')
chart(4,'SATISFACTION PAR PROFIL (%)',['Étudiants','Agents','Responsables'],(86,74,81),'80%','Moyenne arrondie (donnée fictive)')
bullets(4,'CE QUE DISENT LES ESSAIS',[('PRISE EN MAIN RAPIDE','Les agents réalisent les tâches courantes sans aide.'),('SUIVI APPRÉCIÉ','L’état du dossier limite les déplacements.'),('POINT FAIBLE','L’envoi de pièces reste lent sur réseau faible.')],'18','Participants aux essais (fictif)')
divider(5,'Les apports, les limites et la suite.')
columns(5,'APPORTS, LIMITES, SUITE',[('Apports','Un circuit unique et un suivi lisible.'),('Limites','Essais courts, sur un seul service.'),('Suite','Mode hors ligne et extension à d’autres services.')],2)
statement(5,'UN DOSSIER VISIBLE EST DÉJÀ UN DOSSIER QUI AVANCE.','Conclusion')
portal(185,330,'MERCI','Vos questions ?',420,66)
appliquer(prs);prs.save(os.path.join(H,'axi_power Portail 28.pptx'));print(len(prs.slides))
