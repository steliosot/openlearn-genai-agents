"""Read body text from Word and PowerPoint without running Office or unpacking files."""

import re
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import BadZipFile, ZipFile
from zlib import error as ZlibError


class _OfficeTree(ET.TreeBuilder):
    def doctype(self, name, pubid, system):
        raise ValueError("Office XML must not contain DTDs or custom entities.")


def _text(root):
    # Formatting can split a single word across several text runs.
    breaks = {"p": "\n", "br": "\n", "cr": "\n", "tab": "\t"}
    parts = []
    for node in root.iter():
        tag = node.tag.rsplit("}", 1)[-1]
        if tag == "t":
            parts.append(node.text or "")
        elif tag in breaks:
            parts.append(breaks[tag])
    return "".join(parts).strip()


def _slides(read_xml):
    # Slide filenames don't change when an instructor reorders the deck.
    deck = read_xml("ppt/presentation.xml")
    links = read_xml("ppt/_rels/presentation.xml.rels")
    targets = {
        rel.get("Id"): rel.get("Target", "")
        for rel in links
        if rel.get("TargetMode", "Internal") == "Internal"
        and rel.get("Type", "").endswith("/slide")
    }
    slides = []
    for item in deck.findall("./{*}sldIdLst/{*}sldId"):
        rid = next((v for k, v in item.items() if k.endswith("}id")), None)
        target = targets.get(rid, "").removeprefix("/ppt/")
        if not re.fullmatch(r"slides/[\w.-]+\.xml", target):
            raise ValueError("Missing or unsupported slide link. Save the deck again as .pptx.")
        slides.append(_text(read_xml("ppt/" + target)))
    if not any(slides):
        return ""
    return "\n\n".join(f"Slide {i}\n{text}".rstrip() for i, text in enumerate(slides, 1))


def extract_text(path: Path) -> str:
    """Return UTF-8-ready text in reading order, excluding notes and embedded files."""
    suffix = path.suffix.lower()
    if suffix not in {".docx", ".pptx"}:
        raise ValueError("Use a .docx or .pptx file.")
    try:
        if path.stat().st_size > 32 * 1024**2:
            raise ValueError("Office file exceeds 32 MiB. Split it or provide a text copy.")
        with ZipFile(path) as archive:
            remaining = 16 * 1024**2

            def read_xml(name):
                nonlocal remaining
                entry = archive.getinfo(name)
                if entry.file_size > min(4 * 1024**2, remaining):
                    raise ValueError("Too much Office XML. Split the file or provide a text copy.")
                remaining -= entry.file_size
                return ET.fromstring(archive.read(entry), parser=ET.XMLParser(target=_OfficeTree()))

            if suffix == ".docx":
                body = read_xml("word/document.xml").find("./{*}body")
                text = _text(body) if body is not None else ""
            else:
                text = _slides(read_xml)
    except (BadZipFile, ET.ParseError, LookupError, OSError, RuntimeError, ZlibError, EOFError) as exc:
        raise ValueError(f"Cannot read {path.name}. Save an unencrypted {suffix} copy.") from exc
    if not text:
        raise ValueError(f"No readable text in {path.name}. Provide a text copy.")
    return text + "\n"
