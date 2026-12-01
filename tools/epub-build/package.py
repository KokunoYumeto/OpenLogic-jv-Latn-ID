#!/usr/bin/env python3
"""Package the complete Javanese TeX4ht reader as deterministic EPUB 3."""
from __future__ import annotations
import argparse, collections, hashlib, html, json, mimetypes, posixpath, re, shutil, uuid, zipfile
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, unquote
from lxml import etree
import html5lib
from normalize import ensure_root_namespaces, repair_broken_less_than, normalize_generated_math, repair_epub_xhtml_structure, local_name
from repair_structures import repair_document_structures, repair_navigation_links, regenerate_part_tocs, repair_generated_toc_text
from visible_math_images import project_visible_math_images, CSS as IMAGE_MATH_CSS
from repair_spacing import SourceIndex, repair_math_spacing, repair_toc_math_spacing

X='http://www.w3.org/1999/xhtml';M='http://www.w3.org/1998/Math/MathML';S='http://www.w3.org/2000/svg';O='http://www.idpf.org/2007/opf';D='http://purl.org/dc/elements/1.1/';E='http://www.idpf.org/2007/ops';XML='http://www.w3.org/XML/1998/namespace'
TITLE='OpenLogic: Logika lan Landhesan Matematika'
LANG='jv-Latn-ID';FIXED=(2026,11,30,0,0,0)
XMLP=etree.XMLParser(resolve_entities=False,no_network=True,huge_tree=True)

def xml_bytes(root):
    return etree.tostring(root,encoding='UTF-8',xml_declaration=True,pretty_print=False)

def sha(data):return hashlib.sha256(data).hexdigest()

def text_of(root):
    def rec(n):
        if not isinstance(n.tag,str):return ''
        if local_name(n) in {'style','script','annotation'}:return ''
        return (n.text or '')+''.join(rec(c)+(c.tail or '') for c in n)
    return rec(root)

def clean_css(css):
    # These presentational TeX4ht properties are valid CSS; retain its typography.
    return css+'\nbody{max-width:52em;margin:auto;padding:1em;line-height:1.45} img{max-width:100%;height:auto} math[display="block"]{overflow-x:auto} .source-unit{display:inline} .center{text-align:center}\n'+IMAGE_MATH_CSS

