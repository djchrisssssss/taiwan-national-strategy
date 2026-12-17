"""Render both reference lists and check the quantitative claims bound to source records."""

import json
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = [ROOT / "docs" / lang / "full-text.md" for lang in ("zh-TW", "en")]
HEADING = re.compile(r"^## (?:參考文獻|References)$", re.MULTILINE)
MARK = re.compile(
    r"(?<![\d.,+\-])(\d[\d,]*(?:\.\d+)?)<!--stat:(ch\d{2}-\d{3}):([^:]+):([^>]+)-->"
)
LEGACY_STAT = re.compile(r"\[ch(\d{1,2})-(\d{3})\]")


def read(path):
    return json.loads((ROOT / path).read_text())


def reference_entries():
    catalog = read("references/fulltext-sources.json")
    sources = {s["id"]: s for s in read("references/bibliography.json")["sources"]}
    records = {}
    for key, entry in catalog.items():
        if re.fullmatch(r"src-\d{3}", entry):
            src = sources[entry]
            if src["fulltext_number"] != int(key):
                raise ValueError(f"citation [{key}] differs from {entry}")
            entry = (
                f"{src['authors'][0].rstrip('.')}. {src['title']} ({src['date']}). "
                f"{src['locator'].rstrip('.')}. {src['url']} [{entry}]"
            )
        records[int(key)] = entry
    return records


def reference_tail(body, lang):
    entries = reference_entries()
    cited = {int(k) for k in re.findall(r"\[(\d{1,3})\](?!\()", body)}
    def group(keys):
        return "\n\n".join(f"[{n}] {entries[n]}" for n in sorted(keys))

    label = ("正文未直接引用的書目（含統計附錄與歷史資料）" if lang == "zh-TW"
             else "Sources outside the main text, including the statistical appendix and historical material")
    return (group(entries.keys() & cited) + "\n\n<details>\n<summary>" + label + "</summary>\n\n"
            + group(entries.keys() - cited) + "\n\n</details>\n")


def render():
    for path in DOCS:
        text = path.read_text()
        heading = HEADING.search(text)
        if not heading:
            raise ValueError(f"Missing references heading in {path}")
        prefix = text[:heading.end()]
        path.write_text(prefix + "\n\n" + reference_tail(prefix, path.parent.name))


# Published tables use units of 100 million or 10 thousand. Convert exactly
# for English readers while checking the underlying figure in both editions.
EN_UNITS = {
    "NT$100 million": ("NT$ billion", 10),
    "NT$ thousand": ("NT$ billion", 1000000),
    "ten thousand messages, strict lower bound": ("million messages, strict lower bound", 100),
}


def display_value(point, lang):
    value, unit = point["value"], point["unit"]
    if lang == "en" and unit in EN_UNITS:
        unit, divisor = EN_UNITS[unit]
        value = Decimal(str(value)) / divisor
    return format(value, ","), unit


def check_markers(body, points, bindings, name, errors):
    for chapter, index in LEGACY_STAT.findall(body):
        key = f"ch{int(chapter):02d}-{index}"
        if points.get(key, {}).get("verified") is not True:
            errors.append(f"{name}: legacy citation {key} is unknown or unverified")

    found = Counter()
    for match in MARK.finditer(body):
        value, key, period, unit = match.groups()
        found[key] += 1
        point = points.get(key)
        if key not in bindings or not point or point.get("verified") is not True:
            errors.append(f"{name}: {key} is unknown or unverified")
            continue
        if not isinstance(point["value"], (int, float)):
            errors.append(f"{name}: {key} needs a numeric value")
            continue
        number, display_unit = display_value(point, name)
        if (value, period, unit) != (number, point["date"], display_unit):
            errors.append(f"{name}: {key} value, period or unit differs from statistics")
    expected = Counter({k: v["occurrences"] for k, v in bindings.items()})
    if found != expected or sum(found.values()) != body.count("<!--stat:"):
        errors.append(f"{name}: malformed or missing statistic bindings {expected-found}, extra {found-expected}")


def validate_evidence(errors):
    points = {
        p["id"]: p
        for path in (ROOT / "data/statistics").glob("*.json")
        for p in read(path)["statistics"]
    }
    bindings = read("references/fulltext-statistics.json")
    sources = {s["id"]: s for s in read("references/bibliography.json")["sources"]}
    registry = {r["source_id"]: r["url"] for r in read("references/source-registry.json")["registry"]}
    for source_id, source in sources.items():
        if "fulltext_number" in source and registry.get(source_id) != source["url"]:
            errors.append(f"{source_id}: bibliography and registry URLs differ")
    for key, point in points.items():
        if not point.get("verified") and not point.get("verification_note", "").strip():
            errors.append(f"{key}: unresolved statistic needs a verification note")
        if point["value"] == "unverified" and point.get("verified"):
            errors.append(f"{key}: unresolved value marked verified")
    for key, binding in bindings.items():
        src = sources.get(binding["source_id"])
        if not src or not src.get("verified") or not src.get("locator"):
            errors.append(f"{key}: missing verified source or locator")
        elif (key not in points or points[key]["source"]["url"] != src["url"]
              or registry.get(src["id"]) != src["url"]):
            errors.append(f"{key}: source URL mismatch")
    for path in DOCS:
        tail = path.read_text()
        body = HEADING.split(tail)[0]
        if not tail.endswith("\n\n" + reference_tail(body, path.parent.name)):
            errors.append(f"{path}: stale active or archived references. Run scripts/fulltext_evidence.py")
        check_markers(body, points, bindings, path.parent.name, errors)


if __name__ == "__main__":
    render()
