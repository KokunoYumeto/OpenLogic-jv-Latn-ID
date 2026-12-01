"""Narrow repairs for observed TeX4ht link and script-container defects.

GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; effort not exposed.
All repairs preserve child nodes, text order, and existing target IDs.  They do
not repair missing formula tokens: a valid arity is not evidence of fidelity.
"""
from __future__ import annotations
from collections import Counter
from urllib.parse import urlsplit, urlunsplit, unquote
from lxml import etree
import re

XHTML = "http://www.w3.org/1999/xhtml"
MATHML = "http://www.w3.org/1998/Math/MathML"
NS = {"x": XHTML, "m": MATHML}


def _local(node):
    return etree.QName(node).localname if isinstance(node.tag, str) else ""


def _tokens(root):
    """Whitespace-insensitive visible token stream, matching packager scope."""
    def collect(node):
        if not isinstance(node.tag, str) or _local(node) in {"style", "script", "annotation"}:
            return ""
        return (node.text or "") + "".join(collect(c) + (c.tail or "") for c in node)
    return "".join(collect(root).split())


def repair_document_structures(root):
    """Apply two bounded observed shapes after mathematical spill is repaired.

    The obsolete hyperref footnote link wraps a working TeX4ht note link.  Its
    wrapper becomes a span; the real note link and return target remain intact.
    A product factor accidentally retained inside munder is moved immediately
    after it, without modifying any formula token or its order.
    """
    before = _tokens(root)
    changes = Counter()
    ids = {node.get("id") for node in root.iter() if isinstance(node.tag, str) and node.get("id")}
    for outer in list(root.xpath(".//x:a[.//x:a]", namespaces=NS)):
        if not re.fullmatch(r"#Hfootnote\.\d+", outer.get("href", "")):
            continue
        inner = outer.xpath(".//x:a", namespaces=NS)
        if len(inner) != 1:
            raise ValueError("An obsolete footnote wrapper contains multiple active links")
        target = inner[0].get("href", "")
        if not re.fullmatch(r"#fn\d+x\d+", target) or target[1:] not in ids:
            raise ValueError("The replacement footnote link has no verified note target")
        outer.tag = "{" + XHTML + "}span"
        del outer.attrib["href"]
        changes["obsolete_nested_footnote_link_wrappers_retyped"] += 1

    for node in list(root.xpath(".//m:munder", namespaces=NS)):
        children = [c for c in node if isinstance(c.tag, str)]
        if len(children) != 4 or len(children) != len(node):
            continue
        base, underscript, factor, stop = children
        if ("".join(base.itertext()).strip() != "∏"
                or _local(underscript) != "mrow"
                or _local(factor) != "msubsup"
                or _local(stop) not in {"mi", "mo"}
                or "".join(stop.itertext()).strip() != "."):
            continue
        parent = node.getparent()
        if parent is None:
            raise ValueError("Overflow product script has no parent")
        tail = node.tail
        node.tail = None
        index = parent.index(node) + 1
        for child in (factor, stop):
            node.remove(child)
            parent.insert(index, child)
            index += 1
        if tail:
            stop.tail = (stop.tail or "") + tail
        changes["overflow_product_factor_and_stop_lifted"] += 1

    if _tokens(root) != before:
        raise ValueError("Structural repair changed visible token order")
    return dict(changes)


def repair_navigation_links(documents, names=None):
    """Resolve only absent TeX4ht crosslink 'up' fragments to their parent page.

    documents maps generated HTML names (or XHTML names) to parsed roots.  names
    is the package filename map, when keys still have their original .html form.
    A nonexistent #jv-complete*.html marker on an 'up' link points to the correct
    parent document but to an anchor TeX4ht did not emit.  Retain that document
    target and remove only the proven absent fragment.  Other missing fragments
    are deliberately left for the independent broken-link gate to reject.
    """
    names = names or {}
    target_roots = {names.get(name, name): root for name, root in documents.items()}
    target_ids = {name: {n.get("id") for n in root.iter() if isinstance(n.tag, str) and n.get("id")}
                  for name, root in target_roots.items()}
    receipts = []
    for name, root in documents.items():
        output_name = names.get(name, name)
        original_name = output_name[:-6] + ".html" if output_name.endswith(".xhtml") else name
        for link in root.xpath(".//x:a[@href]", namespaces=NS):
            old = link.get("href")
            split = urlsplit(old)
            if split.scheme or split.netloc or not split.fragment:
                continue
            fragment = unquote(split.fragment)
            if fragment != original_name or not re.fullmatch(r"jv-complete(?:(?:ch|pa|li)\d+)?\.html", fragment):
                continue
            if "".join(link.itertext()).strip() != "up":
                continue
            if not any("crosslinks" in parent.get("class", "").split() for parent in link.iterancestors()):
                continue
            target = unquote(split.path) or output_name
            if target not in target_ids or fragment in target_ids[target]:
                continue
            new = urlunsplit(("", "", split.path, split.query, ""))
            link.set("href", new)
            receipts.append({"file": output_name, "old_href": old, "new_href": new,
                             "reason": "Absent generated up-marker; parent document preserved"})
    return {"generated_up_fragments_removed": len(receipts), "links": receipts}


