"""Generic TeX4ht normalization adapted from the supplied Tamil EPUB packager.

The output keeps text and formula order; each applied repair is counted.
"""
from lxml import etree
from collections import Counter
XHTML="http://www.w3.org/1999/xhtml"
MATHML="http://www.w3.org/1998/Math/MathML"
SVG="http://www.w3.org/2000/svg"
EPUB="http://www.idpf.org/2007/ops"
XML="http://www.w3.org/XML/1998/namespace"
MATHML_ELEMENTS=set("math mrow mi mn mo mtext ms mspace mstyle mfrac msub msup msubsup mover munder munderover mtable mtr mtd msqrt mroot menclose mpadded mphantom mmultiscripts maction maligngroup malignmark mglyph".split())
def fail(message):raise RuntimeError(message)

def namespace_tree(node: etree._Element, inherited: str = XHTML) -> None:
    if not isinstance(node.tag, str):
        return
    qname = etree.QName(node)
    local = qname.localname.lower()
    namespace = qname.namespace
    target = inherited
    if inherited == MATHML and local in MATHML_ELEMENTS:
        target = MATHML
    elif namespace in {MATHML, SVG, XHTML}:
        target = namespace
    elif local == "math" or inherited == MATHML:
        target = MATHML
    elif local == "svg" or inherited == SVG:
        target = SVG
    node.tag = f"{{{target}}}{local}"
    # lxml's HTML recovery parser keeps xml:lang as a literal attribute name.
    # Qualify it before moving the node into a strict XHTML tree.
    for key in list(node.attrib):
        if key == "xmlns" or key.startswith("{http://www.w3.org/2000/xmlns/}"):
            del node.attrib[key]
        elif key.startswith("xml:") or key.startswith("xmlU0003A"):
            value = node.attrib.pop(key)
            local = key.split(":", 1)[1] if ":" in key else key.removeprefix("xmlU0003A")
            node.set(f"{{{XML}}}{local}", value)
    for child in node:
        namespace_tree(child, target)



def ensure_root_namespaces(root: etree._Element) -> etree._Element:
    namespace_tree(root)
    replacement = etree.Element(f"{{{XHTML}}}html", nsmap={None: XHTML, "epub": EPUB})
    for key, value in root.attrib.items():
        replacement.set(key, value)
    replacement.text = root.text
    replacement.tail = root.tail
    for child in list(root):
        root.remove(child)
        replacement.append(child)
    etree.cleanup_namespaces(replacement)
    return replacement



def local_name(node: etree._Element) -> str:
    return etree.QName(node).localname.lower() if isinstance(node.tag, str) else ""



def repair_broken_less_than(root: etree._Element) -> int:
    """Repair TeX4ht's lost opening <mo> for a literal less-than relation."""
    repaired = 0
    for node in list(root.iter()):
        if not isinstance(node.tag, str) or etree.QName(node).namespace != MATHML:
            continue
        if not (node.text or "").startswith("/mo>"):
            continue
        if node.get("class") != "MathClass-rel":
            fail("An unrecognized MathML fragment contains TeX4ht's broken /mo> marker")
        parent = node.getparent()
        if parent is None:
            fail("Broken MathML relation has no parent")
        position = parent.index(node)
        replacement = etree.Element(f"{{{MATHML}}}mo")
        replacement.set("class", "MathClass-rel")
        replacement.set("stretchy", "false")
        replacement.text = "<"
        replacement.tail = (node.text or "")[4:]
        parent.insert(position, replacement)
        last = replacement
        for child in list(node):
            node.remove(child)
            position += 1
            parent.insert(position, child)
            last = child
        last.tail = (last.tail or "") + (node.tail or "")
        parent.remove(node)
        repaired += 1
    return repaired



