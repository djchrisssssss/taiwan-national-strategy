"""Build a citation-to-chapter concordance without treating URLs as verification."""
import argparse
import csv
import io
import re
from collections import defaultdict

if __package__:
    from .fulltext_evidence import DOCS, HEADING, ROOT, read, reference_entries
else:
    from fulltext_evidence import DOCS, HEADING, ROOT, read, reference_entries

DEST = ROOT / "references/citation-index.csv"
URL = re.compile(r"https?://[^\s]+")
NUMBER = re.compile(r"\[(\d{1,3})\](?!\()")


def locations(text):
    body, _ = HEADING.split(text)
    chapter = -2  # document title, then Chapter 0
    positions = defaultdict(list)
    for line in body.splitlines():
        if line.startswith("# "):
            chapter += 1
        for number in NUMBER.findall(line):
            positions[int(number)].append(f"ch{chapter:02d}" if chapter >= 0 else "front")
    if chapter != 17:
        raise ValueError("Expected an overview, 16 domains and a conclusion")
    return dict(positions)


def render():
    zh, en = (locations(p.read_text(encoding="utf-8")) for p in DOCS)
    records = reference_entries()
    if zh != en or not set(zh) <= records.keys():
        raise ValueError("Resolve unmatched citations before publishing the index")
    ids = defaultdict(list)
    for entry in read("references/source-registry.json")["registry"]:
        ids[entry["url"]].append(entry["source_id"])
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["number", "body_uses_per_language", "chapters", "link_scope",
                     "registry_ids_by_exact_url", "urls", "reference"])
    for num, record in sorted(records.items()):
        seen = zh.get(num, [])
        urls = URL.findall(record)
        matches = sorted({key for url in urls for key in ids[url]})
        scope = "no_url" if not urls else ("registered" if all(ids[u] for u in urls) else "direct")
        writer.writerow([num, len(seen), " ".join(dict.fromkeys(seen)), scope,
                         " ".join(matches), " ".join(urls), record])
    return output.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="Rebuild the chapter index")
    args = parser.parse_args()
    if args.write:
        DEST.write_text(render(), encoding="utf-8")
    elif DEST.read_text(encoding="utf-8") != render():
        raise SystemExit("Stale citation index. Run python3 scripts/citation_index.py --write")
