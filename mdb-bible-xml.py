#!/usr/bin/env python3

import argparse
import subprocess
import csv
import xml.etree.ElementTree as ET
import tempfile
import os
import sys


def run_mdb_export(mdb_file, table):
    """Run mdb-export and return CSV rows."""
    try:
        result = subprocess.run(
            ["mdb-export", mdb_file, table],
            capture_output=True,
            text=True,
            check=True
        )
    except subprocess.CalledProcessError as e:
        print(f"Error exporting table {table}")
        print(e.stderr)
        sys.exit(1)

    lines = result.stdout.splitlines()
    reader = csv.DictReader(lines)
    return list(reader)


def build_structure_map(rows):
    """Map book IDs to book metadata."""
    books = {}

    for row in rows:
        books[row["ID"]] = {
            "name": row["DisplayTitle"],
            "abbr": row["Abbreviation"]
        }

    return books

def get_testament(book_id):
    """Return testament name based on book id."""
    book_id = int(book_id)

    if book_id <= 39:
        return "Old"
    return "New"

def build_bible_tree(bible_rows, books):
    """Build XML tree grouped by testament."""

    data = {}

    for row in bible_rows:
        book = row["Book"]
        chapter = row["Chapter"]
        verse = row["Verse"]
        text = row["Scripture"]

        data.setdefault(book, {})
        data[book].setdefault(chapter, [])
        data[book][chapter].append((verse, text))

    root = ET.Element("bible")

    # Create testament nodes
    old_testament = ET.SubElement(root, "testament", name="Old")
    new_testament = ET.SubElement(root, "testament", name="New")

    for book_id in sorted(data, key=lambda x: int(x)):

        testament = get_testament(book_id)

        if testament == "Old":
            parent = old_testament
        else:
            parent = new_testament

        book_info = books.get(book_id, {})

        book_el = ET.SubElement(
            parent,
            "book",
            id=book_id,
            name=book_info.get("name", ""),
            abbr=book_info.get("abbr", "")
        )

        for chapter_id in sorted(data[book_id], key=lambda x: int(x)):

            chapter_el = ET.SubElement(
                book_el,
                "chapter",
                number=chapter_id
            )

            for verse_id, text in data[book_id][chapter_id]:

                verse_el = ET.SubElement(
                    chapter_el,
                    "verse",
                    number=verse_id
                )

                verse_el.text = text

    return root

def main():

    parser = argparse.ArgumentParser(
        description="Convert MDB Bible database to OBS-compatible XML"
    )

    parser.add_argument(
        "mdb",
        help="Input MDB file"
    )

    parser.add_argument(
        "xml",
        help="Output XML file"
    )

    args = parser.parse_args()

    if not os.path.exists(args.mdb):
        print("MDB file not found")
        sys.exit(1)

    print("Exporting tables with mdb-export...")

    bible_rows = run_mdb_export(args.mdb, "Bible")
    structure_rows = run_mdb_export(args.mdb, "Structure")

    print("Building XML...")

    books = build_structure_map(structure_rows)
    root = build_bible_tree(bible_rows, books)

    tree = ET.ElementTree(root)
    tree.write(args.xml, encoding="utf-8", xml_declaration=True)

    print(f"Done. XML written to: {args.xml}")


if __name__ == "__main__":
    main()