def normalize_document(path, names, source_index=None):
    raw=path.read_bytes();s=raw.decode('utf-8');bad_alternatives=[]
    def image_alternative(m):
        tag=m.group(0)
        alt=re.search(r'\balt="([^"]*)"',tag,re.S)
        if not alt:return tag
        value=html.unescape(alt.group(1))
        bad=any(ord(c)<32 and c not in '\t\r\n' for c in value)
        for entity in re.finditer(r'&#(?:x([0-9a-fA-F]+)|([0-9]+));?',alt.group(1)):
            cp=int(entity.group(1),16) if entity.group(1) else int(entity.group(2))
            if cp not in {9,10,13} and (cp<32 or cp>0x10ffff or 0xd800<=cp<=0xdfff):bad=True
        for marker in re.finditer(r'&#',alt.group(1)):
            if not re.match(r'&#(?:x[0-9a-fA-F]+|[0-9]+);',alt.group(1)[marker.start():]):bad=True
        if not bad:return tag
        source=re.search(r'\bsrc="([^"]*)"',tag)
        bad_alternatives.append({'src':source.group(1) if source else '', 'old_alt':alt.group(1), 'old_alt_sha256':sha(alt.group(1).encode())})
        return tag[:alt.start(1)]+'Diagram matematika Open Logic Project'+tag[alt.end(1):]
    s=re.sub(r'<img\b(?:"[^"]*"|[^">])*>',image_alternative,s,flags=re.S)
    # A literal NBSP between an element name and class is a converter markup defect.
    s=s.replace('<span\u00a0class=','<span class=')
    # Non-XML HTML named entities are losslessly expanded before strict parsing.
    s=re.sub(r'&([A-Za-z][A-Za-z0-9]+);',lambda m:m.group(0) if m.group(1) in {'amp','lt','gt','quot','apos'} else html.unescape(m.group(0)),s)
    parse_mode='xml'
    try:root=etree.fromstring(s.encode(),XMLP)
    except etree.XMLSyntaxError:
        parse_mode='html5';root=html5lib.parse(s,treebuilder='lxml',namespaceHTMLElements=True).getroot()
    root=ensure_root_namespaces(root);repairs={}
    raw_mathml_roots=len(re.findall(r'<(?:[A-Za-z_][\w.-]*:)?math\b',s))
    parsed_mathml_roots=len(root.findall('.//{'+M+'}math'))
    repairs['broken_less_than']=repair_broken_less_than(root)
    # Baseline after this one bounded repair; it must never waive a separate
    # text change elsewhere in the same chapter.
    before=''.join(text_of(root.find('{'+X+'}body')).split())
    repairs.update(normalize_generated_math(root));repairs.update(repair_epub_xhtml_structure(root))
    spacing=repair_math_spacing(root,source_index,path.name) if source_index is not None else {}
    # One source-attested text label was encoded as a single mathematical
    # italic identifier. Permit only its uniquely witnessed NFKC-equivalent
    # spelling change; every other non-whitespace code point remains exact.
    token_projections=spacing.get('token_projections',[])
    for projection in token_projections:
        old=projection['old_nonspace_tokens'];new=projection['new_nonspace_tokens']
        if not projection['nfkc_tokens_preserved'] or before.count(old)!=1:
            raise ValueError('Text-label projection is not uniquely receipt-bound: '+str(path))
        before=before.replace(old,new,1)
    spacing['input_html_sha256']=sha(raw)
    image_math=project_visible_math_images(root);repairs.update(image_math['counts'])
    repairs.update(repair_document_structures(root))
    for n in root.xpath('.//x:span',namespaces={'x':X}):
        if ''.join(n.itertext()) in {'prfSC','prfND'} and (n.tail or '').startswith('kanggo'):
            n.tail=' '+n.tail;repairs['source_code_word_boundary_restored']=repairs.get('source_code_word_boundary_restored',0)+1
    root.set('lang',LANG);root.set('{'+XML+'}lang',LANG)
    head=root.find('{'+X+'}head');body=root.find('{'+X+'}body')
    assert head is not None and body is not None,path
    title=head.find('{'+X+'}title')
    if title is None:title=etree.SubElement(head,'{'+X+'}title')
    if not ''.join(title.itertext()).strip():title.text=TITLE
    # HTML4 layout attributes are translated to CSS; all child content remains.
    for n in list(root.iter()):
        if not isinstance(n.tag,str):continue
        ns=etree.QName(n).namespace;tag=local_name(n)
        if ns==X:
            if tag in {'script','iframe','object','embed'}:raise ValueError('Active content '+str(path))
            if tag=='center':n.tag='{'+X+'}div';n.set('class',(n.get('class','')+' center').strip())
            if tag=='font':n.tag='{'+X+'}span'
            styles=[]
            for attr,css in [('align','text-align'),('valign','vertical-align'),('bgcolor','background-color')]:
                if attr in n.attrib:styles.append(css+':'+n.attrib.pop(attr))
            for attr in ['border','cellspacing','cellpadding','rules','frame','size','face','color']:
                if attr in n.attrib:
                    value=n.attrib.pop(attr)
                    if attr=='color':styles.append('color:'+value)
            for attr in ['width','height']:
                if attr in n.attrib and tag not in {'img','canvas','video'}:
                    value=n.attrib.pop(attr);styles.append(attr+':'+value+('px' if value.isdigit() else ''))
            if styles:n.set('style',(n.get('style','').rstrip(';')+';'+';'.join(styles)).strip(';'))
            if tag=='a' and 'name' in n.attrib:
                value=n.attrib.pop('name')
                if not n.get('id'):n.set('id',value)
            if tag=='img' and n.get('alt') is None:n.set('alt','Diagram Open Logic Project')
        for attr in ['href','src','{http://www.w3.org/1999/xlink}href']:
            value=n.get(attr)
            if not value:continue
            split=urlsplit(value)
            if split.scheme or split.netloc:continue
            target=unquote(split.path)
            if target in names:n.set(attr,urlunsplit(('', '', names[target],split.query,split.fragment)))
    # Preserve every anchor; duplicate generated anchors keep the first identity.
    ids=set();duplicates=[]
    for n in root.iter():
        if not isinstance(n.tag,str) or not n.get('id'):continue
        old=n.get('id');v=old;k=1
        while v in ids:k+=1;v=old+'-duplicate-'+str(k)
        if v!=old:n.set('id',v);duplicates.append({'original':old,'new':v})
        ids.add(v)
    headings=[]
    for i,n in enumerate(body.xpath('.//*[self::x:h1 or self::x:h2 or self::x:h3]',namespaces={'x':X}),1):
        if not n.get('id'):
            candidate='heading-'+str(i);suffix=1
            while candidate in ids:suffix+=1;candidate='heading-'+str(i)+'-'+str(suffix)
            n.set('id',candidate);ids.add(candidate)
        label=' '.join(text_of(n).split())
        if label:headings.append({'level':int(local_name(n)[1:]),'anchor':n.get('id'),'label':label,'class':n.get('class','')})
    after=''.join(text_of(body).split())
    if before!=after:raise ValueError('Normalization changed visible tokens: '+str(path))
    return root,{'file':names[path.name],'parse_mode':parse_mode,'repairs':repairs,'spacing':spacing,'visible_math_images':image_math,'duplicate_ids':duplicates,'malformed_image_alternatives':bad_alternatives,'visible_tokens_preserved':before==after,'receipt_bound_unicode_projections':len(token_projections),'headings':headings,'raw_mathml_roots':raw_mathml_roots,'parsed_mathml_roots':parsed_mathml_roots,'mathml':len(root.findall('.//{'+M+'}math'))}