def regenerate_part_tocs(documents, spine, names=None):
    """Rebuild generated local part TOCs from the actual ordered body headings.

    The supplied TeX4ht local-TOC stream reuses stale chapter ranges.  Only the
    generated div.chapterTOCS is replaced.  Body text, source-unit markers, and
    original heading nodes are untouched.  Heading MathML is copied, with IDs
    removed from the copies.  Each chapter entry also receives TeX4ht's missing
    parent-return anchor, so generated up links return to the correct entry.

    Call after heading IDs exist, before repair_navigation_links and asset/OPF
    collection.  Recompute per-document MathML counts afterwards: generated
    contents pages legitimately gain/lose copies of formulas in headings.
    """
    from copy import deepcopy
    import hashlib
    names = names or {}
    def file_name(value):
        value = str(value)
        return value if value in documents else value.rsplit("/", 1)[-1]
    ordered = [file_name(value) for value in spine]
    if any(name not in documents for name in ordered):
        raise ValueError("Part-TOC spine contains an unknown document")

    def in_toc(node):
        return "chapterTOCS" in node.get("class", "").split()
    def outside_tokens(node):
        if not isinstance(node.tag, str) or in_toc(node) or _local(node) in {"style", "script", "annotation"}:
            return ""
        return (node.text or "") + "".join(outside_tokens(c) + (c.tail or "") for c in node)
    def source_units(root):
        return [(n.get("data-source-unit"), n.get("id")) for n in root.xpath(".//*[@data-source-unit]")]
    baseline = {name: ("".join(outside_tokens(root).split()), source_units(root))
                for name, root in documents.items()}

    groups = []
    current = None
    for name in ordered:
        root = documents[name]
        part_heads = root.xpath(".//x:h1[contains(concat(' ',normalize-space(@class),' '),' partHead ')]", namespaces=NS)
        if part_heads:
            if len(part_heads) != 1:
                raise ValueError("A split part document has more than one part heading")
            current = {"file": name, "entries": []}
            groups.append(current)
        if current is None:
            continue
        for heading in root.xpath(".//x:h2 | .//x:h3", namespaces=NS):
            classes = set(heading.get("class", "").split())
            if classes.intersection({"chapterHead", "likechapterHead"}):
                kind = "chapter"
            elif classes.intersection({"sectionHead", "likesectionHead"}):
                kind = "section"
            else:
                continue
            if not heading.get("id"):
                raise ValueError("A local-TOC heading has no stable target ID")
            current["entries"].append((name, heading, kind))

    def unwrap(node):
        parent = node.getparent()
        index = parent.index(node)
        if node.text:
            if index:
                previous = parent[index - 1]
                previous.tail = (previous.tail or "") + node.text
            else:
                parent.text = (parent.text or "") + node.text
        for child in list(node):
            node.remove(child)
            parent.insert(index, child)
            index += 1
        if node.tail:
            if index:
                previous = parent[index - 1]
                previous.tail = (previous.tail or "") + node.tail
            else:
                parent.text = (parent.text or "") + node.tail
        parent.remove(node)

    receipts = []
    for group in groups:
        name = group["file"]
        root = documents[name]
        containers = [n for n in root.iter() if isinstance(n.tag, str) and in_toc(n)]
        if len(containers) != 1:
            raise ValueError("Expected one generated local TOC in " + name)
        old = containers[0]
        if old.xpath(".//*[@data-source-unit]"):
            raise ValueError("A source-unit boundary was found inside a generated TOC")
        if not group["entries"] or not any(k == "chapter" for _, _, k in group["entries"]):
            raise ValueError("Part has no actual chapter headings: " + name)
        original = etree.tostring(old)
        new = etree.Element("{" + XHTML + "}div", attrib=dict(old.attrib))
        new.tail = old.tail
        new.set("data-generated-toc", "actual-spine-headings")
        existing_ids = {n.get("id") for n in root.iter() if isinstance(n.tag, str) and n.get("id")
                        and n is not old and old not in n.iterancestors()}
        seen_documents = set()
        targets = []
        for target_name, heading, kind in group["entries"]:
            span = etree.SubElement(new, "{" + XHTML + "}span", {"class": kind + "Toc"})
            output_name = names.get(target_name, target_name)
            original_name = output_name[:-6] + ".html" if output_name.endswith(".xhtml") else target_name
            if target_name not in seen_documents and original_name not in existing_ids:
                span.set("id", original_name)
                existing_ids.add(original_name)
            seen_documents.add(target_name)
            target = output_name + "#" + heading.get("id")
            link = etree.SubElement(span, "{" + XHTML + "}a", href=target)
            copy = deepcopy(heading)
            for node in copy.iter():
                if not isinstance(node.tag, str):
                    continue
                node.attrib.pop("id", None)
                node.attrib.pop("name", None)
                node.attrib.pop("{http://www.w3.org/XML/1998/namespace}id", None)
            for anchor in reversed(copy.xpath(".//x:a", namespaces=NS)):
                unwrap(anchor)
            for br in copy.xpath(".//x:br", namespaces=NS):
                br.tag = "{" + XHTML + "}span"
                br.attrib.clear()
                br.text = " "
            link.text = copy.text
            for child in list(copy):
                copy.remove(child)
                link.append(child)
            etree.SubElement(new, "{" + XHTML + "}br")
            targets.append({"file": output_name, "anchor": heading.get("id"), "kind": kind})
        old.getparent().replace(old, new)
        receipts.append({"file": names.get(name, name),
                         "old_generated_toc_sha256": hashlib.sha256(original).hexdigest(),
                         "new_generated_toc_sha256": hashlib.sha256(etree.tostring(new)).hexdigest(),
                         "chapter_entries": sum(k == "chapter" for _, _, k in group["entries"]),
                         "section_entries": sum(k == "section" for _, _, k in group["entries"]),
                         "targets": targets,
                         "mathml_after": len(root.findall(".//{" + MATHML + "}math"))})
    for name, root in documents.items():
        after = ("".join(outside_tokens(root).split()), source_units(root))
        if after != baseline[name]:
            raise ValueError("Local-TOC regeneration changed body tokens or source boundaries: " + name)
    return {"generated_part_tocs_rebuilt": len(receipts),
            "chapter_entries": sum(r["chapter_entries"] for r in receipts),
            "section_entries": sum(r["section_entries"] for r in receipts),
            "body_tokens_and_source_boundaries_preserved": True,
            "parts": receipts}