def normalize_generated_math(root: etree._Element) -> dict:
    changes = Counter()
    for node in list(root.iter()):
        if not isinstance(node.tag, str):
            continue
        qname = etree.QName(node)
        local = qname.localname.lower()
        if qname.namespace == MATHML:
            if local in {"mi", "mn", "mo", "mtext", "ms"} and any(
                isinstance(child.tag, str) and local_name(child) not in {"malignmark", "mglyph"}
                for child in node
            ):
                attributes = dict(node.attrib)
                original_text = node.text or ""
                node.tag = f"{{{MATHML}}}mrow"
                node.attrib.clear()
                if "id" in attributes:
                    node.set("id", attributes.pop("id"))
                node.text = None
                if original_text.strip():
                    prefix = etree.Element(f"{{{MATHML}}}{local}", attrib=attributes)
                    prefix.text = original_text
                    node.insert(0, prefix)
                else:
                    node.text = original_text
                for child in list(node):
                    if child.tail and child.tail.strip():
                        trailing = child.tail
                        child.tail = None
                        suffix = etree.Element(f"{{{MATHML}}}{local}", attrib=attributes)
                        suffix.text = trailing
                        node.insert(node.index(child) + 1, suffix)
                changes["compound_math_token_expanded"] += 1
                local = "mrow"
            if local == "a":
                node.tag = f"{{{MATHML}}}mrow"
                local = "mrow"
                changes["math_anchor_to_row"] += 1
            if local != "mo" and "stretchy" in node.attrib:
                del node.attrib["stretchy"]
                changes["invalid_stretchy_removed"] += 1
            if local == "mtable" and node.get("rowlines") == "":
                del node.attrib["rowlines"]
                changes["empty_rowlines_removed"] += 1
            if local in {"math", "mrow", "mstyle", "mtd"}:
                if node.text and node.text.strip():
                    value = node.text
                    node.text = None
                    token = etree.Element(f"{{{MATHML}}}mtext")
                    token.text = value
                    node.insert(0, token)
                    changes["bare_math_text_wrapped"] += 1
                for child in list(node):
                    if child.tail and child.tail.strip():
                        value = child.tail
                        child.tail = None
                        token = etree.Element(f"{{{MATHML}}}mtext")
                        token.text = value
                        node.insert(node.index(child) + 1, token)
                        changes["bare_math_text_wrapped"] += 1
        elif qname.namespace == XHTML and local in {"mtr", "mtd", "mspace"}:
            original_class = node.get("class", "")
            for key in list(node.attrib):
                if key not in {"id", "class"}:
                    del node.attrib[key]
            node.tag = f"{{{XHTML}}}span"
            node.set("class", f"tex4ht-{local}" + (f" {original_class}" if original_class else ""))
            if local == "mspace" and not (node.text or "").strip():
                node.text = "\u00a0"
            changes[f"stray_{local}_to_span"] += 1
    return dict(changes)



