#!/usr/bin/env python3
"""Make generated XHTML strict XML before LuaXML's DOM filters see it.

LuaXML's HTML recovery path corrupts entity-encoded less-than operators in
this input. Reject structural defects here; repair only entity/alternative
serialization and the established nicefrac presentation wrapper.
"""
from pathlib import Path
from lxml import etree
import argparse, hashlib, html, json, re

def prepare(directory, receipt):
    records=[]
    for path in sorted(directory.glob('jv-complete*.html')):
        raw=path.read_bytes();text=raw.decode('utf-8');repairs={};alts=[]
        def alternative(match):
            tag=match.group(0);a=re.search(r'\balt="([^"]*)"',tag,re.S)
            if not a:return tag
            value=a.group(1);invalid=False
            for marker in re.finditer(r'&#',value):
                e=re.match(r'&#(?:x([0-9a-fA-F]+)|([0-9]+));',value[marker.start():])
                if not e:invalid=True;break
                cp=int(e.group(1),16) if e.group(1) else int(e.group(2))
                if cp not in {9,10,13} and (cp<32 or cp>0x10ffff or 0xd800<=cp<=0xdfff):invalid=True
            if invalid:
                alts.append({'old_alt':value,'old_alt_sha256':hashlib.sha256(value.encode()).hexdigest(),'tag_src':re.search(r'\bsrc="([^"]*)"',tag).group(1)})
                return tag[:a.start(1)]+'Diagram matematika Open Logic Project'+tag[a.end(1):]
            return tag
        text=re.sub(r'<img\b(?:"[^"]*"|[^">])*>',alternative,text,flags=re.S)
        text,n=re.subn(r'<sup\s+class="nicefrac">(.*?)</sup>\s*<mo\b[^>]*>(?:/|∕|&#x2215;|&#x002F;|&#47;)</mo>\s*<sub\s+class="nicefrac">(.*?)</sub>',lambda m:'<mfrac bevelled="true"><mrow>'+m.group(1)+'</mrow><mrow>'+m.group(2)+'</mrow></mfrac>',text,flags=re.S)
        repairs['nicefrac_presentation_fractions']=n
        # The one source-attested \iddots in OLP-0216 has no mathdots.4ht
        # mapping: TeX4ht emits three baseline punctuation dots. Restore its
        # exact Unicode ascending-diagonal operator, preserving the grouped
        # superscript structure. This is a symbol mapping, not a prose edit.
        if path.name=='jv-completech30.html':
            text,n=re.subn(r'<mrow\s+class="mathinner">\s*(?:<mo\b[^>]*>\.</mo>\s*){3}</mrow\s*>','<mo>⋰</mo>',text,flags=re.S)
            if n!=1:raise ValueError(f'Expected exactly one OLP-0216 ascending-ellipsis mapping, found {n}')
            repairs['source_iddots_to_unicode_U22F0']=n
        def named(m):
            if m.group(1) in {'amp','lt','gt','quot','apos'}:return m.group(0)
            decoded=html.unescape(m.group(0))
            if decoded==m.group(0):raise ValueError('Unknown HTML entity '+m.group(0))
            return ''.join('&#'+str(ord(c))+';' for c in decoded)
        text,n=re.subn(r'&([A-Za-z][A-Za-z0-9]+);',named,text);repairs['named_entities_visited']=n
        text,n=re.subn(r'&(?!#(?:x[0-9a-fA-F]+|[0-9]+);|amp;|lt;|gt;|quot;|apos;)',r'&amp;',text);repairs['bare_ampersands_escaped']=n
        text=text.replace('<span\u00a0class=','<span class=')
        etree.fromstring(text.encode(),etree.XMLParser(resolve_entities=False,no_network=True,huge_tree=True))
        path.write_text(text,encoding='utf-8')
        records.append({'file':path.name,'raw_sha256':hashlib.sha256(raw).hexdigest(),'strict_xml_sha256':hashlib.sha256(text.encode()).hexdigest(),'strict_xml':True,'repairs':repairs,'malformed_image_alternatives':alts})
    receipt.parent.mkdir(parents=True,exist_ok=True);receipt.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'strict_xml_documents':len(records),'malformed_alternatives':sum(len(r['malformed_image_alternatives']) for r in records)},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);a=p.parse_args();prepare(a.source,a.receipt)
