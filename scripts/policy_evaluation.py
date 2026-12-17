"""Rebuild the local samples and DSP estimates from the cited public tables.

Run with --fetch to verify against the pinned official downloads. Default mode
uses the small checked-in files and performs no network requests.
"""

import argparse
import csv
import hashlib
import io
import json
import subprocess
import zipfile
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "data" / "evaluation"
HASHES = json.loads((DIR / "inputs.json").read_text(encoding="utf-8"))
BIB = {s["id"]: s for s in json.loads((ROOT / "references/bibliography.json").read_text())["sources"]}


def read(name):
    with (DIR / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def csv_text(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def fetch(key):
    desc = HASHES["files"][key]
    url = BIB[desc["source_id"]]["url"]
    data = subprocess.check_output(["curl", "--proto", "=https", "--proto-redir", "=https",
                                    "--max-time", "90", "--fail", "--silent", "--show-error",
                                    "--location", "--", url])
    if key == "dsp":
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            data = z.read("DigitalSocietyProject-v8-CSV/DSP_CY_v8.csv")
    if hashlib.sha256(data).hexdigest() != desc["sha256"]:
        raise ValueError(f"{key} has changed. Inspect the revision before updating the sample.")
    return data


def survey(raw):
    """Order unrounded, published v8 estimates. Lower scores mean more frequent."""
    by_year = defaultdict(list)
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        year = int(row["year"])
        field = "v2smfordom"
        if not 2017 <= year <= 2025 or row[field] in ("", "NA"):
            continue
        coders = row[field + "_nr"]
        if coders in ("", "NA") or int(coders) < 4:
            continue
        scores = [Decimal(row[field + x]) for x in ("", "_codelow", "_codehigh")]
        by_year[year].append((row["country_text_id"], *scores, int(coders)))
    results = []
    for year in range(2017, 2026):
        sample = by_year[year]
        if len({s[0] for s in sample}) != len(sample):
            raise ValueError("Repeated country in a single year")
        (_, score, low, high, raters), = [x for x in sample if x[0] == "TWN"]
        results.append(dict(year=year, eligible=len(sample), tw_raters=raters, estimate=score,
                            low68=low, high68=high, rank=1 + sum(x[1] < score for x in sample),
                            ties_other=sum(x[1] == score for x in sample) - 1,
                            overlaps_other=sum(x[2] <= high and low <= x[3] for x in sample) - 1,
                            source_id=HASHES["files"]["dsp"]["source_id"]))
    return results


def census(raw, month, villages):
    codes = {v["village_code"]: v["name_zh"] for v in villages}
    result = []
    for r in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        code = r["區域別代碼"]
        if code not in codes:
            continue
        if r["統計年月"] != month or r["區域別"] + r["村里"] != codes[code]:
            raise ValueError(f"Changed month or village for {code}")
        ages = [sum(int(r[str(age) + ("歲以上-" if age == 100 else "歲-") + sex])
                    for sex in ("男", "女")) for age in range(101)]
        if sum(ages) != int(r["人口數"]):
            raise ValueError(f"Inconsistent age totals for {code}")
        result.append(dict(month=month, village_code=code, households=int(r["戶數"]),
                           population=sum(ages), age65plus=sum(ages[65:]),
                           source_id=HASHES["files"][month]["source_id"]))
    if sorted(codes) != sorted(r["village_code"] for r in result):
        raise ValueError("Missing or duplicate census key")
    return sorted(result, key=lambda r: r["village_code"])


def coverage(raw):
    """Select the four parent jurisdictions, without assigning an observation year."""
    names = {"4": "臺南市", "5": "高雄市", "10": "南投縣", "16": "澎湖縣"}
    results = []
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        key = row["序號"]
        if key not in names:
            continue
        if "".join(row["縣市別"].split()) != names[key]:
            raise ValueError("Recheck jurisdiction mapping")
        total = int(row["行政區域人口數(人)"])
        served = int(row["供水人口數(人)"])
        pct = round(100 * served / total, 2)
        if not 0 <= served <= total or pct != float(row["普及率(%)"]):
            raise ValueError("Coverage differs from the published rate")
        results.append(dict(row=key, name_zh=names[key], population=total, served=served,
                            pct=f"{pct:.2f}", period="unknown", source_id=HASHES["files"]["water"]["source_id"]))
    if [r["row"] for r in results] != list(names):
        raise ValueError("Missing, reordered or duplicated jurisdiction")
    return results


def local_cases(villages, counts):
    grouped = defaultdict(list)
    indexed = {(r["month"], r["village_code"]): r for r in counts}
    if len(indexed) != len(counts):
        raise ValueError("Repeated census key")
    if len({r["village_code"] for r in villages}) != len(villages):
        raise ValueError("Repeated village in the six selected records")
    for v in villages:
        grouped[v["case"]].append(v)
    result = []
    for case, group in sorted(grouped.items()):
        if len({(g["source_id"], g["effective_local"], g["stratum"]) for g in group}) != 1:
            raise ValueError("Do not pool entries from one bulletin")

        def total(month, field):
            return sum(int(indexed[month, v["village_code"]][field]) for v in group)
        population = total("11509", "population")
        older = total("11509", "age65plus")
        result.append(dict(case=case, stratum=group[0]["stratum"], date=group[0]["effective_local"][:10],
                           villages=len(group), households_sep=total("11509", "households"),
                           households_nov=total("11511", "households"), persons_sep=population,
                           age65plus_sep=older, age65plus_pct=round(100 * older / population, 1),
                           source_id=group[0]["source_id"]))
    return result


def compare(cost, base, trial, cap):
    if min(cost, base, trial) < 0 or cap <= 0:
        raise ValueError("Invalid comparison")
    gain = trial - base
    return dict(extra=gain, ntd_per_extra=round(cost / gain, 2) if gain > 0 else "",
                minimum_extra=max(1, (cost + cap - 1) // cap),
                meets_cap=int(gain > 0 and cost <= cap * gain))


def scenarios(config):
    """One billing month. Use tenths of a dollar until the whole bill is known."""
    a = config
    results = []
    for villages in (1, 3):
        n = villages * a["sample_per_village"]
        staff = a["hours"] * a["hourly_value"]
        for account in ("existing", "new"):
            for network, rate in a["tenths_per_message"].items():
                message_tenths = rate * n * a["segments_per_household"]
                if message_tenths >= 30000:
                    raise ValueError("Reprice at the published discount tiers")
                fees = (message_tenths + 9) // 10
                if account == "new":
                    fees = a["setup"] + max(a["monthly_credit"], fees)
                cost = fees + staff
                for pp in a["gain_pp"]:
                    base = n * a["baseline_pct"] // 100
                    trial = base + n * pp // 100
                    if not 0 <= trial <= n or n * pp % 100 or n * a["baseline_pct"] % 100:
                        raise ValueError("Use feasible whole household counts")
                    results.append(dict(villages=villages, n=n, account=account, network=network,
                                        gain_pp=pp, base=base, trial=trial, fees=fees, staff=staff,
                                        economic_ntd=cost, deposit_excluded=a["deposit"] if account == "new" else 0,
                                        **compare(cost, base, trial, a["cap_per_extra"])))
    return results


def outputs(download=False):
    villages = read("alerts.csv")
    result = {}
    if download:
        counts = [row for month in ("11509", "11511") for row in census(fetch(month), month, villages)]
        result["village-counts.csv"] = csv_text(counts)
        result["water-coverage.csv"] = csv_text(coverage(fetch("water")))
        result["dsp-taiwan.csv"] = csv_text(survey(fetch("dsp")))
    else:
        counts = read("village-counts.csv")
    result["local-cases.csv"] = csv_text(local_cases(villages, counts))
    result["incremental-costs.csv"] = csv_text(scenarios(HASHES["experiment"]))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="Regenerate instead of checking")
    parser.add_argument("--fetch", action="store_true", help="Check original census and DSP releases")
    args = parser.parse_args()
    for filename, content in outputs(args.fetch).items():
        path = DIR / filename
        if args.write:
            path.write_text(content, encoding="utf-8")
        elif path.read_text(encoding="utf-8") != content:
            raise SystemExit(f"Stale or inconsistent table: {filename}")
        print(filename, "OK")
