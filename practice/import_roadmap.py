"""Regenerate the roadmap from the local Excel workbook."""

import argparse
import json
import posixpath
import re
from datetime import date, timedelta
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def relationships(archive, part):
    folder, name = posixpath.split(part)
    path = posixpath.join(folder, "_rels", f"{name}.rels")
    return {
        node.attrib["Id"]: node.attrib["Target"]
        for node in ET.fromstring(archive.read(path))
    }


def import_roadmap(workbook_path):
    with ZipFile(workbook_path) as archive:
        workbook = "xl/workbook.xml"
        sheets = ET.fromstring(archive.read(workbook)).findall(".//{*}sheet")
        sheet = next(node for node in sheets if node.attrib["name"] == "Lộ trình")
        target = relationships(archive, workbook)[sheet.attrib[REL]]
        part = target.lstrip("/") if target.startswith("/") else posixpath.normpath(
            posixpath.join("xl", target)
        )
        shared = []
        if "xl/sharedStrings.xml" in archive.namelist():
            shared = [
                "".join(text.text or "" for text in item.findall(".//{*}t"))
                for item in ET.fromstring(archive.read("xl/sharedStrings.xml"))
            ]
        contents = ET.fromstring(archive.read(part))
        links = relationships(archive, part)
        exercise_urls = {
            cell.attrib["ref"]: links[cell.attrib[REL]]
            for cell in contents.findall(".//{*}hyperlink")
        }
    roadmap = []
    for row in contents.findall(".//{*}row"):
        number = int(row.attrib["r"])
        if number < 7:
            continue
        cells = {}
        for cell in row.findall("{*}c"):
            address = cell.attrib["r"]
            value = cell.findtext("{*}v", "")
            if cell.attrib.get("t") == "s":
                value = shared[int(value)]
            elif cell.attrib.get("t") == "inlineStr":
                value = "".join(text.text or "" for text in cell.findall(".//{*}t"))
            cells[address.rstrip("0123456789")] = value
        if not cells.get("A") or not cells.get("B"):
            continue
        week, title = int(cells["A"]), cells["B"]
        start = date(1899, 12, 30) + timedelta(days=int(cells["F"]))
        url = exercise_urls.get(f"B{number}")
        match = re.fullmatch(r"(\d+)\. (.+)", title)
        entry = {
            "week": week, "title": title, "difficulty": cells["C"],
            "topic": cells["E"], "start": start.isoformat(),
            "note": cells.get("H", ""), "phase": cells["I"],
        }
        if url:
            if not match or not re.fullmatch(r"https://leetcode\.com/problems/[a-z0-9-]+/", url):
                raise ValueError(f"Invalid problem on row {number}")
            entry.update(id=match[1], title=match[2], url=url)
        else:
            entry["id"] = f"review-{week}-{sum(item['week'] == week for item in roadmap) + 1}"
        roadmap.append(entry)
    return roadmap


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    data = json.dumps(import_roadmap(args.workbook), ensure_ascii=False, indent=2) + "\n"
    (ROOT / "roadmap.json").write_text(data, encoding="utf-8")
