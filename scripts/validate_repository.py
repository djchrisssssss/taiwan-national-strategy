#!/usr/bin/env python3

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, timedelta
from pathlib import Path

import jsonschema

if __package__:
    from .fulltext_evidence import reference_entries, validate_evidence
else:
    from fulltext_evidence import reference_entries, validate_evidence


ROOT = Path(__file__).resolve().parents[1]
SUPPORTED_REGISTRY_STATUSES = {"reachable", "access_restricted", "missing", "other"}
BRACKETED_REFERENCE_RE = re.compile(r"\[(src-\d{3})\]")
STATISTIC_ID_RE = re.compile(r"^ch\d{2}-\d{3}$")
FULLTEXT_FILES = {
    "zh-TW": "docs/zh-TW/full-text.md",
    "en": "docs/en/full-text.md",
}
REFERENCE_HEADING_RE = re.compile(r"^## (?:參考文獻|References)\s*$")
HEADING_RE = re.compile(r"^#{1,6} ")
NUMERIC_CITATION_RE = re.compile(r"\[(\d{1,3})\](?!\()")
REFERENCE_ENTRY_RE = re.compile(r"^\[(\d{1,3})\] (.+)$")
URL_RE = re.compile(r"https?://[^\s)>\]]+")
ISO_8601_DATE_RE = re.compile(
    r"^\d{4}(?:-\d{2}(?:-\d{2})?)?(?:/\d{4}(?:-\d{2}(?:-\d{2})?)?)?$"
)
LEGACY_SOURCE_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
CHAPTER_TAG_RE = re.compile(r"^ch(?:0[0-9]|1[0-7])$")
VALID_EVIDENCE_TIERS = {
    "tier_1_primary",
    "tier_2_secondary",
    "tier_3_estimate",
    "tier_4_forward_looking",
}
VALID_CLAIM_TYPES = {
    "measured_statistic",
    "case_count",
    "geographic_measurement",
    "market_estimate",
    "policy_target",
    "scenario_or_timeline",
}
VALID_CONFIDENCE_LEVELS = {"high", "medium", "low"}
VALID_REFRESH_CYCLES = {"quarterly", "annual", "event", "static"}
# Days after `as_of` at which a data point is reported as overdue for a re-check.
# `event` points are re-checked on events, but still get a yearly backstop.
FRESHNESS_MAX_AGE_DAYS = {"quarterly": 120, "annual": 400, "event": 400}
# Quarterly and annual points whose measurement period ended longer ago than this
# are reported as old vintage (static and event points are exempt).
VINTAGE_MAX_AGE_DAYS = 366
FULL_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
VALID_VERIFICATION_MODES = {
    "official_publication_check",
    "cross_source_check",
    "single_source_check",
    "registry_case_check",
    "policy_document_check",
}
EXPECTED_STATISTICS_FILES = {
    "01": "ch01-geo-statistics.json",
    "02": "ch02-semiconductor-stats.json",
    "03": "ch03-defense-stats.json",
    "04": "ch04-ew-statistics.json",
    "05": "ch05-energy-stats.json",
    "06": "ch06-food-water-stats.json",
    "07": "ch07-biosecurity-stats.json",
    "08": "ch08-comms-statistics.json",
    "09": "ch09-financial-statistics.json",
    "10": "ch10-space-statistics.json",
    "11": "ch11-ai-statistics.json",
    "12": "ch12-quantum-statistics.json",
    "13": "ch13-cognitive-statistics.json",
    "14": "ch14-ethics-stats.json",
    "15": "ch15-international-statistics.json",
    "16": "ch16-airspace-anomaly-stats.json",
}


def load_json(relative_path: str) -> object:
    return json.loads((ROOT / relative_path).read_text())


def read_text(relative_path: str) -> str:
    return (ROOT / relative_path).read_text()


def write_json(relative_path: str, payload: object) -> None:
    (ROOT / relative_path).write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    )


def normalize_url(url: str) -> str:
    return url.rstrip("/")


def normalize_host(url: str) -> str:
    return urllib.parse.urlparse(url).netloc.lower()


def status_to_category(code: int | None) -> str:
    if code is not None and 200 <= code < 400:
        return "reachable"
    if code in {401, 403}:
        return "access_restricted"
    if code == 404:
        return "missing"
    return "other"


