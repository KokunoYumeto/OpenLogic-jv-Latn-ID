"""Build the Javanese Open Logic Text from the editable sources."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys


def build(dest, chosen, native):
    root = Path(__file__).resolve().parent
    dest = dest.resolve()
    if dest.exists() or dest.is_relative_to(root):
        raise SystemExit('Choose a new output directory outside this folder.')
    if not native:
        import pymupdf
        if pymupdf.VersionBind != '1.26.6':
            raise SystemExit('Use PyMuPDF 1.26.6 or choose --native for a development PDF.')
    tree = dest / 'source'
    shutil.copytree(root / 'source', tree)
    locale = tree / 'locale' / 'jv'
    tags = [('AbbrevHash', 'a699128f'), ('Hash', 'a699128f273f258ed289b7219c29db3a037c4877'),
            ('AuthorDate', '2026-12-04'), ('Describe', 'a699128f'), ('Branch', 'master')]
    meta = locale / '.git' / 'gitHeadInfo.gin'
    meta.parent.mkdir()
    meta.write_bytes(''.join('\\def\\git'+k+'{'+v+'}\n' for k,v in tags).encode())
    env = dict(os.environ)
    for key in ['BIBINPUTS', 'BSTINPUTS']:
        env[key] = str(tree / 'bib') + os.pathsep + env.get(key, '')
    env.update(MIKTEX_ENABLE_INSTALLER='0', MIKTEX_DISABLE_INSTALLER='1', max_print_line='360')
    for target in chosen:
        folder = locale
        driver = 'open-logic-' + target
        if target in ('basics', 'sets'):
            folder = locale / 'content' / 'sets-functions-relations' / 'sets'
            driver = target
        name = driver + '-jv'
        def file(suffix):
            return folder / (name + suffix)
        def run(*cmd):
            print(name, cmd[0], flush=True)
            subprocess.run(cmd, check=True, env=env, cwd=folder)
        def state():
            return {ext: hashlib.sha256(file(ext).read_bytes()).digest()
                    for ext in ('.aux', '.bbl', '.toc', '.pcr', '.out', '.lof', '.lot')
                    if file(ext).is_file()}
        refs = None
        for _ in range(8):
            prev = state()
            run('pdflatex', '-no-shell-escape', '-recorder', '-halt-on-error', '-interaction=nonstopmode',
                '-file-line-error', '-synctex=0', '-jobname=' + name, driver + '.tex')
            aux = file('.aux').read_bytes()
            if b'\\bibdata{' in aux and b'\\citation{' in aux:
                cites = sorted(set(re.findall(rb'\\(?:bibdata|bibstyle|citation)\{([^}]+)}', aux)))
                if refs != cites:
                    run('bibtex', name)
                    refs = cites
                    continue
            if prev == state() and b'Rerun to get' not in file('.log').read_bytes():
                break
        else:
            raise RuntimeError('Unstable references in ' + name)
        if target == 'complete':
            run(sys.executable, '-B', 'tools/update_coverage.py', '--audit', name, '--out', str(dest / 'coverage.json'))
            coverage = json.loads((dest / 'coverage.json').read_bytes())
            if coverage['status'] != 'PASS':
                raise RuntimeError('The complete source list did not match the compiled book.')
        output = dest / (name + '.pdf')
        if native:
            shutil.copyfile(file('.pdf'), output)
        else:
            run(sys.executable, '-B', str(root / 'pdf-links' / ('debug' if target == 'debug' else '') / 'links.py'), str(file('.pdf')), str(output))
        print('PDF', output, flush=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--out', type=Path, required=True)
    cli.add_argument('--native', action='store_true', help='Use the PDF links created by pdfTeX.')
    cli.add_argument('targets', choices=['complete', 'basics', 'sets', 'debug'], nargs='+')
    args = cli.parse_args()
    build(args.out, args.targets, args.native)
