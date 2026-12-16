"""Publish the 2026-12-17 decisions, with links to active records and prior leads."""
import json
from collections import Counter
from itertools import groupby

if __package__:
    from .vintage_review import ROOT, load_data, reassessed
else:
    from vintage_review import ROOT, load_data, reassessed

BASE = "41ca058e8c764b944fe05ae20e5e05c9d9de9981"
ARCHIVE = f"https://github.com/djchrisssssss/taiwan-national-strategy/tree/{BASE}/data/statistics"
LABELS = {"recover": ("限縮採用", "Qualified use"), "alternate": ("另用指標", "Alternative"),
          "retire": ("撤回", "Withdraw"), "open": ("待補證據", "Unresolved")}


def render(lang):
    zh = lang == "zh-TW"
    _, stats, sources = load_data()
    rows = reassessed()
    n = Counter(r["decision"] for r in rows)
    if zh:
        intro = f"""# 55 筆停用統計與舊書目複核

[全文](full-text.md) · [查證報告](verification-report.md) · [English](../en/reassessment.md) · [下載逐筆紀錄](../../references/reassessment.csv)

2026-12-17 以[前版統計]({ARCHIVE})全部 55 筆未核數值為固定母體，包括[歷史複查](vintage-review.md)停用的 47 筆和其餘 8 筆。左欄保留原指標的問題與期間，不能視為本文結論。

- **限縮採用 {n['recover']} 筆**。沿用代碼，正文僅採可核對的銀行參加家數、校方自報下界及專家評分的樣本內排序。原來更廣的解釋仍不成立。
- **另用指標 {n['alternate']} 筆**。原值停用。右列代碼指向 14 筆不同口徑的觀察值，其中 9 筆新增，5 筆沿用。分母、對象或期間不同，不可跨欄計算增減。
- **撤回 {n['retire']} 筆**。原算法或證據不適合支撐主張。**待補證據 {n['open']} 筆**。缺可比資料，保留研究問題。兩類均不計入政策估算。

「—」表示不採用，不代表零。來源包含支持資料與排除理由所涉的舊線索。部分僅能讀到索引段落、摘要或書目，詳見[書目定位與限制](../../references/bibliography.json)。未重現舊說法不等於證明事件未發生。"""
        header = "| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |"
    else:
        intro = f"""# Review of 55 withheld statistics and legacy citations

[Full text](full-text.md) · [Verification report](verification-report.md) · [正體中文](../zh-TW/reassessment.md) · [Download decisions](../../references/reassessment.csv)

The 2026-12-17 review covers all 55 unverified observations in the [prior statistics]({ARCHIVE}), including 47 withheld in the [historical review](vintage-review.md) and 8 other records. The first column preserves prior questions and periods. Its wording describes the old claims only.

- **Qualified use of {n['recover']} records**. Retain the IDs for bank participation, a school’s self-reported lower bound and a within-sample ordering of expert estimates. Broader interpretations remain unsupported.
- **Alternatives for {n['alternate']} records**. Original values remain excluded. The adopted IDs refer to 14 distinct observations, 9 new and 5 existing. Different populations, denominators or periods preclude growth comparisons.
- **Withdraw {n['retire']} claims** for unsuitable methods or evidence. **Leave {n['open']} unresolved** pending comparable observations. Both groups stay outside policy calculations.

A dash means no adoption. Sources include supporting documents and earlier leads relevant to exclusions. Some checks were limited to indexed passages, abstracts or publication metadata. See [locators and limitations](../../references/bibliography.json). Failure to reproduce an old claim cannot prove an event did not occur."""
        header = "| Prior ID, question and period | Decision | Adopted ID and period | Reason and limits | Sources and leads |"
    out = [intro]
    files = {p.name[:4]: p.name for p in (ROOT / "data/statistics").glob("ch*.json")}
    for chapter, group in groupby(rows, key=lambda r: r["id"][:4]):
        number = int(chapter[2:])
        out.extend(["", f"## 第 {number} 章" if zh else f"## Chapter {number}", "",
                    header, "|---|---|---|---|---|"])
        for r in group:
            name = r["metric_zh" if zh else "prior_metric"].replace("|", r"\|")
            label = LABELS[r["decision"]][0 if zh else 1]
            used = "<br>".join(f"[{k}](../../data/statistics/{files[k[:4]]}) ({stats[k]['date']})"
                               for k in r["used_ids"].split()) or "—"
            note = r["zh" if zh else "en"]
            refs = " ".join(f"[{k}](<{sources[k]['url']}>)" for k in r["sources"].split())
            out.append(f"| {r['id']} · {name} ({r['prior_period']}) | {label} | {used} | {note} | {refs} |")
    legacy = ROOT / "references/legacy-en-review.json"
    out.extend(["", "## 四筆舊署名" if zh else "## Four legacy attributions", "",
                ("編號沿用[舊英文底稿](../../references/legacy-en-review.json)，四筆均未恢復。" if zh else
                 "Numbers refer to the [legacy English list](../../references/legacy-en-review.json). All four remain excluded."), ""])
    for num, item in json.loads(legacy.read_text(encoding="utf-8"))["alternatives"].items():
        if "recheck" in item:
            record = item["recheck"]
            sid = record.get("comparison_source_id")
            url = sources[sid]["url"] if sid else item["comparison_url"]
            link = f"[{num}](<{url}>)" if url else num
            out.append(f"- {link} · {record['zh' if zh else 'en']}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for language in ("zh-TW", "en"):
        (ROOT / "docs" / language / "reassessment.md").write_text(render(language), encoding="utf-8")
