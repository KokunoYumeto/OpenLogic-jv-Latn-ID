#!/usr/bin/env python3
"""Restore source-attested spaces lost at inline MathML boundaries.

The converter infers spaces from DVI positions.  An inline mathematical box
can suppress a real following TeX space.  This adapter uses the converter's
``<!-- l. N -->`` comments and the exact conversion-overlay source, never a
list of guessed Javanese words or a CSS margin.  It changes whitespace only.
"""
from __future__ import annotations
import argparse
import bisect
import collections
import hashlib
import json
import re
import unicodedata
from urllib.parse import urlsplit, unquote
from pathlib import Path
from lxml import etree

M = 'http://www.w3.org/1998/Math/MathML'
X = 'http://www.w3.org/1999/xhtml'
BLOCKS = {'html', 'head', 'body', 'div', 'p', 'section', 'article', 'aside',
          'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'dt', 'dd', 'td', 'th',
          'tr', 'table', 'ol', 'ul', 'dl', 'blockquote', 'figure', 'pre', 'br'}
STYLES = {'emph', 'textit', 'textbf', 'textrm', 'texttt', 'textsf', 'textsl',
          'textup', 'textsc', 'underline', 'mbox', 'texorpdfstring'}
INVISIBLE = {'label', 'index', 'hypertarget', 'protect', 'relax', 'allowbreak'}

def local(n):
    return etree.QName(n).localname if isinstance(n.tag, str) else ''

def canon(s):
    return unicodedata.normalize('NFKC', s).replace('\u2019', "'")

def word(s):
    m = re.match(r'[^\W_]+', canon(s), re.UNICODE)
    return m.group(0) if m else ''

def balanced(s, p):
    if p >= len(s) or s[p] != '{':
        return None
    start = p
    depth = 0
    while p < len(s):
        if s[p] == '%':
            p = skip_comment(s, p)
            continue
        if s[p] == '\\':
            p += 2
            continue
        if s[p] == '{': depth += 1
        elif s[p] == '}':
            depth -= 1
            if not depth: return s[start+1:p], p+1
        p += 1
    return None

def skip_comment(s, p):
    q = s.find('\n', p)
    if q < 0: return len(s)
    q += 1
    # TeX ignores leading blanks of a new physical input line.
    while q < len(s) and s[q] in ' \t': q += 1
    return q

def expand_localized_literal(s, tokens):
    def short(m):
        upper, article, key, suffix = m.groups()
        key = ' '.join(key.split())
        form = 'd' if suffix == 'd' else 'p' if suffix == 's' else 's'
        if (form, key) not in tokens: return m.group(0)
        value = tokens[form, key]
        if article: value = tokens.get(('a', key), '')+' '+value
        value = value.lstrip()
        if upper: value = value[:1].upper()+value[1:]
        return value
    s = re.sub(r'!!(\^)?(a)?\{([^{}]+)\}([sd])?', short, s)
    def native(m):
        form, key = m.groups()
        key = ' '.join(key.split())
        if (form.lower(), key) not in tokens: return m.group(0)
        value = tokens[form.lower(), key]
        return value[:1].upper()+value[1:] if form.isupper() else value
    return re.sub(r'\\printtoken\{([a-zA-Z])\}\{([^{}]+)\}', native, s)

