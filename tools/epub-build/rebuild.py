#!/usr/bin/env python3
"""Rebuild the full 722-unit Javanese EPUB from the supplied v0.4.2 tree."""
from pathlib import Path
import argparse, hashlib, json, os, re, shutil, subprocess, sys, time

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--tree',type=Path,required=True);ap.add_argument('--work',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--records',type=Path,required=True);ap.add_argument('--epubcheck',type=Path);a=ap.parse_args()
    here=Path(__file__).resolve().parent;tree=a.tree.resolve();work=a.work.resolve();out=a.output.resolve();records=a.records.resolve();records.mkdir(parents=True,exist_ok=True)
    if work.exists():raise SystemExit('Use a fresh --work directory for an independent rebuild.')
    env=os.environ.copy();env.update(SOURCE_DATE_EPOCH='1795996800',FORCE_SOURCE_DATE='1',TZ='UTC',LC_ALL='C.UTF-8')
    times=[]
    def run(command,cwd,log):
        start=time.monotonic()
        with log.open('w',encoding='utf-8') as f:r=subprocess.run([str(x) for x in command],cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
        times.append({'command':[str(x) for x in command],'seconds':round(time.monotonic()-start,3),'returncode':r.returncode})
        (records/'STAGE_TIMINGS.json').write_text(json.dumps(times,ensure_ascii=False,indent=2)+'\n')
        if r.returncode:raise RuntimeError('Build stage failed; see '+str(log))
    run([sys.executable,here/'prepare.py','--tree',tree,'--overlay',work],here,records/'prepare.log')
    shutil.copyfile(work/'ADAPTER_RECEIPT.json',records/'ADAPTER_RECEIPT.json')
    env['BSTINPUTS']=str(work/'upstream/bib')+os.pathsep
    run(['make4ht','-a','info','-u','-c','jv-epub.cfg','-f','xhtml-common_domfilters','jv-complete.tex','mathml,2,fn-in,svg'],work/'edition',records/'make4ht-console.log')
    texlog=(work/'edition/jv-complete.log').read_text(errors='replace')
    shutil.copyfile(work/'edition/jv-complete.log',records/'FINAL_TEX.log')
    if re.search(r'^!|Missing character:|(?:Reference|Citation).*undefined|Token .* undefined',texlog,re.M):raise RuntimeError('Final TeX log has an error, missing glyph, unresolved token or reference.')
    run([sys.executable,here/'predom.py','--source',work/'edition','--receipt',records/'PRE_DOM_XML.json'],here,records/'predom.log')
    run(['make4ht','-a','info','-m','post','-u','-c','jv-epub.cfg','-f','xhtml','jv-complete.tex','mathml,2,fn-in,svg'],work/'edition',records/'dom-postprocess.log')
    domlog=(records/'dom-postprocess.log').read_text(errors='replace')
    if 'HTML DOM parsing OK' in domlog or 'XML DOM parsing of ' in domlog:raise RuntimeError('The DOM pass must use strict XML; recovery parsing is forbidden.')
    run([sys.executable,here/'package.py','--source',work/'edition','--tree',tree,'--output',out,'--records',records],here,records/'package.log')
    run([sys.executable,here/'validate.py','--epub',out,'--tree',tree,'--output',records/'JAVANESE_AUDIT.json'],here,records/'own-validator.log')
    if a.epubcheck:
        report=out.with_suffix('.epubcheck.json')
        run(['java','-jar',a.epubcheck.resolve(),out,'--json',report],here,records/'epubcheck.log')
        checks=json.loads(report.read_text())
        diagnostics=[m for m in checks.get('messages',[]) if str(m.get('severity','')).upper() in {'FATAL','ERROR','WARNING'}]
        checker=checks.get('checker',{})
        if checker.get('checkerVersion')!='5.3.0':raise RuntimeError('EPUBCheck 5.3.0 is required.')
        if diagnostics or any(checker.get(key,0) for key in ['nFatal','nError','nWarning']):raise RuntimeError('EPUBCheck diagnostics remain.')
    (records/'REBUILD_TIMINGS.json').write_text(json.dumps(times,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'artifact':str(out),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'seconds':sum(r['seconds'] for r in times)},indent=2))

if __name__=='__main__':main()
