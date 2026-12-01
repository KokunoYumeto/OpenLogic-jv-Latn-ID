#!/usr/bin/env python3
"""Create a build-only EPUB overlay from the attached Javanese edition."""
from pathlib import Path
import argparse, hashlib, json, re, shutil

def prepare(tree: Path, overlay: Path):
    if overlay.exists():
        raise ValueError('A fresh overlay directory is required: '+str(overlay))
    shutil.copytree(tree, overlay)
    edition = overlay / 'edition'
    for p in edition.iterdir():
        if p.suffix in {'.aux','.bbl','.blg','.toc','.out','.thm','.log','.xref','.lg','.idv','.dvi','.4ct','.4tc','.tmp'}:
            p.unlink()
    master = edition / 'jv-complete.tex'
    text = master.read_text(encoding='utf-8-sig')
    text = r'\ifdefined\partokencontext\partokencontext=0\relax\fi'+'\n'+text
    hooks = '\n'+r'\input{proof_picture_hooks.tex}'+'\n'
    text = text.replace(r'\input{\olpath/sty/open-logic.sty}',r'\input{\olpath/sty/open-logic.sty}'+hooks)
    # Restore the normal exclamation catcode for TeX4ht's preamble parser;
    # OpenLogic's active token syntax is restored at document start.
    text = text.replace(r'\begin{document}',r'\catcode`\!=12\relax'+'\n'+r'\begin{document}'+'\n'+r'\catcode`\!=13\relax')
    old = 'déning GPT-6.0 Astra (OpenAI), mode ChatGPT Pro, tanggal 30 November 2026.'
    assert old in text
    text = text.replace(old, old + '''
Integrasi lan pamriksan déning Claude Opus 5.5 (Anthropic), upaya max.
EPUB v0.4.3 iki dibangun déning AI GPT-6 Astra Pro (OpenAI), mode ChatGPT Pro,
saka tèks v0.4.2 tanggal 30 November 2026. Setelan upaya nalar kanggo
pambangunan iki ora dicethakaké déning lingkungan panglakuné.
''')
    master.write_text(text,encoding='utf-8')
    records=[]
    for name in ['jv-complete-about.tex','jv-complete-body.tex']:
        p=edition/name; original=p.read_text(encoding='utf-8-sig');s=original
        units=[]
        def marker(m):
            unit=m.group(1); units.append(unit)
            return m.group(0)+'\n'+r'\ifdefined\HCode\HCode{<span id="unit-'+unit+r'" class="source-unit" data-source-unit="'+unit+r'"></span>}\fi'
        s=re.sub(r'^% BEGIN (OLP-\d{4})[^\n]*',marker,s,flags=re.M)
        maxwidth=len(re.findall(r'\\begin\{maxwidth\}',s))
        s=s.replace(r'\begin{maxwidth}','').replace(r'\end{maxwidth}','')
        # TeX4ht changes the caret catcode. xparse's preamble-defined t^
        # test then fails on !!^{token}, producing an undefined '^' token.
        # Expand only that shorthand into the very same public token macros.
        uppercase_tokens=[]
        def uppercase_token(m):
            article,key,plural=m.groups();uppercase_tokens.append({'key':key,'article':bool(article),'plural':bool(plural)})
            if article:return r'\Article{'+key+r'}~\printtoken{'+('p' if plural else 's')+'}{'+key+'}'
            return r'\printtoken{'+('P' if plural else 'S')+'}{'+key+'}'
        s=re.sub(r'!!\^(a)?\{([^{}]+)\}(s)?',uppercase_token,s)
        # Explicit braces leave the TeX math atom identical, but avoid the
        # TeX4ht script hook consuming only the macro token of its argument.
        s,n=re.subn(r'([_^])(\\[A-Za-z]+\{[^{}]*\})',r'\1{\2}',s)
        align_repairs=0
        def proof_alignment(m):
            nonlocal align_repairs
            block=m.group(0)
            if r'\DisplayProof' not in block:return block
            assert block.count(r'\DisplayProof')==2, 'Unexpected proof alignment'
            assert len(re.findall(r'^\s*\\\\\s*$',block,re.M))==1
            align_repairs+=1
            block=block.replace(r'\begin{align*}',r'\begin{center}').replace(r'\end{align*}',r'\end{center}')
            block=re.sub(r'^[ \t]*&[ \t]*\n','',block,flags=re.M)
            block=re.sub(r'^[ \t]*\\\\[ \t]*\n',lambda m:'\\par\n',block,flags=re.M)
            return block.replace('& \\Axiom','\\Axiom')
        s=re.sub(r'\\begin\{align\*\}.*?\\end\{align\*\}',proof_alignment,s,flags=re.S)
        final_script_repairs=s.count(r'R^\Sigma \Delta_1\Delta_2.')
        s=s.replace(r'R^\Sigma \Delta_1\Delta_2.',r'R^{\Sigma} \Delta_1\Delta_2.')
        # mathdots emits an internal mrow. Group its complete base before a
        # superscript so TeX4ht does not cross the mrow/msup closing tags.
        dot_script_groups=s.count(r'\iddots^{')
        s=s.replace(r'\iddots^{',r'{\iddots}^{')
        # These are text-mode tables with explicitly delimited cell formulas.
        # A surrounding display-math wrapper makes TeX4ht typeset its own
        # HTML attributes as formulas. A centered block preserves the table.
        s,display_tabulars=re.subn(r'\\\[\s*\\centering\s*(\\begin\{tabular\}.*?\\end\{tabular\})\s*\\\]',lambda m:r'\begin{center}'+m.group(1)+r'\end{center}',s,flags=re.S)
        p.write_text(s,encoding='utf-8')
        records.append({'source':'edition/'+name,'original_sha256':hashlib.sha256(original.encode()).hexdigest(),'overlay_sha256':hashlib.sha256(s.encode()).hexdigest(),'unit_ids':units,'maxwidth_unwrapped':maxwidth,'uppercase_token_expansions':uppercase_tokens,'math_script_groups':n,'proof_alignment_to_center':align_repairs,'final_script_groups':final_script_repairs,'dot_script_base_groups':dot_script_groups,'display_tabular_to_center':display_tabulars})
    cfg=r'''\Preamble{xhtml,mathml,2,fn-in,svg,charset=utf-8}
\Configure{VERSION}{}
\Configure{DOCTYPE}{\HCode{<!DOCTYPE html>}}
\Configure{HTML}{\HCode{<html xmlns="http://www.w3.org/1999/xhtml" lang="jv-Latn-ID" xml:lang="jv-Latn-ID">}}{\HCode{</html>}}
\begin{document}
\EndPreamble
'''
    (edition/'jv-epub.cfg').write_text(cfg,encoding='utf-8')
    (edition/'jv-complete.mk4').write_text('''package.loaded["domfilters.make4ht-mathmlfixes"] = dofile("make4ht-mathmlfixes.lua")
if mode == "post" then
  Make:add("jvpost", function() return 0 end)
  Make:jvpost()
  Make.no_dvi_process = true
elseif mode == "convert" then
  Make:add("jvconvert", function() return 0 end)
  Make:jvconvert()
else
Make:htlatex{latex_par="-jobname=jv-complete -halt-on-error"}
Make:bibtex()
Make:htlatex{latex_par="-jobname=jv-complete -halt-on-error"}
Make:bibtex()
Make:htlatex{latex_par="-jobname=jv-complete -halt-on-error"}
Make:htlatex{latex_par="-jobname=jv-complete -halt-on-error"}
end
''',encoding='utf-8')
    shutil.copy2(Path(__file__).with_name('make4ht-mathmlfixes.lua'),edition/'make4ht-mathmlfixes.lua')
    shutil.copy2(Path(__file__).with_name('proof_picture_hooks.tex'),edition/'proof_picture_hooks.tex')
    (overlay/'ADAPTER_RECEIPT.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({'units':sum(len(r['unit_ids']) for r in records),'overlay':str(overlay),'transforms':[{k:v for k,v in r.items() if k!='unit_ids'} for r in records]},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--tree',type=Path,required=True);p.add_argument('--overlay',type=Path,required=True);a=p.parse_args();prepare(a.tree,a.overlay)