def source_following(s, p, tokens=None, tags=None, depth=0):
    """Read only provable glue and transparent groups after a math span."""
    gap = ''
    gap_start = p
    while p < len(s):
        if s[p] == '%':
            p = skip_comment(s, p)
        elif s[p] in ' \t\r\n':
            gap = gap or ' '
            p += 1
        elif s[p] == '~':
            gap = '\u00a0'
            p += 1
        elif s.startswith('\\ ', p):
            gap = '\u00a0'
            p += 2
        elif s[p] == '}':
            p += 1
        elif s.startswith('{}', p):
            p += 2
        else:
            break
    # A style macro changes presentation but not the next literal word.
    for _ in range(8):
        m = re.match(r'\\([A-Za-z]+)\*?', s[p:p+100])
        if not m: break
        name = m.group(1)
        q = p + m.end()
        while q < len(s) and s[q].isspace(): q += 1
        if name in STYLES and q < len(s) and s[q] == '{':
            p = q + 1
            while p < len(s) and s[p].isspace(): p += 1
            continue
        if name in INVISIBLE:
            if q < len(s) and s[q] == '{':
                a = balanced(s, q)
                if not a: break
                p = a[1]
            else:
                p = q
            # Blank after a control word alone is a terminator, not glue.
            while p < len(s) and s[p].isspace():
                gap = gap or ' '
                p += 1
            continue
        break
    conditional = None
    if tags is not None and depth < 8 and s.startswith('\\iftag', p):
        q = whitespace(s, p+6)
        args = []
        for _ in range(3):
            arg = balanced(s, q)
            if arg is None: break
            args.append((arg[0], q+1, arg[1]-1))
            q = whitespace(s, arg[1])
        if len(args) == 3:
            keys = [k.strip() for k in args[0][0].split(',')]
            if all(k in tags for k in keys):
                chosen = 1 if any(tags[k] for k in keys) else 2
                branch = args[chosen]
                child = source_following(s, branch[1], tokens, tags, depth+1)
                if child['following_offset'] < branch[2]:
                    child['gap'] = gap or child['gap']
                    child['conditional'] = {'tags': keys, 'selected_argument': chosen+1,
                                            'branch_start': branch[1], 'branch_end': branch[2]}
                    child['boundary_source'] = s[gap_start:child['following_offset']+100]
                    return child
    literal = s[p:p+160]
    if tokens is not None: literal = expand_localized_literal(literal, tokens)
    return {'gap': gap, 'word': word(literal), 'following_offset': p,
            'following_literal': literal,
            'boundary_source': s[gap_start:min(len(s), p+100)]}

def whitespace(s, p):
    while p < len(s):
        if s[p].isspace(): p += 1
        elif s[p] == '%': p = skip_comment(s, p)
        else: break
    return p

def localized_tokens(edition):
    tokens = {}
    for basename in ('jv-localization.sty', 'jv-complete-localization.sty'):
        s = (edition/basename).read_text()
        for m in re.finditer(r'\\(settexttoken|definetoken)\b', s):
            args = []; p = m.end()
            for _ in range(3):
                result = balanced(s, whitespace(s, p))
                if result is None: break
                value, p = result; args.append(value)
            if len(args) != 3: continue
            a, b, c = args
            if m.group(1) == 'settexttoken': tokens['s', a] = b; tokens['p', a] = c
            else: tokens[a, b] = c
        for m in re.finditer(r'\\forcsvlist\{\\Jv(Empty|Count)Article\}\{([^}]+)\}', s):
            for key in m.group(2).split(','):
                tokens['a', key.strip()] = '' if m.group(1) == 'Empty' else 'salah siji'
    return tokens

def literal_prefix(s):
    """The literal portion can disambiguate same-line repeated first words."""
    s = canon(s).replace('~', ' ')
    m = re.match(r'[\w\s,;:.!?\-\u2014\u2013\u2018\u2019\u201c\u201d]*', s)
    return ' '.join(m.group(0).split()) if m else ''