def fetch_status(url: str, timeout: int) -> int | None:
    if shutil.which("curl"):
        result = subprocess.run(
            [
                "curl",
                "-L",
                "-s",
                "-o",
                "/dev/null",
                "-w",
                "%{http_code}",
                "--max-time",
                str(timeout),
                "-A",
                "taiwan-national-strategy-validator/1.0",
                url,
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        code = result.stdout.strip()
        return int(code) if code.isdigit() else None

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "taiwan-national-strategy-validator/1.0"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.getcode()
    except urllib.error.HTTPError as exc:
        return exc.code
    except Exception:
        return None


def validate_bibliography(errors: list[str]) -> dict[str, object]:
    bibliography = load_json("references/bibliography.json")
    metadata = bibliography["metadata"]
    sources = bibliography["sources"]

    if metadata["total_sources"] != len(sources):
        errors.append(
            f"bibliography metadata total_sources={metadata['total_sources']} != actual {len(sources)}"
        )

    ids: set[str] = set()
    for source in sources:
        source_id = source["id"]
        if source_id in ids:
            errors.append(f"duplicate bibliography source id: {source_id}")
        ids.add(source_id)

        chapters_cited = source.get("chapters_cited", [])
        if not chapters_cited:
            errors.append(f"bibliography source {source_id} has empty chapters_cited")
        else:
            invalid_chapters = [
                chapter_id
                for chapter_id in chapters_cited
                if not CHAPTER_TAG_RE.fullmatch(chapter_id)
            ]
            if invalid_chapters:
                errors.append(
                    f"bibliography source {source_id} has invalid chapters_cited entries: "
                    + ", ".join(invalid_chapters)
                )

    type_counts = Counter(source["type"] for source in sources)
    doi_count = sum(1 for source in sources if source.get("doi"))

    return {
        "count": len(sources),
        "ids": ids,
        "type_counts": type_counts,
        "doi_count": doi_count,
    }


def validate_source_registry(
    bibliography_ids: set[str], errors: list[str]
) -> dict[str, object]:
    registry = load_json("references/source-registry.json")
    metadata = registry["metadata"]
    entries = registry["registry"]

    if metadata["total_urls"] != len(entries):
        errors.append(
            f"source-registry metadata total_urls={metadata['total_urls']} != actual {len(entries)}"
        )

    ids: set[str] = set()
    invalid_statuses = sorted(
        {entry["status"] for entry in entries if entry["status"] not in SUPPORTED_REGISTRY_STATUSES}
    )
    if invalid_statuses:
        errors.append(
            f"source-registry contains unsupported statuses: {', '.join(invalid_statuses)}"
        )

    for entry in entries:
        source_id = entry["source_id"]
        if source_id in ids:
            errors.append(f"duplicate source-registry source_id: {source_id}")
        ids.add(source_id)
        if source_id not in bibliography_ids:
            errors.append(
                f"source-registry source_id {source_id} is missing from references/bibliography.json"
            )

    missing_registry_ids = sorted(bibliography_ids - ids)
    if missing_registry_ids:
        errors.append(
            "bibliography sources missing from source-registry: "
            + ", ".join(missing_registry_ids[:20])
        )

    status_counts = Counter(entry["status"] for entry in entries)
    if "status_counts" in metadata and metadata["status_counts"] != dict(status_counts):
        errors.append("source-registry metadata status_counts does not match registry entries")

    return {
        "count": len(entries),
        "ids": ids,
        "status_counts": status_counts,
        "entries": entries,
        "metadata": metadata,
    }


def parse_statistic_reference_map() -> dict[str, set[str]]:
    statistic_sources: dict[str, set[str]] = {}

    for path in sorted((ROOT / "references/per-chapter").glob("ch*-references.md")):
        for raw_line in path.read_text().splitlines():
            line = raw_line.strip()
            if not line.startswith("|"):
                continue

            columns = [column.strip() for column in line.strip("|").split("|")]
            if len(columns) < 3:
                continue

            statistic_id = columns[0]
            if not STATISTIC_ID_RE.fullmatch(statistic_id):
                continue

            source_ids = set(BRACKETED_REFERENCE_RE.findall(columns[-1]))
            if source_ids:
                statistic_sources.setdefault(statistic_id, set()).update(source_ids)

    return statistic_sources


def validate_markdown_citations(
    bibliography_ids: set[str], registry_ids: set[str], errors: list[str]
) -> dict[str, int]:
    files = sorted((ROOT / "references/per-chapter").glob("ch*-references.md")) + [
        ROOT / "docs/en/full-text.md",
        ROOT / "docs/zh-TW/full-text.md",
    ]

    total_citations = 0
    unique_citations: set[str] = set()

    for path in files:
        cited_ids = set(BRACKETED_REFERENCE_RE.findall(path.read_text()))
        total_citations += len(cited_ids)
        unique_citations.update(cited_ids)

        missing_bibliography = sorted(cited_ids - bibliography_ids)
        if missing_bibliography:
            errors.append(
                f"{path.relative_to(ROOT)} cites source IDs missing from bibliography: "
                + ", ".join(missing_bibliography[:20])
            )

        missing_registry = sorted(cited_ids - registry_ids)
        if missing_registry:
            errors.append(
                f"{path.relative_to(ROOT)} cites source IDs missing from source-registry: "
                + ", ".join(missing_registry[:20])
            )

    return {
        "files_checked": len(files),
        "unique_citations": len(unique_citations),
        "citation_sets_checked": total_citations,
    }


def validate_statistics(errors: list[str]) -> dict[str, object]:
    schema = load_json("data/schemas/statistics-schema.json")
    validator_cls = getattr(jsonschema, "Draft202012Validator", jsonschema.Draft7Validator)
    validator = validator_cls(schema)

    total_points = 0
    verified_points = 0
    ids: set[str] = set()
    per_file_counts: dict[str, int] = {}
    evidence_tier_counts: Counter = Counter()
    claim_type_counts: Counter = Counter()
    confidence_counts: Counter = Counter()
    verification_mode_counts: Counter = Counter()

    actual_files = sorted(path.name for path in (ROOT / "data/statistics").glob("*.json"))
    expected_files = sorted(EXPECTED_STATISTICS_FILES.values())
    missing_files = sorted(set(expected_files) - set(actual_files))
    unexpected_files = sorted(set(actual_files) - set(expected_files))
    if missing_files:
        errors.append("missing expected statistics files: " + ", ".join(missing_files))
    if unexpected_files:
        errors.append("unexpected statistics files present: " + ", ".join(unexpected_files))

    for path in sorted((ROOT / "data/statistics").glob("*.json")):
        data = json.loads(path.read_text())
        expected_filename = EXPECTED_STATISTICS_FILES.get(data["chapter"])
        if expected_filename and path.name != expected_filename:
            errors.append(
                f"{path.name} does not match canonical filename for chapter {data['chapter']}: {expected_filename}"
            )
        validation_errors = sorted(
            validator.iter_errors(data), key=lambda err: list(err.absolute_path)
        )
        for err in validation_errors:
            location = "/".join(str(part) for part in err.absolute_path) or "<root>"
            errors.append(f"{path.name} schema error at {location}: {err.message}")

        stats = data["statistics"]
        per_file_counts[path.stem.split("-")[0]] = len(stats)
        total_points += len(stats)
        verified_points += sum(1 for stat in stats if stat.get("verified"))

        for stat in stats:
            stat_id = stat["id"]
            if stat_id in ids:
                errors.append(f"duplicate statistic id: {stat_id}")
            ids.add(stat_id)

            evidence_tier = stat.get("evidence_tier")
            claim_type = stat.get("claim_type")
            confidence_level = stat.get("confidence_level")
            verification_mode = stat.get("verification_mode")

            if evidence_tier not in VALID_EVIDENCE_TIERS:
                errors.append(f"{path.name} statistic {stat_id} has invalid evidence_tier {evidence_tier!r}")
            else:
                evidence_tier_counts[evidence_tier] += 1

            if claim_type not in VALID_CLAIM_TYPES:
                errors.append(f"{path.name} statistic {stat_id} has invalid claim_type {claim_type!r}")
            else:
                claim_type_counts[claim_type] += 1

            if confidence_level not in VALID_CONFIDENCE_LEVELS:
                errors.append(
                    f"{path.name} statistic {stat_id} has invalid confidence_level {confidence_level!r}"
                )
            else:
                confidence_counts[confidence_level] += 1

            if verification_mode not in VALID_VERIFICATION_MODES:
                errors.append(
                    f"{path.name} statistic {stat_id} has invalid verification_mode {verification_mode!r}"
                )
            else:
                verification_mode_counts[verification_mode] += 1

    return {
        "total_points": total_points,
        "verified_points": verified_points,
        "per_file_counts": per_file_counts,
        "evidence_tier_counts": evidence_tier_counts,
        "claim_type_counts": claim_type_counts,
        "confidence_counts": confidence_counts,
        "verification_mode_counts": verification_mode_counts,
    }


def validate_statistics_source_links(
    registry_summary: dict[str, object],
    statistic_reference_map: dict[str, set[str]],
    errors: list[str],
) -> dict[str, int]:
    registry_entries = registry_summary["entries"]
    registry_urls = {normalize_url(entry["url"]) for entry in registry_entries}
    registry_hosts = {normalize_host(entry["url"]) for entry in registry_entries}
    registry_urls_by_id = {
        entry["source_id"]: normalize_url(entry["url"]) for entry in registry_entries
    }
    registry_hosts_by_id = {
        entry["source_id"]: normalize_host(entry["url"]) for entry in registry_entries
    }

    matched = 0
    checked = 0
    unmapped = 0

    for path in sorted((ROOT / "data/statistics").glob("*.json")):
        data = json.loads(path.read_text())
        for stat in data["statistics"]:
            checked += 1
            stat_id = stat["id"]
            source_url = stat["source"]["url"]
            normalized_url = normalize_url(source_url)
            normalized_host = normalize_host(source_url)
            mapped_source_ids = statistic_reference_map.get(stat_id, set())

            if mapped_source_ids:
                candidate_urls = {
                    registry_urls_by_id[source_id]
                    for source_id in mapped_source_ids
                    if source_id in registry_urls_by_id
                }
                candidate_hosts = {
                    registry_hosts_by_id[source_id]
                    for source_id in mapped_source_ids
                    if source_id in registry_hosts_by_id
                }

                if (
                    normalized_url not in candidate_urls
                    and normalized_host not in candidate_hosts
                ):
                    errors.append(
                        f"{path.name} statistic {stat_id} source URL does not match "
                        f"its cited reference IDs {sorted(mapped_source_ids)}"
                    )
                else:
                    matched += 1
                continue

            if normalized_url in registry_urls or normalized_host in registry_hosts:
                matched += 1
            else:
                unmapped += 1

    return {
        "checked": checked,
        "matched": matched,
        "unmapped": unmapped,
    }


def validate_tabular_sources(
    bibliography_ids: set[str], registry_ids: set[str], errors: list[str]
) -> dict[str, int]:
    files = sorted((ROOT / "data/timelines").glob("*.csv")) + sorted(
        (ROOT / "data/comparisons").glob("*.csv")
    )

    rows_checked = 0
    legacy_ids = 0

    for path in files:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            if "source_id" not in (reader.fieldnames or []):
                errors.append(f"{path.relative_to(ROOT)} is missing required source_id column")
                continue

            for row_number, row in enumerate(reader, start=2):
                rows_checked += 1
                source_id = (row.get("source_id") or "").strip()

                if not source_id:
                    errors.append(
                        f"{path.relative_to(ROOT)} row {row_number} has empty source_id"
                    )
                    continue

                if source_id.startswith("src-"):
                    if source_id not in bibliography_ids:
                        errors.append(
                            f"{path.relative_to(ROOT)} row {row_number} references unknown bibliography source_id {source_id}"
                        )
                    if source_id not in registry_ids:
                        errors.append(
                            f"{path.relative_to(ROOT)} row {row_number} references unknown source-registry source_id {source_id}"
                        )
                    continue

                if not LEGACY_SOURCE_ID_RE.fullmatch(source_id):
                    errors.append(
                        f"{path.relative_to(ROOT)} row {row_number} uses malformed legacy source_id {source_id!r}"
                    )
                    continue

                legacy_ids += 1

    return {
        "files_checked": len(files),
        "rows_checked": rows_checked,
        "legacy_ids": legacy_ids,
    }


def validate_reports(
    bibliography_summary: dict[str, object],
    registry_summary: dict[str, object],
    stats_summary: dict[str, object],
    errors: list[str],
) -> None:
    total_sources = bibliography_summary["count"]
    total_urls = registry_summary["count"]
    total_points = stats_summary["total_points"]
    verified_points = stats_summary["verified_points"]
    audit_date = registry_summary["metadata"]["last_audit"]
    status_counts = registry_summary["status_counts"]
    reachable = status_counts.get("reachable", 0)
    restricted = status_counts.get("access_restricted", 0)
    missing = status_counts.get("missing", 0)
    other = status_counts.get("other", 0)
    tier_1 = stats_summary["evidence_tier_counts"].get("tier_1_primary", 0)
    tier_2 = stats_summary["evidence_tier_counts"].get("tier_2_secondary", 0)
    tier_3 = stats_summary["evidence_tier_counts"].get("tier_3_estimate", 0)
    tier_4 = stats_summary["evidence_tier_counts"].get("tier_4_forward_looking", 0)
    high_conf = stats_summary["confidence_counts"].get("high", 0)
    medium_conf = stats_summary["confidence_counts"].get("medium", 0)
    low_conf = stats_summary["confidence_counts"].get("low", 0)

    expectations = {
        "docs/en/verification-report.md": [
            f"| Report Date | {audit_date} |",
            f"| Total Sources | {total_sources} |",
            f"| Total Tracked URLs | {total_urls} |",
            f"| Total Data Points | {total_points} |",
            f"| Marked verified | {verified_points} |",
            f"| Pending | {total_points - verified_points} |",
            f"| `tier_1_primary` | {tier_1} |",
            f"| `tier_2_secondary` | {tier_2} |",
            f"| `tier_3_estimate` | {tier_3} |",
            f"| `tier_4_forward_looking` | {tier_4} |",
            f"| `high` | {high_conf} |",
            f"| `medium` | {medium_conf} |",
            f"| `low` | {low_conf} |",
            f"| URL status: `reachable` | {reachable} |",
            f"| URL status: `access_restricted` | {restricted} |",
            f"| URL status: `missing` | {missing} |",
            f"| URL status: `other` | {other} |",
            f"| All {total_sources} bibliography sources have unique `id` fields (src-001 through src-{total_sources:03d}) | PASS |",
            "Evidence tiering is now tracked separately from the binary `verified` flag.",
        ],
        "docs/zh-TW/verification-report.md": [
            f"| 報告日期 | {audit_date} |",
            f"| 來源總數 | {total_sources} |",
            f"| 追蹤 URL 總數 | {total_urls} |",
            f"| 資料點總數 | {total_points} |",
            f"| 標記已核 | {verified_points} |",
            f"| 待查 | {total_points - verified_points} |",
            f"| `tier_1_primary` | {tier_1} |",
            f"| `tier_2_secondary` | {tier_2} |",
            f"| `tier_3_estimate` | {tier_3} |",
            f"| `tier_4_forward_looking` | {tier_4} |",
            f"| `high` | {high_conf} |",
            f"| `medium` | {medium_conf} |",
            f"| `low` | {low_conf} |",
            f"| URL狀態：`reachable` | {reachable} |",
            f"| URL狀態：`access_restricted` | {restricted} |",
            f"| URL狀態：`missing` | {missing} |",
            f"| URL狀態：`other` | {other} |",
            f"| 全部 {total_sources} 個來源具有唯一 `id` 欄位（src-001 至 src-{total_sources:03d}） | 通過 |",
            "證據層級已與二元 `verified` 旗標分開追蹤。",
        ],
    }

    for relative_path, snippets in expectations.items():
        text = read_text(relative_path).split("<!-- historical-snapshot -->")[0]
        for snippet in snippets:
            if snippet not in text:
                errors.append(f"{relative_path} is missing expected snippet: {snippet}")


def parse_fulltext(relative_path: str) -> dict[str, object]:
    lines = read_text(relative_path).split("\n")
    end = next(i for i, line in enumerate(lines) if REFERENCE_HEADING_RE.match(line))
    body, tail = lines[:end], lines[end + 1 :]

    references: dict[int, str] = {}
    duplicates: list[int] = []
    for line in tail:
        match = REFERENCE_ENTRY_RE.match(line)
        if match:
            number = int(match.group(1))
            if number in references:
                duplicates.append(number)
            references[number] = match.group(2)

    # One entry per heading: (heading text, citation numbers in order, directly under it).
    sections: list[tuple[str, list[int]]] = []
    for line in body:
        if HEADING_RE.match(line):
            sections.append((line.lstrip("#").strip(), []))
        elif sections:
            sections[-1][1].extend(int(n) for n in NUMERIC_CITATION_RE.findall(line))

    cited = {n for _, numbers in sections for n in numbers}
    return {
        "references": references,
        "duplicates": duplicates,
        "sections": sections,
        "cited": cited,
    }


def reference_fingerprint(entry: str) -> tuple[set[str], set[str]]:
    urls = {
        url.rstrip(".,;:，。；").lower().rstrip("/") for url in URL_RE.findall(entry)
    }
    words = {w for w in re.findall(r"[a-z0-9]{4,}", URL_RE.sub(" ", entry).lower())}
    return urls, words


def compare_reference_entries(zh_entry: str, en_entry: str) -> str:
    if zh_entry == en_entry:
        return "same"
    zh_urls, zh_words = reference_fingerprint(zh_entry)
    en_urls, en_words = reference_fingerprint(en_entry)
    if zh_urls and en_urls:
        return "same" if zh_urls & en_urls else "different"
    if len(zh_words) < 3 or len(en_words) < 3:
        return "not_comparable"
    overlap = len(zh_words & en_words) / len(zh_words | en_words)
    return "same" if overlap >= 0.4 else "different"


def validate_fulltext_citations(
    errors: list[str], warnings: list[str]
) -> dict[str, object]:
    parsed = {lang: parse_fulltext(path) for lang, path in FULLTEXT_FILES.items()}
    report: dict[str, object] = {"languages": {}}

    expected = reference_entries()
    for lang, data in parsed.items():
        references = data["references"]
        if references != expected:
            errors.append(f"{lang}: reference list differs from shared catalog. Run python3 scripts/fulltext_evidence.py.")
        undefined = sorted(data["cited"] - set(references))
        if undefined:
            errors.append(
                f"{FULLTEXT_FILES[lang]} cites numbers with no reference entry: "
                + ", ".join(f"[{n}]" for n in undefined[:20])
            )
        if data["duplicates"]:
            errors.append(
                f"{FULLTEXT_FILES[lang]} defines reference numbers more than once: "
                + ", ".join(f"[{n}]" for n in sorted(set(data["duplicates"])))
            )
        gaps = [n for n in range(1, max(references) + 1) if n not in references]
        if gaps:
            warnings.append(
                f"{FULLTEXT_FILES[lang]} reference numbering has gaps: "
                + ", ".join(f"[{n}]" for n in gaps)
            )
        never_cited = sorted(set(references) - data["cited"])
        report["languages"][lang] = {
            "references": len(references),
            "cited_unique": len(data["cited"]),
            "never_cited": never_cited,
        }
        warnings.append(
            f"{FULLTEXT_FILES[lang]}: {len(never_cited)} of {len(references)} "
            "reference entries are never cited in the body"
        )

    zh, en = parsed["zh-TW"], parsed["en"]
    verdicts = {"same": [], "different": [], "not_comparable": []}
    for number in sorted(set(zh["references"]) & set(en["references"])):
        verdict = compare_reference_entries(
            zh["references"][number], en["references"][number]
        )
        verdicts[verdict].append(number)
    report["reference_parity"] = verdicts
    warnings.append(
        "zh/en reference parity: "
        f"{len(verdicts['same'])} same source, {len(verdicts['different'])} different, "
        f"{len(verdicts['not_comparable'])} not comparable"
    )

    mismatched_sections: list[tuple[int, str, list[int], list[int]]] = []
    if len(zh["sections"]) != len(en["sections"]):
        errors.append(
            f"zh/en heading counts differ ({len(zh['sections'])} vs {len(en['sections'])}); "
            "section-level citation parity was not checked"
        )
    else:
        for index, ((zh_head, zh_seq), (_, en_seq)) in enumerate(
            zip(zh["sections"], en["sections"]), start=1
        ):
            if zh_seq != en_seq:
                mismatched_sections.append((index, zh_head, zh_seq, en_seq))
        if mismatched_sections:
            errors.append(f"Citation order differs in {len(mismatched_sections)} bilingual sections")
        warnings.append(
            f"zh/en per-section citation sequences differ in {len(mismatched_sections)} "
            f"of {len(zh['sections'])} headings"
        )
    report["section_parity"] = mismatched_sections
    report["parsed"] = parsed
    return report


def write_citation_parity_report(relative_path: str, report: dict[str, object]) -> None:
    parsed = report["parsed"]
    zh_refs, en_refs = parsed["zh-TW"]["references"], parsed["en"]["references"]
    verdicts = report["reference_parity"]
    sections = report["section_parity"]
    out = [
        "# Citation Parity Report",
        "",
        "Generated by `python3 scripts/validate_repository.py --write-parity-report`. "
        "Both editions must match the shared catalog and have identical citation order under "
        "corresponding headings. This structural test cannot establish support for each claim. "
        "See [legacy alternatives](../references/legacy-en-review.json) for sources pending editorial review.",
        "",
        "## Summary",
        "",
        "| Item | Count |",
        "|---|---|",
        f"| Reference numbers pointing to the same source | {len(verdicts['same'])} |",
        f"| Reference numbers pointing to different sources | {len(verdicts['different'])} |",
        f"| Reference numbers not automatically comparable | {len(verdicts['not_comparable'])} |",
        f"| Headings whose citation sequence differs between languages | {len(sections)} |",
    ]
    for lang in ("zh-TW", "en"):
        info = report["languages"][lang]
        out.append(
            f"| `{lang}` reference entries never cited in the body | "
            f"{len(info['never_cited'])} of {info['references']} |"
        )
    out += ["", "## Reference numbers pointing to different sources", ""]
    out += ["| # | zh-TW entry | en entry |", "|---|---|---|"]
    for n in verdicts["different"]:
        zh_text = zh_refs[n][:110].replace("|", "\\|")
        en_text = en_refs[n][:110].replace("|", "\\|")
        out.append(f"| [{n}] | {zh_text} | {en_text} |")
    out += ["", "## Reference numbers not automatically comparable", ""]
    out.append(", ".join(f"[{n}]" for n in verdicts["not_comparable"]) or "none")
    out += ["", "## Headings with different citation sequences", ""]
    out += ["| Heading # | Heading (zh-TW) | zh-TW citations | en citations |", "|---|---|---|---|"]
    for index, head, zh_seq, en_seq in sections:
        zh_s = " ".join(f"[{n}]" for n in zh_seq) or "—"
        en_s = " ".join(f"[{n}]" for n in en_seq) or "—"
        out.append(f"| {index} | {head[:50].replace('|', '/')} | {zh_s} | {en_s} |")
    for lang in ("zh-TW", "en"):
        never = report["languages"][lang]["never_cited"]
        out += ["", f"## Never cited in `{lang}` body", ""]
        out.append(", ".join(f"[{n}]" for n in never) or "none")
    (ROOT / relative_path).write_text("\n".join(out) + "\n")


def validate_statistics_dates(errors: list[str]) -> None:
    for path in sorted((ROOT / "data/statistics").glob("*.json")):
        payload = json.loads(path.read_text())
        values = [("last_updated", payload.get("last_updated"))]
        values += [
            (item.get("id", "?"), item.get("date")) for item in payload["statistics"]
        ]
        for label, value in values:
            if not isinstance(value, str) or not ISO_8601_DATE_RE.match(value):
                errors.append(
                    f"{path.relative_to(ROOT)} {label}: date {value!r} is not ISO 8601 "
                    "(YYYY, YYYY-MM, YYYY-MM-DD, or an interval start/end)"
                )


def period_end(value: str) -> date | None:
    """Last day covered by an ISO 8601 year, month, day or interval (end side)."""
    end = value.split("/")[-1]
    parts = end.split("-")
    try:
        year = int(parts[0])
        if len(parts) == 1:
            return date(year, 12, 31)
        month = int(parts[1])
        if len(parts) == 2:
            first_of_next = date(year + (month == 12), month % 12 + 1, 1)
            return first_of_next - timedelta(days=1)
        return date(year, month, int(parts[2]))
    except ValueError:
        return None


def validate_statistics_freshness(
    errors: list[str], warnings: list[str], today: date
) -> dict[str, int]:
    """Hard-fail on malformed freshness fields; report overdue and old-vintage points."""
    overdue_total = 0
    old_vintage_total = 0
    for path in sorted((ROOT / "data/statistics").glob("*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        overdue: list[str] = []
        old_vintage: list[str] = []
        for item in payload["statistics"]:
            stat_id = item.get("id", "?")
            cycle = item.get("refresh_cycle")
            as_of_raw = item.get("as_of")
            if cycle not in VALID_REFRESH_CYCLES:
                errors.append(f"{path.name} {stat_id}: invalid refresh_cycle {cycle!r}")
                continue
            if not isinstance(as_of_raw, str) or not FULL_DATE_RE.match(as_of_raw):
                errors.append(f"{path.name} {stat_id}: as_of {as_of_raw!r} is not YYYY-MM-DD")
                continue
            try:
                as_of = date.fromisoformat(as_of_raw)
            except ValueError:
                errors.append(f"{path.name} {stat_id}: as_of {as_of_raw!r} is not a real date")
                continue
            if as_of > today:
                errors.append(f"{path.name} {stat_id}: as_of {as_of_raw} is in the future")
                continue
            if cycle == "static":
                continue
            if (today - as_of).days > FRESHNESS_MAX_AGE_DAYS[cycle]:
                overdue.append(f"{stat_id} ({cycle})")
            if cycle in {"quarterly", "annual"}:
                ended = period_end(str(item.get("date", "")))
                if ended is not None and (today - ended).days > VINTAGE_MAX_AGE_DAYS:
                    old_vintage.append(stat_id)
        if overdue:
            overdue_total += len(overdue)
            warnings.append(
                f"{path.name}: {len(overdue)} data point(s) past their re-check interval "
                f"as of {today}: " + ", ".join(overdue)
            )
        if old_vintage:
            old_vintage_total += len(old_vintage)
            warnings.append(
                f"{path.name}: {len(old_vintage)} quarterly/annual data point(s) whose "
                f"measurement period ended more than 12 months before {today}: "
                + ", ".join(old_vintage)
            )
    return {"overdue": overdue_total, "old_vintage": old_vintage_total}


def audit_urls(
    timeout: int,
) -> tuple[list[dict[str, object]], Counter, Counter]:
    registry = load_json("references/source-registry.json")
    entries = registry["registry"]

    results: list[dict[str, object]] = []
    code_counts: Counter = Counter()
    category_counts: Counter = Counter()

    def check(entry: dict[str, object]) -> dict[str, object]:
        code = fetch_status(entry["url"], timeout)
        category = status_to_category(code)
        return {
            "source_id": entry["source_id"],
            "url": entry["url"],
            "http_code": code,
            "category": category,
        }

    with ThreadPoolExecutor(max_workers=12) as executor:
        futures = [executor.submit(check, entry) for entry in entries]
        for future in as_completed(futures):
            result = future.result()
            results.append(result)
            code_counts[str(result["http_code"]) if result["http_code"] is not None else "ERR"] += 1
            category_counts[result["category"]] += 1

    return sorted(results, key=lambda item: item["source_id"]), code_counts, category_counts


def sync_url_statuses(results: list[dict[str, object]]) -> None:
    payload = load_json("references/source-registry.json")
    entries = payload["registry"]
    result_map = {result["source_id"]: result for result in results}
    today = date.today().isoformat()

    for entry in entries:
        result = result_map[entry["source_id"]]
        entry["status"] = result["category"]
        entry["last_checked"] = today

    status_counts = Counter(entry["status"] for entry in entries)
    payload["metadata"]["last_audit"] = today
    payload["metadata"]["total_urls"] = len(entries)
    payload["metadata"]["audit_method"] = "automated_http_spot_check + manual_review"
    payload["metadata"]["status_counts"] = dict(status_counts)
    payload["metadata"].pop("verified_count", None)

    write_json("references/source-registry.json", payload)


def check_urls(
    timeout: int,
    enforce_registry_status: bool,
    sync_registry_status: bool,
    errors: list[str],
) -> Counter:
    results, code_counts, category_counts = audit_urls(timeout)

    if sync_registry_status:
        sync_url_statuses(results)
        registry = load_json("references/source-registry.json")
        registry_statuses = {entry["source_id"]: entry["status"] for entry in registry["registry"]}
    else:
        registry = load_json("references/source-registry.json")
        registry_statuses = {entry["source_id"]: entry["status"] for entry in registry["registry"]}

    for result in results:
        code = result["http_code"]
        http_label = code if code is not None else "ERR"
        print(f"{http_label}\t{result['category']}\t{result['source_id']}\t{result['url']}")
        if enforce_registry_status and registry_statuses[result["source_id"]] != result["category"]:
            errors.append(
                "live URL status mismatch for "
                f"{result['source_id']}: registry={registry_statuses[result['source_id']]} "
                f"live={result['category']} (http={http_label})"
            )

    return category_counts


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check-urls",
        action="store_true",
        help="Run live HTTP checks against references/source-registry.json.",
    )
    parser.add_argument(
        "--sync-url-status",
        action="store_true",
        help="Update references/source-registry.json with live URL status categories.",
    )
    parser.add_argument(
        "--enforce-url-status",
        action="store_true",
        help="Fail if live URL status categories do not match references/source-registry.json.",
    )
    parser.add_argument(
        "--write-parity-report",
        action="store_true",
        help="Write docs/citation-parity-report.md with the zh/en citation parity details.",
    )
    parser.add_argument(
        "--today",
        type=date.fromisoformat,
        default=None,
        help="Override today's date (YYYY-MM-DD) for the data freshness check.",
    )
    parser.add_argument(
        "--url-timeout",
        type=int,
        default=8,
        help="Timeout in seconds for each URL request.",
    )
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    bibliography_summary = validate_bibliography(errors)
    registry_summary = validate_source_registry(bibliography_summary["ids"], errors)
    citation_summary = validate_markdown_citations(
        bibliography_summary["ids"], registry_summary["ids"], errors
    )
    statistic_reference_map = parse_statistic_reference_map()
    stats_summary = validate_statistics(errors)
    stats_link_summary = validate_statistics_source_links(
        registry_summary, statistic_reference_map, errors
    )
    tabular_summary = validate_tabular_sources(
        bibliography_summary["ids"], registry_summary["ids"], errors
    )
    validate_reports(bibliography_summary, registry_summary, stats_summary, errors)
    validate_statistics_dates(errors)
    freshness_summary = validate_statistics_freshness(
        errors, warnings, args.today or date.today()
    )
    validate_evidence(errors)
    fulltext_report = validate_fulltext_citations(errors, warnings)
    if args.write_parity_report:
        write_citation_parity_report("docs/citation-parity-report.md", fulltext_report)

    if args.check_urls or args.sync_url_status:
        category_counts = check_urls(
            args.url_timeout,
            args.enforce_url_status,
            args.sync_url_status,
            errors,
        )
        print("url audit summary:")
        print(json.dumps(dict(category_counts), indent=2, sort_keys=True))

    if warnings:
        print("report-only findings (do not fail validation):")
        for warning in warnings:
            print(f"- {warning}")

    if errors:
        print("validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("local consistency checks passed")
    print(
        json.dumps(
            {
                "bibliography_sources": bibliography_summary["count"],
                "tracked_urls": registry_summary["count"],
                "quantitative_data_points": stats_summary["total_points"],
                "verified_data_points": stats_summary["verified_points"],
                "evidence_tier_1_points": stats_summary["evidence_tier_counts"].get(
                    "tier_1_primary", 0
                ),
                "evidence_tier_4_points": stats_summary["evidence_tier_counts"].get(
                    "tier_4_forward_looking", 0
                ),
                "markdown_citation_files_checked": citation_summary["files_checked"],
                "statistics_source_links_matched": stats_link_summary["matched"],
                "tabular_rows_checked": tabular_summary["rows_checked"],
                "overdue_data_points": freshness_summary["overdue"],
                "old_vintage_data_points": freshness_summary["old_vintage"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