def spine_order(source, paths, parsed):
    # TeX4ht increments xN for each split document. Reused mathematical
    # alignments can carry inherited xN ids, so the minimum id is not the
    # document's position. Its first structural heading identifies the page.
    def order(path):
        if path.name=='jv-complete.html':return (0,path.name)
        root=parsed[path.name]
        for heading in root.xpath('.//*[self::x:h1 or self::x:h2 or self::x:h3]',namespaces={'x':X}):
            for n in heading.iter():
                if isinstance(n.tag,str):
                    m=re.match(r'x(\d+)-',n.get('id',''))
                    if m:return (int(m.group(1)),path.name)
        vals=[]
        for n in root.iter():
            if isinstance(n.tag,str):
                m=re.match(r'x(\d+)-',n.get('id',''))
                if m:vals.append(int(m.group(1)))
        if vals:return (collections.Counter(vals).most_common(1)[0][0],path.name)
        raise ValueError('No converter document index for '+path.name)
    return sorted(paths,key=order)

def package(source:Path, tree:Path, dest:Path, records:Path):
    records.mkdir(parents=True,exist_ok=True)
    paths=sorted(source.glob('jv-complete*.html'))
    assert paths,'No complete reader HTML'
    names={p.name:p.stem+'.xhtml' for p in paths}
    assets={p.name:p.name for p in source.iterdir() if p.suffix.lower() in {'.svg','.png','.jpg','.jpeg','.gif','.css'}}
    names.update(assets)
    parsed={};reports={};members={}
    source_index=SourceIndex(source)
    for p in paths:
        parsed[p.name],reports[p.name]=normalize_document(p,names,source_index)
    (records/'SPACING_NORMALIZATION.json').write_text(json.dumps([{'file':names[p.name],**reports[p.name]['spacing']} for p in paths],ensure_ascii=False,indent=2)+'\n')
    (records/'SPACING_SOURCE_INDEX.json').write_text(json.dumps({'source':source_index.files,'native_sources':source_index.native_sources,'method':'Exact conversion-overlay lines, complete macro/environment argument ranges, source literal/token prefix, source whitespace; no inferred prose.'},ensure_ascii=False,indent=2)+'\n')
    if any(reports[p.name]['spacing']['unresolved'] for p in paths):
        raise ValueError('Unresolved source-attested math spacing; see SPACING_NORMALIZATION.json')
    ordered=spine_order(source,paths,parsed)
    local_toc_repairs=regenerate_part_tocs(parsed,ordered,names)
    (records/'PART_TOC_NORMALIZATION.json').write_text(json.dumps(local_toc_repairs,ensure_ascii=False,indent=2)+'\n')
    toc_text_repairs=repair_generated_toc_text(parsed,names)
    (records/'TOC_TEXT_NORMALIZATION.json').write_text(json.dumps(toc_text_repairs,ensure_ascii=False,indent=2)+'\n')
    toc_spacing=repair_toc_math_spacing(parsed,names)
    (records/'TOC_SPACING_NORMALIZATION.json').write_text(json.dumps(toc_spacing,ensure_ascii=False,indent=2)+'\n')
    if toc_spacing['unresolved']:raise ValueError('Unresolved copied TOC math spacing')
    for path in ordered:
        reports[path.name]['mathml_before_local_toc']=reports[path.name]['mathml']
        reports[path.name]['mathml']=len(parsed[path.name].findall('.//{'+M+'}math'))
    navigation_repairs=repair_navigation_links(parsed,names)
    (records/'LINK_NORMALIZATION.json').write_text(json.dumps(navigation_repairs,ensure_ascii=False,indent=2)+'\n')
    expected=[]
    for n in ['jv-complete-about.tex','jv-complete-body.tex']:
        expected+=re.findall(r'^% BEGIN (OLP-\d{4})', (tree/'edition'/n).read_text(),re.M)
    observed=[];unit_map=[]
    for p in ordered:
        for n in parsed[p.name].xpath('.//*[@data-source-unit]'):
            observed.append(n.get('data-source-unit'));unit_map.append({'unit':n.get('data-source-unit'),'file':'OEBPS/'+names[p.name],'anchor':n.get('id')})
    assert observed==expected,('Unit order mismatch',len(observed),len(expected))
    assert len(observed)==len(set(observed))==722
    for p in ordered:members['OEBPS/'+names[p.name]]=xml_bytes(parsed[p.name])
    used_assets=set()
    for root in parsed.values():
        for n in root.xpath('.//*[@src or @href or @l:href]',namespaces={'l':'http://www.w3.org/1999/xlink'}):
            for attr in ['src','href','{http://www.w3.org/1999/xlink}href']:
                val=n.get(attr,'');s=urlsplit(val)
                if not s.scheme and not s.netloc and s.path in assets:used_assets.add(s.path)
    for n in sorted(used_assets):
        p=source/n
        if p.suffix=='.css':members['OEBPS/'+n]=clean_css(p.read_text()).encode()
        else:members['OEBPS/'+n]=p.read_bytes()
    nav=etree.Element('{'+X+'}html',nsmap={None:X,'epub':E});nav.set('lang',LANG);nav.set('{'+XML+'}lang',LANG)
    head=etree.SubElement(nav,'{'+X+'}head');etree.SubElement(head,'{'+X+'}title').text='Daftar Isi'
    body=etree.SubElement(nav,'{'+X+'}body');toc=etree.SubElement(body,'{'+X+'}nav',{'{'+E+'}type':'toc','id':'toc'});etree.SubElement(toc,'{'+X+'}h1').text='Daftar Isi';ol=etree.SubElement(toc,'{'+X+'}ol')
    for p in ordered:
        hs=reports[p.name]['headings']
        li=etree.SubElement(ol,'{'+X+'}li');a=etree.SubElement(li,'{'+X+'}a',href=names[p.name]+('#'+hs[0]['anchor'] if hs else ''));a.text=hs[0]['label'] if hs else (TITLE if p.name=='jv-complete.html' else p.stem)
        if len(hs)>1:
            sub=etree.SubElement(li,'{'+X+'}ol')
            for h in hs[1:]:sl=etree.SubElement(sub,'{'+X+'}li');etree.SubElement(sl,'{'+X+'}a',href=names[p.name]+'#'+h['anchor']).text=h['label']
    members['OEBPS/nav.xhtml']=xml_bytes(nav)
    opf=etree.Element('{'+O+'}package',nsmap={None:O,'dc':D},version='3.0',attrib={'unique-identifier':'pub-id','{'+XML+'}lang':LANG})
    meta=etree.SubElement(opf,'{'+O+'}metadata');etree.SubElement(meta,'{'+D+'}identifier',id='pub-id').text='urn:uuid:'+str(uuid.uuid5(uuid.NAMESPACE_URL,'openlogic-jv-v0.4.3-20261130'))
    for key,value in [('title',TITLE),('language',LANG),('creator','Open Logic Project'),('contributor','Terjemahan diprodhuksi AI OpenAI Codex: GPT-5.6 Sol, GPT-6 Sol, GPT-6.1 Sol; upaya Ultra. Owah-owahan 30 November: GPT-6.0 Astra (OpenAI), mode ChatGPT Pro. Integrasi: Claude Opus 5.5 (Anthropic), effort max. EPUB dibangun AI GPT-6 Astra Pro (OpenAI), mode ChatGPT Pro; upaya nalar ora dicethakaké.'),('rights','Creative Commons Attribution 4.0 International. Komponen kanthi lisènsi kapisah manut kabar lisènsiné dhéwé.'),('source','OpenLogic@2e19d095; 154 koreksi kang diusulaké 29 November 2026; tèks Javanese v0.4.2 tanggal 30 November 2026.'),('description','Wacan kumulatif Basa Jawa aksara Latin, 722 berkas sumber; EPUB v0.4.3 saka tèks v0.4.2.')]:etree.SubElement(meta,'{'+D+'}'+key).text=value
    etree.SubElement(meta,'{'+O+'}meta',property='dcterms:modified').text='2026-11-30T00:00:00Z'
    manifest=etree.SubElement(opf,'{'+O+'}manifest');spine=etree.SubElement(opf,'{'+O+'}spine')
    for i,p in enumerate(ordered,1):
        item=etree.SubElement(manifest,'{'+O+'}item',id='doc-'+str(i),href=names[p.name],attrib={'media-type':'application/xhtml+xml'})
        props=[]
        if reports[p.name]['mathml']:props.append('mathml')
        if parsed[p.name].findall('.//{'+S+'}svg'):props.append('svg')
        if props:item.set('properties',' '.join(props))
        etree.SubElement(spine,'{'+O+'}itemref',idref='doc-'+str(i))
    etree.SubElement(manifest,'{'+O+'}item',id='nav',href='nav.xhtml',attrib={'media-type':'application/xhtml+xml','properties':'nav'})
    for i,n in enumerate(sorted(used_assets),1):etree.SubElement(manifest,'{'+O+'}item',id='asset-'+str(i),href=n,attrib={'media-type':{'.svg':'image/svg+xml','.css':'text/css','.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg','.gif':'image/gif'}[Path(n).suffix.lower()]})
    members['OEBPS/package.opf']=xml_bytes(opf)
    members['META-INF/container.xml']=b'<?xml version="1.0" encoding="utf-8"?><container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0"><rootfiles><rootfile full-path="OEBPS/package.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'
    members['mimetype']=b'application/epub+zip'
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(dest,'w') as z:
        for n in ['mimetype']+sorted(k for k in members if k!='mimetype'):
            info=zipfile.ZipInfo(n,FIXED);info.create_system=3;info.external_attr=0o100644<<16;info.compress_type=zipfile.ZIP_STORED if n=='mimetype' else zipfile.ZIP_DEFLATED;z.writestr(info,members[n],compresslevel=9)
    (records/'UNIT_MAP.json').write_text(json.dumps(unit_map,ensure_ascii=False,indent=2)+'\n')
    (records/'DOM_NORMALIZATION.json').write_text(json.dumps([reports[p.name] for p in ordered],ensure_ascii=False,indent=2)+'\n')
    result={'artifact':dest.name,'bytes':dest.stat().st_size,'sha256':sha(dest.read_bytes()),'source_units':len(observed),'spine_documents':len(ordered),'mathml':sum(r['mathml'] for r in reports.values()),'svg_resources':sum(n.endswith('.svg') for n in used_assets),'zip_time':FIXED,'modified':'2026-11-30T00:00:00Z'}
    (records/'PACKAGE_RECEIPT.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--tree',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--records',type=Path,required=True);a=p.parse_args();package(a.source,a.tree,a.output,a.records)