class SourceIndex:
    def __init__(self, edition):
        self.edition = Path(edition)
        self.files = []
        self.by_line = collections.defaultdict(list)
        self.units = {}
        self.ancestors = {}
        self.items = []
        self.span_keys = set()
        self.tokens = localized_tokens(self.edition)
        self.tags = {}
        native_paths = [self.edition.parent/'upstream/open-logic-config.sty',
                        self.edition/'jv-localization.sty',
                        self.edition/'jv-complete-localization.sty']
        self.native_sources = []
        self.native_math_macros = {}
        for path in native_paths:
            raw = path.read_bytes()
            self.native_sources.append({'file': str(path.relative_to(self.edition.parent)),
                                        'sha256': hashlib.sha256(raw).hexdigest()})
            s = re.sub(r'(?<!\\)%[^\n]*', '', raw.decode())
            for m in re.finditer(r'\\tag(true|false)\{([^}]+)\}', s):
                for key in m.group(2).split(','):
                    key = key.strip()
                    self.tags[key] = m.group(1) == 'true'
                    self.tags['not'+key] = m.group(1) != 'true'
            for m in re.finditer(r'\\DeclareDocumentMacro\s+\\(Cut|FalseCl|FalseInt)\b', s):
                arg = balanced(s, whitespace(s, m.end()))
                if arg is not None and arg[0].lstrip().startswith('\\ensuremath'):
                    self.native_math_macros[m.group(1)] = arg[0]
        for basename in ('jv-complete-about.tex', 'jv-complete-body.tex'):
            path = self.edition / basename
            text = path.read_text()
            starts = [0] + [m.end() for m in re.finditer('\n', text)]
            stack = []
            line_units = {}
            for line, content in enumerate(text.splitlines(), 1):
                m = re.match(r'% BEGIN (OLP-\d{4})', content)
                if m:
                    stack.append(m.group(1))
                    self.ancestors[m.group(1)] = tuple(stack)
                line_units[line] = tuple(stack)
                m = re.match(r'% END (OLP-\d{4})', content)
                if m and stack and stack[-1] == m.group(1): stack.pop()
            self.units[basename] = line_units
            info = {'file': basename, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                    'bytes': path.stat().st_size, 'indexed_source_spans': 0}
            self.files.append(info)
            p = 0
            opener = None
            delimiter = ''
            while p < len(text):
                c = text[p]
                if c == '%':
                    q = text.find('\n', p)
                    p = len(text) if q < 0 else q+1
                    continue
                if c == '\\':
                    textual = re.match(r'\\(?:text|textrm|textnormal|textup|mbox)\b', text[p:p+32])
                    if textual:
                        arg = balanced(text, whitespace(text, p+textual.end()))
                        if arg is not None:
                            # Inner dollar math belongs to the text-mode
                            # argument, not to an enclosing dollar formula.
                            # Its own spans are indexed in the pass below.
                            p = arg[1]
                            continue
                    if text.startswith('\\verb', p):
                        q = p+5
                        if q < len(text) and text[q] == '*': q += 1
                        if q < len(text) and not text[q].isalpha():
                            end = text.find(text[q], q+1)
                            if end >= 0: p = end+1; continue
                    if text.startswith('\\(', p) and opener is None:
                        opener, delimiter = p, '\\('
                        p += 2
                        continue
                    if text.startswith('\\)', p) and delimiter == '\\(':
                        self._add(text, starts, line_units, basename, opener, p+2, info)
                        opener, delimiter = None, ''
                        p += 2
                        continue
                    p += 2
                    continue
                if c == '$':
                    double = text.startswith('$$', p)
                    this = '$$' if double else '$'
                    if opener is None:
                        opener, delimiter = p, this
                    elif delimiter == this:
                        if this == '$': self._add(text, starts, line_units, basename, opener, p+1, info)
                        opener, delimiter = None, ''
                    p += len(this)
                    continue
                p += 1
            # A native localized token may end in inline math (lambda). Its
            # following source boundary is the end of that token invocation.
            for match in re.finditer(r'!!(?:\^)?(?:a)?\{[^{}]+\}[sd]?|\\printtoken\{[a-zA-Z]\}\{[^{}]+\}', text):
                expanded = expand_localized_literal(match.group(), self.tokens)
                ending = re.search(r'(?<!\\)\$[^$]+(?<!\\)\$$', expanded)
                if ending:
                    self._add(text, starts, line_units, basename, match.start(), match.end(), info,
                              {'kind': 'native-token-ending-in-math',
                               'expanded_native_token': expanded,
                               'ending_math': ending.group()})
            # These three native macros are zero-argument \def wrappers.
            # Their source-written separating blank is consumed as a control
            # word terminator. Decision D014 authorizes explicit reader word
            # separation, separately from loss of genuine TeX glue.
            for match in re.finditer(r'\\(Cut|FalseCl|FalseInt)\b', text):
                name = match.group(1)
                if name in self.native_math_macros and text[match.end():match.end()+1].isspace():
                    self._add(text, starts, line_units, basename, match.start(), match.end(), info,
                              {'kind': 'macro-terminator-separation',
                               'native_definition': self.native_math_macros[name],
                               'decision': 'D014'})
            for match in re.finditer(r'\\(text|textrm|textnormal|textup|mbox)\b', text):
                opening = whitespace(text, match.end())
                arg = balanced(text, opening)
                if arg is None: continue
                value, end = arg
                # A text-mode argument can contain independent inline math
                # even when the whole command is nested in another formula.
                for inner in re.finditer(r'(?<!\\)\$(?!\$)(?:\\.|[^$])*?(?<!\\)\$', value, re.S):
                    a = opening+1+inner.start(); b = opening+1+inner.end()
                    self._add(text, starts, line_units, basename, a, b, info,
                              {'kind': 'inline-math-in-text-argument'})
                literal = expand_localized_literal(value, self.tokens)
                # Only literal, complete text containers can authorize edge
                # repair; mixed math/text containers are handled separately.
                if any(c in literal for c in '$\\{}'): continue
                if not literal.strip(): continue
                self._add(text, starts, line_units, basename, match.start(), end, info,
                          {'kind': 'math-text-container', 'text_source': value,
                           'literal_text': literal, 'tex_text_command': match.group(1),
                           'leading_space': bool(literal and (literal[0].isspace() or literal[0] == '~')),
                           'trailing_space': bool(literal and (literal[-1].isspace() or literal[-1] == '~'))})
            # TeX reads complete macro arguments before expanding them.  Its
            # inputlineno therefore points to the last argument's closing
            # line, even for math physically earlier in that argument.
            macros = {'iftag': 3, 'iftoggle': 3, 'tagitem': 3,
                      'oliflabeldef': 3, 'footnote': 1, 'footnotetext': 1,
                      'emph': 1, 'textit': 1, 'textbf': 1, 'texttt': 1,
                      'text': 1, 'textrm': 1, 'textnormal': 1, 'textup': 1, 'mbox': 1,
                      'section': 1, 'subsection': 1, 'chapter': 1,
                      'olsection': 1, 'olchapter': 1, 'title': 1}
            fileitems = sorted((v for v in self.items if v['file'] == basename), key=lambda v: v['start'])
            offsets = [v['start'] for v in fileitems]
            for match in re.finditer(r'\\('+'|'.join(macros)+r')\b\*?', text):
                q = whitespace(text, match.end())
                if q < len(text) and text[q] == '[':
                    end = text.find(']', q+1)
                    if end < 0: continue
                    q = whitespace(text, end+1)
                valid = True
                for _ in range(macros[match.group(1)]):
                    start = q
                    q = whitespace(text, q)
                    blank = re.search(r'\n[ \t\r]*\n', text[start:q])
                    if blank:
                        # A blank physical input line is the unbraced \par
                        # token, not ignorable argument-leading whitespace.
                        end = start + blank.end()
                        q = end
                        continue
                    arg = balanced(text, q)
                    if arg is None:
                        # A TeX argument may be a single unbraced token.
                        token = re.match(r'\\[A-Za-z@]+|\\.|.', text[q:q+100], re.S)
                        if token is None: valid = False; break
                        end = q + token.end()
                    else:
                        end = arg[1]
                    q = end
                if not valid: continue
                line = bisect.bisect_right(starts, end-1)
                lo = bisect.bisect_left(offsets, match.start())
                hi = bisect.bisect_left(offsets, end)
                for item in fileitems[lo:hi]:
                    if item['end'] <= end and item not in self.by_line[line]:
                        self.by_line[line].append(item)
            # AMS alignment environments collect their complete body before
            # expansion; ordinary \[ displays report their opening line.
            # Bind inner text/math boundaries to both proven delimiter lines.
            env_stack = []
            pattern = re.compile(r'(?<!\\)(?:\\(begin|end)\{(align\*?|alignat\*?|gather\*?|multline\*?|equation\*?)\}|\\\[|\\\])')
            for match in pattern.finditer(text):
                if match.group() == '\\[' or match.group(1) == 'begin':
                    env_stack.append((match.group(2) or '[', match.start(), match.end()))
                    continue
                expected = match.group(2) or '['
                if not env_stack or env_stack[-1][0] != expected: continue
                _, begin, begin_end = env_stack.pop()
                end = match.end()
                lines = {bisect.bisect_right(starts, begin), bisect.bisect_right(starts, end-1)}
                lo = bisect.bisect_left(offsets, begin)
                hi = bisect.bisect_left(offsets, end)
                for item in fileitems[lo:hi]:
                    if item['end'] > end: continue
                    for line in lines:
                        if item not in self.by_line[line]: self.by_line[line].append(item)

    def _add(self, text, starts, line_units, basename, a, b, info, extra=None):
        key = (basename, a, b)
        if key in self.span_keys: return
        first = bisect.bisect_right(starts, a)
        last = bisect.bisect_right(starts, b-1)
        # A malformed scanner pair cannot authorize a repair across a unit.
        units = line_units.get(first, ())
        if not units or units != line_units.get(last, ()): return
        if last-first > 80: return
        self.span_keys.add(key)
        item = {'file': basename, 'start': a, 'end': b, 'first_line': first,
                'last_line': last, 'unit': units[-1], 'ancestors': units,
                'math_source': text[a:b], **source_following(text, b, self.tokens, self.tags)}
        if extra: item.update(extra)
        info['indexed_source_spans'] += 1
        self.items.append(item)
        for line in range(first, last+1): self.by_line[line].append(item)

    def candidates(self, line, units, following):
        target = word(following)
        if not target: return []
        eligible = set(units)
        for unit in units: eligible.update(self.ancestors.get(unit, ()))
        candidates = [v for v in self.by_line.get(line, ())
                      if v.get('kind') != 'math-text-container' and v['word'] == target and v['unit'] in eligible]
        if len(candidates) > 1:
            output = literal_prefix(following)
            compatible = []
            for candidate in candidates:
                prefix = literal_prefix(candidate['following_literal'])
                # An unexpanded macro can shorten a literal prefix. Keep
                # every compatible shorter witness; never let an unrelated
                # longer prefix overrule a possible intentional no-space.
                if prefix.startswith(output) or output.startswith(prefix):
                    compatible.append(candidate)
            candidates = compatible
        return candidates

    def text_candidates(self, line, units, text):
        eligible = set(units)
        for unit in units: eligible.update(self.ancestors.get(unit, ()))
        target = ' '.join(canon(text).split())
        return [v for v in self.by_line.get(line, ())
                if v.get('kind') == 'math-text-container' and v['unit'] in eligible
                and ' '.join(canon(v['literal_text']).replace('~', ' ').split()) == target]

