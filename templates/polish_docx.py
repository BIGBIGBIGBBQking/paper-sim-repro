# -*- coding: utf-8 -*-
"""Lossless OOXML post-processor for pandoc-generated Word (.docx) reports.

Usage:
    python polish_docx.py path/to/report.docx
"""
import io
import shutil
import sys
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = f"{{{W_NS}}}"


def parse_preserve_ns(data: bytes):
    for _, (prefix, uri) in ET.iterparse(io.BytesIO(data), events=("start-ns",)):
        ET.register_namespace(prefix, uri)
    return ET.fromstring(data)


def sub(parent, tag, attrib=None):
    el = ET.SubElement(parent, f"{W}{tag}")
    if attrib:
        for k, v in attrib.items():
            el.set(f"{W}{k}", v)
    return el


def set_table_style(tbl):
    tblPr = tbl.find(f"{W}tblPr")
    if tblPr is None:
        tblPr = ET.Element(f"{W}tblPr")
        tbl.insert(0, tblPr)
    for old in list(tblPr):
        if old.tag in (f"{W}tblBorders", f"{W}tblCellMar", f"{W}jc"):
            tblPr.remove(old)
    sub(tblPr, "jc", {"val": "center"})
    b = sub(tblPr, "tblBorders")
    for side in ("top", "bottom", "left", "right", "insideH", "insideV"):
        sz = "8" if side in ("top", "bottom") else "4"
        col = "1B4F8A" if side in ("top", "bottom") else "CBD5E1"
        sub(b, side, {"val": "single", "sz": sz, "space": "0", "color": col})
    mar = sub(tblPr, "tblCellMar")
    for side, wval in (("top", "80"), ("bottom", "80"), ("left", "110"), ("right", "110")):
        sub(mar, side, {"w": wval, "type": "dxa"})

    for ri, tr in enumerate(tbl.findall(f"{W}tr")):
        trPr = tr.find(f"{W}trPr")
        if trPr is None:
            trPr = ET.Element(f"{W}trPr")
            tr.insert(0, trPr)
        sub(trPr, "cantSplit")
        if ri == 0:
            sub(trPr, "tblHeader")
        fill = "1B4F8A" if ri == 0 else ("F8FAFC" if ri % 2 == 0 else "FFFFFF")
        for tc in tr.findall(f"{W}tc"):
            tcPr = tc.find(f"{W}tcPr")
            if tcPr is None:
                tcPr = ET.Element(f"{W}tcPr")
                tc.insert(0, tcPr)
            for old in list(tcPr):
                if old.tag in (f"{W}shd", f"{W}vAlign"):
                    tcPr.remove(old)
            sub(tcPr, "shd", {"val": "clear", "color": "auto", "fill": fill})
            sub(tcPr, "vAlign", {"val": "center"})
            for p in tc.findall(f"{W}p"):
                for r in p.findall(f"{W}r"):
                    rPr = r.find(f"{W}rPr")
                    if rPr is None:
                        rPr = ET.Element(f"{W}rPr")
                        r.insert(0, rPr)
                    sub(rPr, "sz", {"val": "18"})
                    sub(rPr, "szCs", {"val": "18"})
                    if ri == 0:
                        sub(rPr, "b")
                        sub(rPr, "color", {"val": "FFFFFF"})


def polish_docx(path: Path):
    tmp = path.with_suffix(".polished.docx")
    with zipfile.ZipFile(path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        media_cnt = 0
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("word/media/"):
                media_cnt += 1
            if item.filename == "word/document.xml":
                root = parse_preserve_ns(data)
                for tbl in root.iter(f"{W}tbl"):
                    set_table_style(tbl)
                for p in root.iter(f"{W}p"):
                    pPr = p.find(f"{W}pPr")
                    pStyle = pPr.find(f"{W}pStyle") if pPr is not None else None
                    is_cap = pStyle is not None and "Caption" in pStyle.get(f"{W}val", "")
                    if p.find(f".//{W}drawing") is not None or is_cap:
                        if pPr is None:
                            pPr = ET.Element(f"{W}pPr")
                            p.insert(0, pPr)
                        if pPr.find(f"{W}jc") is None:
                            sub(pPr, "jc", {"val": "center"})
                for pgMar in root.iter(f"{W}pgMar"):
                    for attr in ("top", "bottom", "left", "right"):
                        pgMar.set(f"{W}{attr}", "1247")
                data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            elif item.filename == "word/styles.xml":
                root = parse_preserve_ns(data)
                for rFonts in root.iter(f"{W}rFonts"):
                    rFonts.set(f"{W}ascii", "Times New Roman")
                    rFonts.set(f"{W}hAnsi", "Times New Roman")
                    rFonts.set(f"{W}eastAsia", "微软雅黑")
                data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            zout.writestr(item, data)
    shutil.move(str(tmp), str(path))
    print(f"Polished {path.name}: {path.stat().st_size:,} bytes, {media_cnt} embedded images")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python polish_docx.py <path/to/report.docx>")
    polish_docx(Path(sys.argv[1]))
