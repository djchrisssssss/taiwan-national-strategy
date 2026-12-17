"""Render the two review appendices from the same decisions and statistics."""
import csv
import json
from itertools import groupby
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "fe4037ff5066054d4e9a93d7325bd91c5e3a6c16"
ARCHIVE = f"https://github.com/djchrisssssss/taiwan-national-strategy/tree/{BASE}/data/statistics"
LABELS = {"update": "更新", "scope": "改口徑", "hold": "停用", "keep": "歷史", "new": "新增"}
UNITS = {
    "transits": "航次", "flights": "架次", "percent, approximate": "%（約）",
    "percent": "%", "percent of global capacity": "%（全球產能）", "listed fabs": "座",
    "NT$100 million": "億元", "US$ billion": "十億美元", "registered people": "人",
    "months": "個月", "designated places": "處", "days, minimum": "天（最低）",
    "days of prior-year average consumption": "天（按前一年平均用量）",
    "MW(e) maximum": "MW(e)（上限）", "companies surveyed": "家受訪企業",
    "thousand tonnes": "千公噸", "million cubic metres": "百萬立方公尺", "mm per year": "毫米／年",
    "states parties": "國", "reported deaths": "人（通報）",
    "beds per 100000 registered residents": "床／十萬戶籍人口", "reported stations": "站",
    "units": "臺", "NT$ million": "百萬元", "US$ million": "百萬美元",
    "NT$ trillion per day": "兆元／日", "e-residents": "人", "listed countries": "國",
    "NT$ thousand": "千元", "firms": "家", "percent year on year": "%（年增）",
    "years (2016-2024)": "年", "countries": "國", "km": "公里",
    "ten thousand messages, strict lower bound": "萬則（超過此數）", "million users": "百萬用戶",
    "organizations": "家", "reported incidents": "件", "partner entries": "個對象",
    "services, approximate": "架次（約）", "registrations": "架", "approved activities": "件",
    "reports held": "份", "overflights": "架次",
}


def load_data():
    with (ROOT / "references/vintage-review.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    stats = {s["id"]: s for path in sorted((ROOT / "data/statistics").glob("*.json"))
             for s in json.loads(path.read_text(encoding="utf-8"))["statistics"]}
    bib = ROOT / "references/bibliography.json"
    sources = {s["id"]: s for s in json.loads(bib.read_text(encoding="utf-8"))["sources"]}
    return rows, stats, sources


def reassessed():
    with (ROOT / "references/reassessment.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def render(lang, rows, stats, sources):
    prior_names = {r["id"]: r["prior_metric"] for r in reassessed()}
    zh = lang == "zh-TW"
    if zh:
        intro = f"""# 歷史統計複查與口徑變更

[中文全文](full-text.md) · [驗證報告](verification-report.md) · [English](../en/vintage-review.md) · [下載逐筆資料](../../references/vintage-review.csv)

2026-12-16 以[修訂前版本]({ARCHIVE})的季、年資料為準，選出統計期末距查核日超過 366 天的 118 筆。更新 26 筆，改口徑 31 筆，保留歷史基準 14 筆，停用 47 筆。另新增 4 筆，保留跨年比較或分列月資料。

「改口徑」表示分母、範圍或指標有變，不能與舊值直接計算成長率。「停用」保留原期與查核線索，橫線表示缺證，不能當成零。更新採用可核對的期間，未必涵蓋今年。金額未標幣別者為新臺幣。斜線分隔起訖時間。查核日不會取代資料期末。

來源代碼連到原始頁面或查核線索。頁碼、表次與證據限制見[結構化書目](../../references/bibliography.json)。同一份資料的翻譯、轉載或跨章重用只算一份證據。"""
        header = "| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |"
    else:
        intro = f"""# Historical statistics and changes in scope

[Full text](full-text.md) · [Verification report](verification-report.md) · [正體中文](../zh-TW/vintage-review.md) · [Download the ledger](../../references/vintage-review.csv)

On 2026-12-16, 118 quarterly or annual observations in the [previous edition]({ARCHIVE}) had ended more than 366 days earlier. We updated 26, changed the scope of 31, kept 14 historical benchmarks and withheld 47. Four additional records preserve annual comparisons or isolate a monthly series.

A change in scope alters the denominator, coverage or measure. Do not compute growth across that break. A dash for a withheld figure means insufficient evidence. Its prior period and leads are retained. An update can still refer to an earlier period. Slashes separate interval endpoints. Review dates never replace period ends.

Source IDs link to publications or leads examined. See the [bibliography](../../references/bibliography.json) for available page and table references and limitations. Translations, republication and reuse across chapters supply no independent corroboration."""
        header = "| ID and measure | Decision | Previous → adopted period | Adopted value | Scope and limitations | Sources |"
    snapshot = ("本表保留當日判定，後續採否見[停用資料複核](reassessment.md)。" if zh else
                "This snapshot retains the original decisions. See the [subsequent review](reassessment.md).")
    lines = [intro, "", snapshot]
    for ch, group in groupby(rows, key=lambda row: row["id"][2:4]):
        lines.extend(["", f"## 第 {int(ch)} 章" if zh else f"## Chapter {int(ch)}", "",
                      header, "|---|---|---|---|---|---|"])
        for row in group:
            key, action = row["id"], row["decision"]
            stat = stats[key]
            name = row["metric_zh"] if zh else prior_names.get(key, stat["metric"])
            decision = LABELS[action] if zh else {"hold": "Withhold", "scope": "Rescope"}.get(action, action.title())
            before = row["previous_period"] or "—"
            after = "—" if action == "hold" else stat["date"]
            unit = stat["unit"]
            if zh:
                unit = UNITS.get(unit, unit)
            value = stat["value"]
            number = f"{value:,}" if isinstance(value, (int, float)) else value
            result = "—" if action == "hold" else f"{number} {unit}"
            links = " ".join(f"[{sid}](<{sources[sid]['url']}>)" for sid in row["sources"].split())
            note = row["zh" if zh else "en"]
            lines.append(f"| {key} · {name} | {decision} | {before} → {after} | {result} | {note} | {links} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    data = load_data()
    for language in ("zh-TW", "en"):
        dest = ROOT / "docs" / language / "vintage-review.md"
        dest.write_text(render(language, *data), encoding="utf-8")