def stream(root):
    """Visible text slots and opaque math; preserve inline wrapper boundaries."""
    current_line = None
    def walk(n):
        nonlocal current_line
        if isinstance(n, etree._Comment):
            m = re.search(r'\bl\.\s*(\d+)', n.text or '')
            if m: current_line = int(m.group(1))
            return
        if not isinstance(n.tag, str): return
        tag = local(n)
        if tag in {'script', 'style', 'annotation'}: return
        if tag == 'math':
            yield ('math', n, current_line)
            return
        if tag in {'img', 'svg'}:
            yield ('opaque', n, current_line)
            return
        if tag in BLOCKS: yield ('block', n, current_line)
        if n.text: yield ('text', (n, 'text'), current_line)
        for c in n:
            yield from walk(c)
            if c.tail: yield ('text', (c, 'tail'), current_line)
        if tag in BLOCKS: yield ('block', n, current_line)
    body = root.find('{'+X+'}body')
    yield from walk(body if body is not None else root)

def repair_math_spacing(root, source_index, document=''):
    """Mutate only missing, unambiguous source-attested post-math spaces."""
    units = set(root.xpath('.//@data-source-unit'))
    report = {'document': document, 'restored': [], 'unresolved': [],
              'source_attested_no_space': [], 'deferred_toc': [],
              'token_projections': [], 'counts': {}}
    items = list(stream(root))
    for i, (kind, node, line) in enumerate(items):
        if kind != 'math' or node.get('display') != 'inline': continue
        if i+1 >= len(items) or items[i+1][0] != 'text': continue
        target, attr = items[i+1][1]
        value = getattr(target, attr)
        if not value or not value[0].isalnum(): continue
        found = source_index.candidates(line, units, value)
        rec = {'line': line, 'math_text': ''.join(node.itertext()),
               'following_text': value[:160], 'xpath': root.getroottree().getpath(node),
               'source_candidates': found, 'scope': 'outer-inline-math'}
        if any({'tableofcontents', 'chapterTOCS'} & set(n.get('class', '').split())
               for n in node.iterancestors()):
            report['deferred_toc'].append(rec)
            continue
        gaps = {v['gap'] for v in found}
        if found and len(gaps) == 1 and '' not in gaps:
            gap = next(iter(gaps))
            setattr(target, attr, gap + value)
            rec['inserted'] = 'NBSP' if gap == '\u00a0' else 'SPACE'
            rec['kind'] = 'macro-terminator-separation' if all(v.get('kind') == 'macro-terminator-separation' for v in found) else 'source-space-restoration'
            report['restored'].append(rec)
        elif found and gaps == {''}:
            report['source_attested_no_space'].append(rec)
        else:
            rec['reason'] = 'ambiguous-source-boundary' if found else 'no-exact-source-boundary'
            report['unresolved'].append(rec)
    # Within \intertext/\text, TeX4ht represents inline math by mstyle.math.
    # Whitespace outside MathML token elements is ignored by renderers: put
    # the attested separator *inside* the following mtext, as NBSP.
    latest_line = None
    math_lines = {}
    for node in root.iter():
        if isinstance(node, etree._Comment):
            match = re.search(r'\bl\.\s*(\d+)', node.text or '')
            if match: latest_line = int(match.group(1))
            continue
        if not isinstance(node.tag, str): continue
        if local(node) == 'math': math_lines[node] = latest_line
        if local(node) != 'mstyle' or 'math' not in node.get('class', '').split(): continue
        following = node.getnext()
        if following is None or local(following) != 'mtext': continue
        value = following.text or ''
        if not value or not value[0].isalnum(): continue
        outer = next((p for p in node.iterancestors() if local(p) == 'math'), None)
        line = math_lines.get(outer)
        found = source_index.candidates(line, units, value)
        rec = {'line': line, 'math_text': ''.join(node.itertext()),
               'following_text': value[:160], 'xpath': root.getroottree().getpath(node),
               'source_candidates': found, 'scope': 'inner-math-style'}
        gaps = {v['gap'] for v in found}
        if found and '' not in gaps:
            following.text = '\u00a0'+value
            rec.update(inserted='NBSP', kind='source-space-restoration')
            report['restored'].append(rec)
        elif found and gaps == {''}:
            report['source_attested_no_space'].append(rec)
        else:
            rec['reason'] = 'ambiguous-source-boundary' if found else 'no-exact-source-boundary'
            report['unresolved'].append(rec)
    # Preserve explicit leading/trailing spaces in pure \text{...} groups.
    for node in root.findall('.//{'+M+'}mtext'):
        if len(node) or not node.text or not node.text.strip(): continue
        outer = next((p for p in node.iterancestors() if local(p) == 'math'), None)
        line = math_lines.get(outer)
        found = source_index.text_candidates(line, units, node.text)
        if not found: continue
        for edge, key in [('leading', 'leading_space'), ('trailing', 'trailing_space')]:
            if not all(v[key] for v in found): continue
            value = node.text
            present = value[0].isspace() if edge == 'leading' else value[-1].isspace()
            if present: continue
            node.text = '\u00a0'+value if edge == 'leading' else value+'\u00a0'
            report['restored'].append({'line': line, 'scope': 'math-text-'+edge,
                                      'kind': 'source-space-restoration', 'inserted': 'NBSP',
                                      'xpath': root.getroottree().getpath(node),
                                      'old_text': value, 'new_text': node.text,
                                      'source_candidates': found})
    # The single power-tower label was incorrectly emitted as one italic
    # identifier. Its complete native source attests y, ordinary text angka,
    # and number 2. Split only that exact shape and NFKC-equivalent spelling.
    for node in list(root.findall('.//{'+M+'}mi')):
        if canon(node.text or '') != 'yangka': continue
        following = node.getnext()
        if following is None or local(following) != 'mn' or following.text != '2': continue
        outer = next((p for p in node.iterancestors() if local(p) == 'math'), None)
        line = math_lines.get(outer)
        found = [v for v in source_index.candidates(line, units, 'angka')
                 if v['math_source'] == '$y$' and re.match(r'\s+angka\s+\$2\$', v['boundary_source'])]
        if len(found) != 1: raise ValueError('Power-tower label has no unique source witness')
        old = node.text
        node.text = 'y'
        node.attrib.pop('mathvariant', None)
        text = etree.Element('{'+M+'}mtext')
        text.text = '\u00a0angka\u00a0'
        node.addnext(text)
        assert ''.join(canon(old).split()) == ''.join(canon(node.text+text.text).split())
        report['token_projections'].append({'kind': 'source-typed-power-tower-label',
                                           'line': line, 'xpath': root.getroottree().getpath(node),
                                           'old_nonspace_tokens': old, 'new_nonspace_tokens': 'yangka',
                                           'source_candidates': found, 'nfkc_tokens_preserved': True})
    report['counts'] = {k: len(report[k]) for k in ('restored', 'unresolved', 'source_attested_no_space', 'deferred_toc', 'token_projections')}
    report['counts']['macro_terminator_separation'] = sum(v.get('kind') == 'macro-terminator-separation' for v in report['restored'])
    return report

