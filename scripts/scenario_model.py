"""Generate the bilingual scenario exhibits from source data. No network or third-party packages."""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = range(1, 17)
LANGS = ("zh-TW", "en")


def rows(path):
    with (ROOT / path).open(newline="") as f:
        return list(csv.DictReader(f))


def read(path):
    return json.loads((ROOT / path).read_text())


def csv_text(data):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(data[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    return buf.getvalue()


def edges(records):
    graph = {}
    for r in records:
        a, b, w = (int(r[k]) for k in ("from_ch", "to_ch", "weight"))
        if a not in DOMAINS or b not in DOMAINS or a == b or (a, b) in graph or not 1 <= w <= 3:
            raise ValueError(f"Bad or duplicate link {a} -> {b}, weight {w}")
        if r["basis"] not in ("T", "X", "H") or not all(r.values()):
            raise ValueError(f"Incomplete evidence or translation {a} -> {b}")
        graph[a, b] = w
    return graph


def scores(graph):
    totals = Counter()
    for (a, _), weight in graph.items():
        totals[a] += weight
    return totals


def network(records):
    graph = edges(records)
    weighted = scores(graph)
    unweighted = Counter(a for a, _ in graph)
    observed = scores(edges([r for r in records if r["basis"] != "H"]))
    incoming = scores({(b, a): w for (a, b), w in graph.items()})
    ranges = {i: [] for i in DOMAINS}
    for (a, _), w in graph.items():
        for step in (-1, 1):
            if not 0 <= w + step <= 3:
                continue
            candidate = weighted.copy()
            candidate[a] += step
            for i in DOMAINS:
                ranges[i].append(1 + sum(candidate[j] > candidate[i] for j in DOMAINS))
    return [dict(ch=i, out_weight=weighted[i], in_weight=incoming[i], targets=unweighted[i],
                 without_H=observed[i], best=min(ranges[i]), worst=max(ranges[i]))
            for i in sorted(DOMAINS, key=lambda i: (-weighted[i], i))]


def population(records, spec):
    anchors = {int(r["year"]): [int(r[k]) for k in ("total_k", "age0_14_k", "age15_64_k", "age65plus_k")]
               for r in records}
    if len(anchors) != len(records) or any(abs(sum(v[1:]) - v[0]) > 1 or min(v) <= 0 for v in anchors.values()):
        raise ValueError("Duplicate population anchor or inconsistent thousands")
    start, end = spec["baseline"], spec["horizon"]
    if (start >= end or start not in anchors or max(anchors) < end
            or spec["years"] != sorted(set(spec["years"])) or spec["years"][0] != start
            or spec["years"][-1] != end
            or any(x <= -100 for row in spec["scenarios"].values() for x in row.values())):
        raise ValueError("Invalid years or nonpositive population factor")
    _, _, base_work, base_old = anchors[start]
    result = []
    for year in spec["years"]:
        if not start <= year <= end:
            raise ValueError("Outside scenario horizon")
        lo = max(y for y in anchors if y <= year)
        hi = min(y for y in anchors if y >= year)
        t = (year - lo) / (hi - lo) if hi != lo else 0
        total, _, work, old = [a + t * (b - a) for a, b in zip(anchors[lo], anchors[hi])]
        for name, policy in spec["scenarios"].items():
            exposure = (year - start) / (end - start)
            def factor(key):
                return 1 + exposure * policy[key] / 100
            workers = work * factor("worker_stock_pct")
            population_k = total + workers - work
            index = 100 * (workers / base_work) * factor("hours_pct") / ((old / base_old) * factor("need_pct"))
            result.append(dict(year=year, scenario=name, anchor=f"{lo}-{hi}", total_k=round(population_k, 2),
                               working_k=round(workers, 2), older_k=round(old, 2),
                               potential_support=round(workers / old, 2), capacity_index=round(index, 1)))
    return result


def shared_review_cost(spec):
    return spec["annual_central_sessions"] * spec["external_session_ntd"]


def annual_drill_cost(spec):
    return spec["drills_per_site"] * (
        spec["external_hours_per_drill"] * spec["external_session_ntd"]
        + spec["drill_misc_ntd"] + spec["participants_per_drill"] * spec["meal_ntd"]
    )


def allocate(spec, money, hours, increase=0):
    # Each site completes the entire package. No credit for a partially financed site.
    central = shared_review_cost(spec)
    training = spec["trainees_per_site"] * spec["training_ntd"]
    meal = spec["participants_per_drill"] * spec["meal_ntd"]
    if (spec["sites_per_pair"] != 2 or spec["drills_per_site"] < 1
            or min(spec[key] for key in spec["reference_rates"]) <= 0
            or min(spec["external_hours_per_drill"], spec["participants_per_drill"]) <= 0):
        raise ValueError("Invalid pair, price or drill size")
    if meal > 10000 or meal > spec["external_hours_per_drill"] * spec["external_session_ntd"] + spec["drill_misc_ntd"]:
        raise ValueError("Exercise exceeds the cited per-event meal ceiling")
    drills = annual_drill_cost(spec)
    size = spec["sites_per_pair"]
    fixed = spec["annual_central_hours"]
    per_pair = size * spec["staff_hours_per_site"]
    if min(central, training, drills, size, per_pair, fixed) <= 0 or min(money, hours, increase) < 0:
        raise ValueError("Invalid cash, staffing or cost assumption")
    def price(v):
        return (v * (100 + increase) + 99) // 100
    cash_limit = max(0, (money * 100 // (100 + increase) - central) // (size * (training + drills)))
    staff_limit = max(0, (hours - fixed) // per_pair)
    sites = size * min(cash_limit, staff_limit)
    first = price(central + sites * (training + drills)) if sites else 0
    recurring = price(central + sites * drills) if sites else 0
    used = fixed + sites * spec["staff_hours_per_site"] if sites else 0
    return dict(cash_cap=money, hours_cap=hours, increase_pct=increase, cash_sites=cash_limit * size,
                staff_sites=staff_limit * size, sites=sites, seats=sites * spec["trainees_per_site"],
                drills=sites * spec["drills_per_site"], spent=first, available=money-first,
                hours=used, unused_hours=hours-used, renewal=recurring, three_year=first + recurring * 2)


def markdown(head, data):
    def row(values):
        return "| " + " | ".join(map(str, values)) + " |"
    return "\n".join([row(head), row(["---"] + ["---:"] * (len(head)-1))] + [row(r) for r in data])


def group_contract(spec, name, money, hours, increase=0):
    """Pay for full classes, even if a class has vacant places. No charge if cancelled before booking."""
    option = spec["training_contracts"][name]
    size, rate = option["places"], option["ntd_per_place"]
    pair, seats = spec["sites_per_pair"], spec["trainees_per_site"]
    if min(size, rate, seats) <= 0:
        raise ValueError("Invalid class size, fee or seats")
    # Reuse the existing staffing rule and check all original drill ceilings.
    limits = allocate(spec, money, hours, increase)
    maximum = limits["staff_sites"]
    def price(amount):
        return (amount * (100 + increase) + 99) // 100

    for sites in range(maximum, -1, -pair):
        recurring = annual_drill_cost(spec) * sites + shared_review_cost(spec) if sites else 0
        classes = (sites * seats + size - 1) // size
        invoice = classes * size * rate
        spent = price(recurring + invoice)
        if spent <= money:
            return dict(contract=name, cap_ntd=money, hours_cap=hours, increase_pct=increase,
                        sites=sites, classes=classes, booked=classes * size, used=sites * seats,
                        vacant=classes * size - sites * seats, training_ntd=price(invoice),
                        first_year_ntd=spent, unspent_ntd=money-spent,
                        three_year_ntd=spent + 2 * price(recurring), source_id=option["source_id"])


def training_table(lang, cases, observed):
    zh = lang == "zh-TW"
    labels = {"campus": "校內" if zh else "Campus", "offsite": "移地" if zh else "Offsite"}
    header = ("合約|上限（元）|社區|班數|使用／付費名額|培訓費|首年總額|三年總額|漲價後社區"
              if zh else "Contract|Cap (NT$)|Sites|Classes|Used / billed seats|Training|Year one|Three years|Sites after shock")
    lines = []
    shocked = {(r["contract"], r["cap_ntd"]):r for r in cases if r["increase_pct"]}
    for r in cases:
        if r["increase_pct"]:
            continue
        lines.append([labels[r["contract"]], f'{r["cap_ntd"]:,}', r["sites"], r["classes"],
                      f'{r["used"]} / {r["booked"]}', f'{r["training_ntd"]:,}',
                      f'{r["first_year_ntd"]:,}', f'{r["three_year_ntd"]:,}',
                      shocked[r["contract"], r["cap_ntd"]]["sites"]])
    budget, pct, people = (observed[k] for k in ("budget_ntd", "reported_execution_pct", "certificates"))
    if not (budget > 0 and 0 <= pct <= 100 and people > 0):
        raise ValueError("Invalid reported execution data")
    estimate = round(budget * pct / 100)
    ratio = round(estimate / people)
    note = (f'新北市 {observed["year"]} 年自辦防災士培訓列預算 {budget:,} 元，執行率 {pct}%，'
            f'取證 {people:,} 人。按公布比率估算，執行金額約 {estimate:,} 元，平均每名取證者約 {ratio:,} 元。[386]'
            if zh else f'New Taipei City reported a {observed["year"]} budget of NT${budget:,} for city-run training, '
            f'{pct}% execution and {people:,} certificates. The reported rate implies about NT${estimate:,} '
            f'of expenditure, or NT${ratio:,} per certificate.[386]')
    return markdown(header.split("|"), lines) + "\n\n" + note


def program_reviews(actions, spec):
    lo, hi = spec["review_hours_per_chapter"]
    if not (0 < lo <= hi):
        raise ValueError("Invalid review cost range")
    ids = {a["id"]: a for a in actions}
    if len(ids) != len(actions) or set(ids) != {f"{g}{n}" for g in "GP" for n in range(1, 6)}:
        raise ValueError("Missing or duplicate program or task")
    reviews = []
    for row in actions:
        if (not all(row.values()) or row["priority"] not in ("1", "2", "3")
                or row["cost_basis"] not in ("A", "H", "Q")
                or not row["cost_band"].startswith(row["cost_basis"] + ":")
                or int(row["start_year"]) > int(row["end_year"])):
            raise ValueError("Invalid cost, time or incomplete action")
        node, path = row, set()
        while node["depends_on"] != "none":
            if node["id"] in path or node["depends_on"] not in ids:
                raise ValueError("Cyclic or missing prerequisite")
            path.add(node["id"])
            prerequisite = ids[node["depends_on"]]
            if int(prerequisite["end_year"]) > int(node["start_year"]):
                raise ValueError("Prerequisite finishes too late")
            node = prerequisite
        if row["id"].startswith("G"):
            size = len(row["chapters"].split())
            reviews.append(dict(program=row["id"], year=row["start_year"], domains=size,
                                low_hours=lo * size, high_hours=hi * size))
    return reviews


def exhibits(lang, ranking, projections, cases, anchors, reviews, training):
    def tr(zh, en):
        return (zh if lang == "zh-TW" else en).split("|")
    ndc = markdown(tr("國發會年度|總人口（千人）|0–14 歲|15–64 歲|65 歲以上",
                      "NDC year|Total (thousands)|0–14|15–64|65+"),
                   [[r["year"]] + [f"{int(r[k]):,}" for k in ("total_k","age0_14_k","age15_64_k","age65plus_k")]
                    for r in anchors])
    grouped = {(r["year"], r["scenario"]): r for r in projections}
    pop = []
    for r in projections:
        if r["scenario"] == "baseline":
            low, high = (grouped[r["year"], name] for name in ("pressure", "retention"))
            pop.append([r["year"], f"{r['working_k']:,.1f}", f"{r['older_k']:,.1f}", f"{r['potential_support']:.2f}",
                        low["capacity_index"], r["capacity_index"], high["capacity_index"]])
    demography = markdown(tr("年度|基準工作年齡（千人）|高齡（千人）|基準潛在支持比|壓力指數|基準指數|留任改善指數",
                              "Year|Baseline working age (k)|Older (k)|Baseline support ratio|Pressure index|Baseline index|Retention index"), pop)
    rank = markdown(tr("章|加權外連|加權內連|不加權外連|排除 H 的外連權重|變動後名次",
                       "Chapter|Weighted out|Weighted in|Unweighted out|Out without H|Perturbed rank"),
                    [[r["ch"],r["out_weight"],r["in_weight"],r["targets"],r["without_H"],f"{r['best']}–{r['worst']}"]
                     for r in ranking])
    stressed = {x["plan"]:x for x in cases if x["increase_pct"]}
    base = [x for x in cases if not x["increase_pct"]]
    capacity = markdown(
        tr("首年上限（元）|人時上限|只看經費可辦社區|只看人時可辦社區|實際可辦|漲價後可辦",
           "First-year cap (NT$)|Hours cap|Cash-only sites|Hours-only sites|Feasible sites|Sites after price shock"),
        [[f"{x[k]:,}" for k in ("cash_cap", "hours_cap", "cash_sites", "staff_sites", "sites")]
         + [stressed[x["plan"]]["sites"]] for x in base],
    )
    spending = markdown(
        tr("社區|培訓名額|演練次數|實用人時|首年支出|首年餘額|續年支出|三年支出",
           "Sites|Places|Drills|Hours used|First-year spend|Balance|Annual renewal|Three years"),
        [[f"{x[k]:,}" for k in ("sites", "seats", "drills", "hours", "spent", "available", "renewal", "three_year")]
         for x in base],
    )
    caption = tr("**按原單價計算的試辦規模與支出（新臺幣元）**",
                 "**Trial capacity and spending at original prices (NT$)**")[0]
    budgets = f"{capacity}\n\n{caption}\n\n{spending}"
    review_table = markdown(tr("工程|年度|章數|覆核人時下限|覆核人時上限",
                               "Program|Year|Chapters|Review hours low|Review hours high"),
                            [list(r.values()) for r in reviews] +
                            [[tr("合計", "Total")[0], "—"] +
                             [sum(r[k] for r in reviews) for k in ("domains", "low_hours", "high_hours")]])
    return {"training":training, "reviews":review_table, "ndc":ndc, "projection":demography, "rank":rank, "budget":budgets}


def build():
    records = rows("data/dependencies/matrix.csv")
    graph = edges(records)
    if {i for i, _ in graph} != set(DOMAINS):
        raise ValueError("Missing domain in the dependency matrix")
    anchors = rows("data/scenarios/ndc-2026.csv")
    spec = read("data/scenarios/assumptions.json")
    catalog = read("references/fulltext-sources.json")
    bib = {x["id"]:x for x in read("references/bibliography.json")["sources"]}
    actions = rows("data/recommendations.csv")
    reviews = program_reviews(actions, spec)
    assigned = [int(k) for r in actions if r["id"].startswith("G") for k in r["chapters"].split()]
    if sorted(assigned) != list(DOMAINS) or len({r["id"] for r in actions}) != len(actions):
        raise ValueError("Program assignments must be unique and cover all domains")
    if set(x["source_id"] for x in anchors) != {catalog["325"]}:
        raise ValueError("Wrong population source")
    if spec["reference_rates"] != {"training_ntd": catalog["326"], "external_session_ntd": catalog["326"],
                                   "drill_misc_ntd": catalog["327"], "meal_ntd": catalog["327"]}:
        raise ValueError("Wrong unit cost references")
    refs = set(spec["reference_rates"].values()) | {x["source_id"] for x in anchors}
    contracts = spec["training_contracts"]
    observed = spec["reported_execution"]
    if (set(contracts) != {"campus", "offsite"} or
            any(c["source_id"] != catalog["387"] for c in contracts.values()) or
            observed["source_id"] != catalog["386"]):
        raise ValueError("Wrong contract or execution source")
    refs.update([catalog["386"], catalog["387"]])
    for r in records:
        if (r["basis"] == "H") != r["reference"].startswith("§"):
            raise ValueError("Incorrect source type for dependency")
        if r["basis"] != "H":
            refs.add(catalog[r["reference"]])
    if any(not bib[k].get("verified") or not bib[k].get("locator") for k in refs):
        raise ValueError("Missing source or locator")
    rank = network(records)
    projections = population(anchors,spec)
    cases = [dict(plan=name, **allocate(spec, money, hours, shock))
             for shock in (0, spec["price_stress_pct"]) for name,(money,hours) in spec["plans"].items()]
    training = [group_contract(spec, name, money, hours, shock)
                for shock in (0, spec["price_stress_pct"])
                for name in contracts for money, hours in spec["plans"].values()]
    dense = [dict(source=i, **{f"ch{j:02}":graph.get((i,j),0) for j in DOMAINS}) for i in DOMAINS]
    output = {"data/scenarios/training-contracts.csv":csv_text(training),
              "data/scenarios/review-hours.csv": csv_text(reviews),
              "data/dependencies/weights.csv":csv_text(dense),
              "data/dependencies/ranking.csv":csv_text(rank),
              "data/scenarios/projections.csv":csv_text(projections),
              "data/scenarios/allocations.csv":csv_text(cases)}
    groups = {int(row["id"][1:]): list(map(int, row["chapters"].split()))
              for row in actions if row["id"].startswith("G")}
    for lang in LANGS:
        path = f"docs/{lang}/full-text.md"
        text = (ROOT/path).read_text()
        priorities = text.split("## 17.1 ")[1].split("## 17.2 ")[0]
        owners = text.split("## 17.3 ")[1].split("## 17.4 ")[0]
        programs = [line.split("|")[2].strip() for line in priorities.splitlines()
                    if re.match(r"^\| [1-5] \|", line)]
        chapter_names = "一 二 三 四 五 六 七 八 九 十 十一 十二 十三 十四 十五 十六".split()
        for n, chapters in groups.items():
            label = ("第" + "、".join(chapter_names[k-1] for k in chapters) + "章" if lang == "zh-TW"
                     else ", ".join(f"Ch{k}" for k in chapters))
            if not re.search(rf"^\| {n} \| [^|]+ \| {label} \|", priorities, re.M):
                raise ValueError(f"{lang} chapter list differs for program {n}")
        if len(programs) != 5 or any(f"| {name} |" not in owners for name in programs):
            raise ValueError(f"{lang} inconsistent lead programs")
        paths = text.split("## 17.7 ")[1].split("## 17.8 ")[0]
        chains = re.findall(r"^\| (\d+(?: → \d+)+) \|", paths, re.M)
        if len(chains) != 4:
            raise ValueError(f"{lang} incomplete path table")
        for chain in chains:
            nodes = list(map(int, chain.split(" → ")))
            if any(edge not in graph for edge in zip(nodes, nodes[1:])):
                raise ValueError(f"{lang} unlisted dependency in {chain}")
        for r in records + actions:
            ref = r["reference"]
            if ref.startswith("§") and f"## {ref[1:]} " not in text:
                raise ValueError(f"{lang} missing section {ref}")
        display = training_table(lang, training, observed)
        for name, table in exhibits(lang,rank,projections,cases,anchors,reviews,display).items():
            start, end = f"<!-- model:{name} -->", f"<!-- end:{name} -->"
            if text.count(start)!=1 or text.count(end)!=1:
                raise ValueError(f"{lang} missing or duplicate exhibit {name}")
            text = text.split(start)[0] + start + "\n\n" + table + "\n\n" + end + text.split(end)[1]
        output[path] = text
    return output


def verify(errors):
    try:
        for path, expected in build().items():
            if not (ROOT/path).exists() or (ROOT/path).read_text() != expected:
                errors.append(f"{path}: stale scenario results. Run python3 scripts/scenario_model.py --write")
    except (KeyError, IndexError, TypeError, ValueError, OSError, ZeroDivisionError) as error:
        errors.append(f"Scenario input error: {error}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    if parser.parse_args().write:
        for path, text in build().items():
            (ROOT/path).write_text(text)
    errors = []
    verify(errors)
    if errors:
        raise SystemExit("\n".join(errors))
    print("Scenario checks passed")