def repair_generated_toc_text(documents, names=None):
    """Decode TeX UTF-8 ^^hh escapes only in generated TOC link labels.

    Each decoded label must equal the suffix of the actual linked heading's
    visible-token stream, allowing its number/titlemark prefix.  MathML nodes,
    formulas, attributes and body prose are preserved; unknown shapes fail.
    """
    import hashlib
    names = names or {}
    targets = {names.get(name, name): root for name, root in documents.items()}
    escape = re.compile(r"(?:\^\^[0-9a-fA-F]{2})+")
    def decode(value):
        return escape.sub(lambda match: bytes.fromhex(match.group().replace("^^", "")).decode("utf-8"), value)
    receipts = []
    for name, root in documents.items():
        output_name = names.get(name, name)
        for anchor in root.xpath(".//x:a[@href]", namespaces=NS):
            if not any(set(parent.get("class", "").split()).intersection({"tableofcontents", "chapterTOCS"})
                       for parent in anchor.iterancestors()):
                continue
            before = "".join(anchor.itertext())
            if not escape.search(before):
                continue
            after = decode(before)
            link = urlsplit(anchor.get("href"))
            if link.scheme or link.netloc or not link.fragment:
                raise ValueError("An escaped generated TOC label has no local heading target")
            target_name = unquote(link.path) or output_name
            target_root = targets.get(target_name)
            if target_root is None:
                raise ValueError("An escaped generated TOC label names an unknown document")
            matches = target_root.xpath(".//*[@id=$value]", value=unquote(link.fragment))
            if len(matches) != 1:
                raise ValueError("An escaped generated TOC label has no unique target")
            heading = matches[0]
            while heading is not None and _local(heading) not in {"h1", "h2", "h3", "h4", "h5", "h6"}:
                heading = heading.getparent()
            if heading is None or not _tokens(heading).endswith("".join(after.split())):
                raise ValueError("Decoded TOC label does not match its real heading: " + anchor.get("href"))
            for node in anchor.iter():
                if not isinstance(node.tag, str):
                    continue
                if node.text:
                    node.text = decode(node.text)
                if node is not anchor and node.tail:
                    node.tail = decode(node.tail)
            if "".join(anchor.itertext()) != after:
                raise ValueError("Generated TOC label decoding changed an unrecognized token")
            receipts.append({"file": output_name, "target": anchor.get("href"),
                             "old_label_sha256": hashlib.sha256(before.encode()).hexdigest(),
                             "new_label_sha256": hashlib.sha256(after.encode()).hexdigest(),
                             "matched_actual_heading": True})
    return {"generated_toc_labels_decoded": len(receipts), "labels": receipts}
