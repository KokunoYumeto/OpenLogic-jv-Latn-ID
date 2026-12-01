#!/usr/bin/env python3
"""Check Javanese release counts, scope, links and mathematical invariants."""
from pathlib import Path
from lxml import etree
from urllib.parse import urlsplit,unquote
import argparse, hashlib, json, posixpath, re, zipfile

X='http://www.w3.org/1999/xhtml';M='http://www.w3.org/1998/Math/MathML';O='http://www.idpf.org/2007/opf';D='http://purl.org/dc/elements/1.1/'
NS={'x':X,'m':M,'o':O,'d':D}

def validate(epub,tree,output):
    expected=[]
    for name in ['jv-complete-about.tex','jv-complete-body.tex']:
        expected+=re.findall(r'^% BEGIN (OLP-\d{4})',(tree/'edition'/name).read_text(encoding='utf-8-sig'),re.M)
    with zipfile.ZipFile(epub) as z:files={n:z.read(n) for n in z.namelist()}
    p=etree.XMLParser(resolve_entities=False,no_network=True,huge_tree=True)
    opf=etree.fromstring(files['OEBPS/package.opf'],p);manifest={n.get('id'):n for n in opf.findall('o:manifest/o:item',NS)}
    spine=['OEBPS/'+manifest[n.get('idref')].get('href') for n in opf.findall('o:spine/o:itemref',NS)]
    roots={name:etree.fromstring(data,p) for name,data in files.items() if name.endswith('.xhtml')}
    observed=[n.get('data-source-unit') for name in spine for n in roots[name].xpath('.//*[@data-source-unit]')]
    assert observed==expected and len(observed)==len(set(observed))==722,'Source scope/order mismatch'
    assert len(spine)==104,'Unexpected split-document count'
    ids={name:{n.get('id') for n in root.iter() if isinstance(n.tag,str) and n.get('id')} for name,root in roots.items()}
    links=0
    for name,root in roots.items():
        assert not root.xpath('.//m:math//m:math',namespaces=NS),'Nested math roots'
        assert not root.xpath('.//x:a//x:a',namespaces=NS),'Nested active links'
        assert not root.xpath('.//m:mglyph',namespaces=NS),'SVG retained in a browser-invisible mglyph instead of visible XHTML'
        for node in root.iter():
            if not isinstance(node.tag,str):continue
            if etree.QName(node).namespace==M:
                tag=etree.QName(node).localname
                arity={'msub':2,'msup':2,'mfrac':2,'mroot':2,'munder':2,'mover':2,'msubsup':3,'munderover':3}.get(tag)
                if arity:assert len([c for c in node if isinstance(c.tag,str)])==arity,(name,tag,'invalid arity')
            for attr in ['href','src','{http://www.w3.org/1999/xlink}href']:
                value=node.get(attr)
                if not value:continue
                s=urlsplit(value)
                if s.scheme or s.netloc:continue
                dest=posixpath.normpath(posixpath.join(posixpath.dirname(name),unquote(s.path))) if s.path else name
                assert dest in files,(name,value,'missing resource')
                if s.fragment and dest in ids:assert unquote(s.fragment) in ids[dest],(name,value,'missing fragment')
                links+=1
    content=' '.join(' '.join(' '.join(roots[n].itertext()) for n in spine).split())
    for token in ['GPT-5.6','GPT-6.1','Ultra','GPT-6.0 Astra','Claude Opus 5.5','max','GPT-6 Astra Pro','ChatGPT Pro','2e19d095','30 November 2026']:
        assert token in content,('Missing title/credit token',token)
    assert not re.search(r'\^\^[0-9A-Fa-f]{2}',content),'Visible encoded byte escapes'
    # make4ht's standard operator pass changes a sole unsized mo to mtext
    # for compatibility. Both are valid presentation tokens for this glyph.
    ascending=roots['OEBPS/jv-completech30.xhtml'].xpath('.//*[self::m:mo or self::m:mtext][text()="⋰"]',namespaces=NS)
    assert len(ascending)==1,'Missing exact diagonal-ellipsis mapping'
    n=ascending[0];superscripts=[a for a in n.iterancestors() if a.tag=='{'+M+'}msup']
    assert len(superscripts)==3,'Power-tower hierarchy lost'
    counts={'spine_documents':len(spine),'source_units':len(observed),'mathml_spine':sum(len(roots[n].findall('.//m:math',NS)) for n in spine),'svg_resources':sum(n.endswith('.svg') for n in files),'svg_references':sum(1 for name in spine for n in roots[name].iter() if isinstance(n.tag,str) and n.get('src','').endswith('.svg')),'mglyph_elements':0,'internal_links_and_resources':links}
    result={'status':'PASS','artifact':epub.name,'sha256':hashlib.sha256(epub.read_bytes()).hexdigest(),'counts':counts,'scope_and_order':'exact source markers','math_container_arities':'PASS','visible_svg_projection':'No mglyph remains; native SVGs are visible XHTML images and image-free mathematical subtrees remain MathML.','power_tower_hierarchy':'three enclosing scripts plus the final 2^x child','credits':'historical and November update/rebuild present','links':'all internal resources and fragments resolve'}
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--epub',type=Path,required=True);p.add_argument('--tree',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();validate(a.epub,a.tree,a.output)
