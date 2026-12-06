"""Ajoute la transition Morph à toutes les diapos sauf la première.
Usage : python morph.py entree.pptx sortie.pptx"""
import sys
from pptx import Presentation
from lxml import etree

XML = ('<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
 '<mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">'
 '<p:transition xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" spd="slow" p14:dur="1200">'
 '<p159:morph option="byObject"/></p:transition></mc:Choice>'
 '<mc:Fallback><p:transition spd="slow"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')

def appliquer(prs):
    for i, slide in enumerate(prs.slides):
        if i == 0:
            continue
        root = slide._element
        for el in list(root):
            if el.tag.endswith('}transition') or el.tag.endswith('}AlternateContent'):
                root.remove(el)
        ancre = root.find('{*}clrMapOvr')
        if ancre is None:
            ancre = root.find('{*}cSld')
        ancre.addnext(etree.fromstring(XML))

if __name__ == '__main__':
    p = Presentation(sys.argv[1]); appliquer(p); p.save(sys.argv[2])