def repair_toc_math_spacing(documents, names=None):
    """Copy only an exact linked heading's verified post-math word boundary."""
    names = names or {}
    targets = {names.get(name, name): root for name, root in documents.items()}
    receipts = []
    for name, root in documents.items():
        for anchor in root.xpath('.//x:a[@href]', namespaces={'x': X}):
            if not any({'tableofcontents', 'chapterTOCS'} & set(n.get('class', '').split())
                       for n in anchor.iterancestors()): continue
            events = list(stream(anchor))
            gaps = [(n, events[i+1][1]) for i, (kind, n, _) in enumerate(events)
                    if kind == 'math' and i+1 < len(events) and events[i+1][0] == 'text'
                    and (getattr(*events[i+1][1]) or '')[:1].isalnum()]
            if not gaps: continue
            link = urlsplit(anchor.get('href'))
            if link.scheme or link.netloc or not link.fragment: raise ValueError('TOC math boundary lacks local target')
            destname = unquote(link.path) or names.get(name, name)
            targetroot = targets.get(destname)
            if targetroot is None: raise ValueError('TOC math boundary target is missing')
            matches = targetroot.xpath('.//*[@id=$id]', id=unquote(link.fragment))
            if len(matches) != 1: raise ValueError('TOC math target is not unique')
            heading = matches[0]
            while heading is not None and local(heading) not in {'h1', 'h2', 'h3', 'h4', 'h5', 'h6'}:
                heading = heading.getparent()
            if heading is None: raise ValueError('TOC math target is not a heading')
            label_tokens = ''.join(canon(''.join(anchor.itertext())).split())
            heading_tokens = ''.join(canon(''.join(heading.itertext())).split())
            if not heading_tokens.endswith(label_tokens): raise ValueError('TOC label differs from its target heading')
            sourceevents = list(stream(heading))
            sourcemaths = [n for k, n, _ in sourceevents if k == 'math']
            copiedmaths = [n for k, n, _ in events if k == 'math']
            if len(sourcemaths) != len(copiedmaths): raise ValueError('TOC math count differs from actual heading')
            for math, (slot, attr) in gaps:
                position = copiedmaths.index(math)
                actual = sourcemaths[position]
                if canon(''.join(math.itertext())) != canon(''.join(actual.itertext())):
                    raise ValueError('TOC formula differs from actual heading')
                i = next(i for i, (k, n, _) in enumerate(sourceevents) if k == 'math' and n is actual)
                if i+1 >= len(sourceevents) or sourceevents[i+1][0] != 'text': raise ValueError('Heading math lacks following text')
                actual_text = getattr(*sourceevents[i+1][1])
                value = getattr(slot, attr)
                if not actual_text or not actual_text[0].isspace() or word(actual_text.lstrip()) != word(value):
                    raise ValueError('Heading does not attest the copied math separator')
                setattr(slot, attr, actual_text[0]+value)
                receipts.append({'document': names.get(name, name), 'target': anchor.get('href'),
                                 'following_text': value, 'math_text': ''.join(math.itertext()),
                                 'source_heading_xpath': targetroot.getroottree().getpath(actual),
                                 'matched_heading_tokens': True})
    return {'restored': len(receipts), 'unresolved': 0, 'receipts': receipts}

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    index = SourceIndex(a.source)
    reports = []
    for path in sorted(a.source.glob('jv-complete*.html')):
        root = etree.fromstring(path.read_bytes(), etree.XMLParser(huge_tree=True, resolve_entities=False, no_network=True))
        reports.append(repair_math_spacing(root, index, path.name))
    totals = collections.Counter()
    for r in reports: totals.update(r['counts'])
    result = {'source': index.files, 'counts': dict(totals), 'documents': reports}
    a.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(result['counts']))

if __name__ == '__main__': main()