def repair_epub_xhtml_structure(root: etree._Element) -> dict:
    """Repair bounded TeX4ht HTML-parser spill without changing reading order."""
    changes = Counter()

    def append_before(parent: etree._Element, index: int, value: str) -> None:
        if not value:
            return
        if index:
            previous = parent[index - 1]
            previous.tail = (previous.tail or "") + value
        else:
            parent.text = (parent.text or "") + value

    # An HTML5 parser treats self-closing orphan <mspace/> as a container.
    # Some of those containers swallowed hundreds of later paragraphs.
    for node in reversed(list(root.xpath(".//x:span[starts-with(@class, 'tex4ht-mspace')]", namespaces={"x": XHTML}))):
        parent = node.getparent()
        if parent is None:
            continue
        position = parent.index(node)
        append_before(parent, position, node.text or "")
        for child in list(node):
            node.remove(child)
            parent.insert(position, child)
            position += 1
        append_before(parent, position, node.tail or "")
        parent.remove(node)
        changes["orphan_mspace_containers_unwrapped"] += 1

    for node in list(root.iter()):
        if not isinstance(node.tag, str):
            continue
        qname = etree.QName(node)
        local = qname.localname
        if qname.namespace == XHTML:
            if local in MATHML_ELEMENTS:
                if local == "mtable" and not len(node) and not (node.text or "").strip():
                    parent = node.getparent()
                    position = parent.index(node)
                    append_before(parent, position, node.tail or "")
                    parent.remove(node)
                    changes["empty_orphan_math_tables_removed"] += 1
                    continue
                node.tag = f"{{{MATHML}}}{local}"
                changes["orphan_math_elements_restored"] += 1
            elif local in {"td", "div"} and "columnalign" in node.attrib:
                value = node.attrib.pop("columnalign")
                if value in {"left", "right", "center"}:
                    node.set("style", ((node.get("style") or "").rstrip("; ") + f"; text-align:{value};").lstrip("; "))
                changes["html_columnalign_to_css"] += 1
            elif local == "table" and "rules" in node.attrib:
                del node.attrib["rules"]
                changes["obsolete_html_table_rules_removed"] += 1
            elif local == "span" and node.get("class", "").startswith(("tex4ht-mtd", "tex4ht-mtr")):
                if any(
                    isinstance(child.tag, str) and etree.QName(child).namespace == XHTML
                    and etree.QName(child).localname in {"p", "div", "table", "ol", "ul", "h1", "h2", "h3", "figure", "figcaption"}
                    for child in node.iterdescendants()
                ):
                    node.tag = f"{{{XHTML}}}div"
                    changes["block_math_cell_containers_retyped"] += 1

    # TeX4ht emits image-only semantics without a presentation first child.
    # Lift that exact wrapper to a presentation row, preserving its SVG.
    for sem in list(root.xpath(".//m:semantics", namespaces={"m": MATHML})):
        if len(sem) == 1 and local_name(sem[0]) == "annotation-xml":
            ann = sem[0]
            if ann.get("encoding") in {"application/xhtml+xml", "text/html"} and len(ann) == 1 and local_name(ann[0]) == "img":
                img = ann[0]
                ann.remove(img)
                sem.remove(ann)
                sem.tag = f"{{{MATHML}}}mrow"
                sem.append(img)
                changes["image_only_semantics_to_presentation"] += 1

    # Keep the rendered vector glyph in its mathematical position.
    for image in list(root.xpath(".//*[local-name()='img']")):
        parent = image.getparent()
        if parent is None or etree.QName(parent).namespace != MATHML:
            continue
        if local_name(parent) == "annotation-xml" and parent.get("encoding") in {"application/xhtml+xml", "text/html"}:
            continue
        replacement = etree.Element(f"{{{MATHML}}}mo")
        glyph = etree.SubElement(replacement, f"{{{MATHML}}}mglyph")
        glyph.set("src", image.get("src", ""))
        glyph.set("alt", image.get("alt", ""))
        replacement.tail = image.tail
        parent.replace(image, replacement)
        changes["math_images_to_mglyph"] += 1

    # Wrap each contiguous run of HTML-ejected MathML nodes in a math root.
    for parent in list(root.iter()):
        if not isinstance(parent.tag, str) or etree.QName(parent).namespace != XHTML:
            continue
        children = list(parent)
        index = 0
        while index < len(children):
            node = children[index]
            if not isinstance(node.tag, str) or etree.QName(node).namespace != MATHML or local_name(node) == "math":
                index += 1
                continue
            previous = node.getprevious()
            if (previous is not None and isinstance(previous.tag, str)
                    and etree.QName(previous).namespace == MATHML and local_name(previous) == "math"
                    and not (previous.tail or "").strip()):
                formula = previous
                formula.tail = None
            else:
                formula = etree.Element(f"{{{MATHML}}}math", display="inline")
                parent.insert(parent.index(node), formula)
                changes["orphan_math_runs_wrapped"] += 1
            while index < len(children):
                piece = children[index]
                if not isinstance(piece.tag, str) or etree.QName(piece).namespace != MATHML or local_name(piece) == "math":
                    break
                next_tail = piece.tail or ""
                piece.tail = None
                parent.remove(piece)
                formula.append(piece)
                index += 1
                if next_tail.strip():
                    formula.tail = (formula.tail or "") + next_tail
                    break
                if next_tail:
                    piece.tail = next_tail
            changes["orphan_math_elements_wrapped"] += len(formula)

    # HTML5 requires column groups before the table body.
    for table in root.xpath(".//x:table", namespaces={"x": XHTML}):
        misplaced = [child for child in table if local_name(child) == "colgroup"]
        for column_group in reversed(misplaced):
            table.remove(column_group)
            table.insert(0, column_group)
            changes["html_column_groups_reordered"] += 1

    # A handful of TeX4ht foreign-content rows retain HTML wrappers even
    # after their surrounding mathematical table has been restored.
    for node in list(root.iter()):
        if not isinstance(node.tag, str) or etree.QName(node).namespace != XHTML:
            continue
        parent = node.getparent()
        if parent is None or etree.QName(parent).namespace != MATHML:
            continue
        if local_name(node) == "strong" and len(node) == 1 and local_name(node[0]) == "math":
            nested = node[0]
            position = parent.index(node)
            for child in list(nested):
                nested.remove(child)
                parent.insert(position, child)
                position += 1
            append_before(parent, position, node.tail or "")
            parent.remove(node)
            changes["bold_math_html_wrappers_flattened"] += 1
        elif local_name(node) == "span" and node.get("class", "").startswith("tex4ht-mtr"):
            node.tag = f"{{{MATHML}}}mtr"
            node.attrib.clear()
            for cell in list(node):
                if local_name(cell) != "span" or not cell.get("class", "").startswith("tex4ht-mtd"):
                    fail("An orphan mathematical table row contains a non-cell element")
                cell.tag = f"{{{MATHML}}}mtd"
                cell.attrib.clear()
                for nested in list(cell):
                    if local_name(nested) != "math":
                        fail("An orphan mathematical table cell contains non-math content")
                    position = cell.index(nested)
                    for child in list(nested):
                        nested.remove(child)
                        cell.insert(position, child)
                        position += 1
                    append_before(cell, position, nested.tail or "")
                    cell.remove(nested)
            changes["orphan_math_table_rows_restored"] += 1

    for caption in list(root.xpath(".//x:figcaption", namespaces={"x": XHTML})):
        center = caption.getparent()
        figure = center.getparent() if center is not None else None
        if local_name(center) == "div" and local_name(figure) == "figure":
            center.remove(caption)
            figure.insert(figure.index(center) + 1, caption)
            changes["figure_captions_raised"] += 1

    for node in list(root.iter()):
        if not isinstance(node.tag, str) or etree.QName(node).namespace != MATHML:
            continue
        local = local_name(node)
        if local == "mspace" and (node.text or "").strip():
            value = node.text or ""
            spacing = etree.Element(f"{{{MATHML}}}mspace", attrib=dict(node.attrib))
            spacing.tail = None
            node.tag = f"{{{MATHML}}}mrow"
            node.attrib.clear()
            node.text = None
            node.insert(0, spacing)
            symbol = etree.Element(f"{{{MATHML}}}mo")
            symbol.text = value
            node.insert(1, symbol)
            changes["mspace_glyphs_separated"] += 1
        elif local == "mfrac" and len(node) > 2:
            denominator = etree.Element(f"{{{MATHML}}}mrow")
            for child in list(node)[1:]:
                node.remove(child)
                denominator.append(child)
            node.append(denominator)
            changes["compound_fraction_denominators_grouped"] += 1
        elif local == "msup" and len(node) == 1 and not "".join(node.itertext()).strip():
            parent = node.getparent()
            position = parent.index(node)
            append_before(parent, position, node.tail or "")
            parent.remove(node)
            changes["empty_superscript_layout_artifacts_removed"] += 1
        if node.text and not node.text.strip() and "\u00a0" in node.text:
            node.text = node.text.replace("\u00a0", " ")
            changes["math_nonbreaking_whitespace_normalized"] += 1
        for child in node:
            if child.tail and not child.tail.strip() and "\u00a0" in child.tail:
                child.tail = child.tail.replace("\u00a0", " ")
                changes["math_nonbreaking_whitespace_normalized"] += 1
    changes.update(normalize_generated_math(root))
    return dict(changes)


