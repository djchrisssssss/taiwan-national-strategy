#!/usr/bin/env python3
"""Typeset both full texts as academic PDFs with markdown-it-py and Tectonic."""

import argparse
import calendar
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unicodedata

from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/djchrisssssss/taiwan-national-strategy"
MD = MarkdownIt("commonmark", {"html": False}).enable("table")
ESC = str.maketrans({**{c: "\\" + c for c in "#$%&_{}"},
                     "\\": r"\textbackslash{}", "^": r"\textasciicircum{}", "~": r"\textasciitilde{}",
                     "→": r"$\rightarrow$", "−": "$-$", "≥": r"$\geq$", "±": r"$\pm$", "Ω": r"$\Omega$"})
CJK = r"[\u3000-\u9fff\uff00-\uffef]"
NUMERALS = {c: i for i, c in enumerate("零一二三四五六七八九十")}
WORDS = {
    "en": {"abstract": "Abstract", "keywords": "Keywords", "contents": "Contents", "table": "Table",
           "other": "台灣多領域國家安全戰略", "references": "References", "lang": "English edition"},
    "zh-TW": {"abstract": "摘要", "keywords": "關鍵詞", "contents": "目錄", "table": "表",
              "other": "Taiwan National Strategy: A Multi-Domain Resilience Framework",
              "references": "參考文獻", "lang": "正體中文版"},
}
KEYWORDS = {
    "en": "Taiwan; national security; multi-domain resilience; critical infrastructure; semiconductors; "
          "asymmetric defense; cognitive warfare; policy analysis",
    "zh-TW": "台灣；國家安全；多領域韌性；關鍵基礎設施；半導體；不對稱防衛；認知作戰；政策分析",
}
NOTES = {
    "en": r"""\textbf{Suggested citation.} Lai, K. (2026). \emph{Taiwan National Strategy: A Multi-Domain Resilience Framework} (Version @V@) [Report]. Zenodo. \href{https://doi.org/@DOI@}{https://doi.org/@DOI@}

\textbf{Status.} Independent policy study based on public sources. Not peer reviewed. It represents no government or institution.

\textbf{Evidence.} Numbers in brackets refer to the bibliography. Evidence applies to the stated measures and periods. References without a link require edition and page checks. Chapter updates keep their review dates. Data, scripts, the \href{@R@/docs/en/verification-report.md}{verification report} and the AI tools disclosure are in the \href{@T@}{repository}.

\textbf{License.} © 2026 Kris Lai. CC BY 4.0. A Traditional Chinese edition is published with this version.""",
    "zh-TW": r"""\textbf{建議引用}\quad Lai, K. (2026). \textup{Taiwan National Strategy: A Multi-Domain Resilience Framework} (Version @V@) [Report]. Zenodo. \href{https://doi.org/@DOI@}{https://doi.org/@DOI@}

\textbf{性質}\quad 本研究依據公開資料獨立撰寫，未經同儕審查，不代表任何政府或機構的立場。

\textbf{證據}\quad 方括號內的數字對應文末書目。查核限於所列指標與期間，未附連結的書目須另核對版次和頁碼，各章近況保留查核日期。數據、腳本、\href{@R@/docs/zh-TW/verification-report.md}{資料驗證報告}與 AI 工具揭露見\href{@T@}{儲存庫}。

\textbf{授權}\quad © 2026 Kris Lai，CC BY 4.0。英文版與本版同時發布。""",
}


def slug(text):
    """Reproduce the heading anchors GitHub generates."""
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def width(text):
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def plain(node):
    if node.type in ("text", "code_inline"):
        return node.content.replace("**", "")
    return " " if node.type == "softbreak" else "".join(map(plain, node.children))


class Paper:
    def __init__(self, lang):
        self.lang, self.words = lang, WORDS[lang]
        self.source = (ROOT / f"docs/{lang}/full-text.md").read_text(encoding="utf-8")
        self.version, self.date = re.search(r"\*\*(v[\d.]+) · (\d{4}-\d\d-\d\d)", self.source).groups()
        self.doi = re.search(r"\[doi:([^\]]+)\]", self.source)[1]
        self.title = re.match(r"# (.+)", self.source)[1]
        self.sources = {s["id"]: s for s in json.loads(
            (ROOT / "references/bibliography.json").read_text(encoding="utf-8"))["sources"]}
        self.anchors, self.captions = {}, {}

    # Inline text
    def text(self, s, cite=True):
        s = re.sub(r'"([^"]*)"', r"“\1”", s).replace("'", "’")
        if self.lang == "zh-TW":
            s = re.sub(rf"(?<={CJK}) — | — (?={CJK})", "——", s).replace(" — ", " – ")
        parts, start = [], 0
        for m in re.finditer(r"\[\d+\](?:\[\d+\])*|\[(src-\d+)\]", s):
            parts.append(s[start:m.start()].translate(ESC))
            if m[1]:
                parts.append(self.footnote(self.sources[m[1]]))
            elif cite:
                numbers = re.findall(r"\d+", m[0])
                parts.append("[" + ", ".join(rf"\cf{{{n}}}" for n in numbers) + "]")
            else:
                parts.append(m[0])
            start = m.end()
        return "".join(parts) + s[start:].translate(ESC)

    def footnote(self, src):
        who = ", ".join(src["authors"]).translate(ESC)
        return (rf"\footnote{{{who}. {src['title'].translate(ESC)} ({src['date']}). "
                rf"\url{{{src['url']}}}}}")

    def inline(self, node):
        kind = node.type
        if kind == "text":
            # CommonMark leaves ** around some CJK phrases next to punctuation.
            return re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", self.text(node.content))
        if kind in ("softbreak", "hardbreak"):
            return " " if kind == "softbreak" else r"\\"
        body = "".join(map(self.inline, node.children))
        if kind == "link":
            href = node.attrs["href"]
            if href.startswith("#"):
                return rf"\hyperlink{{{self.anchor(href[1:])}}}{{{body}}}"
            if not re.match(r"[a-z]+:", href):
                path, _, tail = href.partition("#")
                full = os.path.relpath((ROOT / "docs" / self.lang / path).resolve(), ROOT)
                href = f"{REPO}/blob/{self.version}/{full}" + (f"#{tail}" if tail else "")
            return rf"\href{{{href.replace('%', chr(92) + '%').replace('#', chr(92) + '#')}}}{{{body}}}"
        if kind in ("strong", "em"):
            return (r"\textbf{" if kind == "strong" else r"\emph{") + body + "}"
        if kind in ("inline", "td", "th", "paragraph"):
            return body
        raise ValueError(f"Unexpected inline node {kind}: {node.content}")

    def anchor(self, name):
        return self.anchors.setdefault(name, f"h{len(self.anchors)}")

    # Blocks
    def table(self, node, caption, note):
        rows = [[self.inline(c) for c in r.children] for part in node.children for r in part.children]
        raw = [[plain(c) for c in r.children] for part in node.children for r in part.children]
        n = len(rows[0])
        number = re.compile(r"[~≈約<>]?[−–\-+]?[\d,.:%/ –\-]+%?$|[—–\-]?$")
        numeric = [i > 0 and all(number.match(r[i].strip()) for r in raw[1:]) for i in range(n)]
        least, need = [], []
        for i in range(n):
            cells = [width(r[i]) for r in raw]
            longest = max(width(w) for r in raw for w in re.split(rf"[\s/、，；\-]|(?<={CJK})", r[i]) or [""])
            short = max((c for c in cells if c <= 14), default=0)  # keep short cells on one line
            least.append(max(min(longest, 11) * 1.18, 4))  # longer words are hyphenated
            share = (max(cells) * (sum(cells) / len(cells))) ** 0.5
            need.append(max(min(share, 60), min(max(longest, short), 22) * 1.18, 5))

        def fit(chars):
            """Column shares and estimated row heights for a table that is `chars` characters wide."""
            chars -= 2.5 * (n - 1)
            spare = max(chars - sum(least), 0)
            extra = [max(w - m, 0) + 0.3 * m for w, m in zip(need, least)]
            cols = [m + spare * e / sum(extra) for m, e in zip(least, extra)]
            heights = [max(-(-width(c) * 1.06 // w) or 1 for c, w in zip(r, cols)) + 0.25 for r in raw]
            return [w / sum(cols) for w in cols], heights

        shares, heights = fit(63)
        wide = sum(least) + 2.5 * (n - 1) > 63 or sum(heights) > 32
        if wide:
            shares, heights = fit(134)
        spec = "".join(
            (r">{\raggedleft\arraybackslash}" if right else r">{\raggedright\arraybackslash}")
            + rf"p{{{w:.4f}\tablewidth}}" for w, right in zip(shares, numeric))
        head = " & ".join(rf"\hspace{{0pt}}\textbf{{{c}}}" for c in rows[0])
        parts, used = [[]], 0
        for row, height in zip(rows[1:], heights[1:]):
            if used + height > 58:
                parts.append([])
                used = 0
            # \hspace{0pt} lets TeX hyphenate the first word of a narrow cell.
            parts[-1].append(" & ".join(r"\hspace{0pt}" + (c if r"\href" in c else c.replace("/", r"/\hspace{0pt}")) for c in row) + r" \\[1.5pt]")
            used += height
        env, out = "table*" if wide else "table", []
        for k, part in enumerate(parts):
            title = rf"\caption{{{caption}}}" if not k else (
                rf"\ContinuedFloat\caption[]{{{caption}{'（續）' if self.lang == 'zh-TW' else ' (continued)'}}}")
            out += [rf"\begin{{{env}}}[{'!tp' if wide else '!htbp'}]", title, r"\tablefont\setlength{\tabcolsep}{4pt}\setlength{\parindent}{0pt}",
                    rf"\tablewidth=\dimexpr\linewidth-{2 * (n - 1)}\tabcolsep\relax",
                    rf"\begin{{tabular}}{{@{{}}{spec}@{{}}}}", rf"\toprule {head} \\ \midrule", *part,
                    r"\bottomrule\end{tabular}", note if k == len(parts) - 1 else "", rf"\end{{{env}}}"]
        return "\n".join(x for x in out if x)

    def items(self, node):
        env = "itemize" if node.type == "bullet_list" else "enumerate"
        start = rf"[start={node.attrs['start']}]" if node.attrs.get("start") else ""
        body = "\n".join(r"\item " + "\n\n".join(self.block(b) for b in item.children) for item in node.children)
        return f"\\begin{{{env}}}{start}\n{body}\n\\end{{{env}}}"

    def block(self, node):
        if node.type in ("bullet_list", "ordered_list"):
            return self.items(node)
        if node.type == "paragraph":
            return self.inline(node.children[0])
        raise ValueError(f"Unexpected block {node.type}")

    def lines(self, nodes, i):
        """Estimate the lines that must stay together from block i, so no heading ends a page."""
        if i >= len(nodes):
            return 0
        node = nodes[i]
        if node.type == "heading":
            return (4 if node.tag == "h2" else 3) + self.lines(nodes, i + 1)
        if node.type == "paragraph" and [c.type for c in node.children[0].children if plain(c).strip(" ：:")] == ["strong"]:
            return 2 + self.lines(nodes, i + 1)
        return 3

    def heading(self, node, state):
        name = plain(node.children[0])
        count = state["seen"].get(slug(name), 0)
        state["seen"][slug(name)] = count + 1
        target = rf"\hypertarget{{{self.anchor(slug(name) + (f'-{count}' if count else ''))}}}{{}}"
        if node.tag == "h1":
            state["chapter"] += 1
            label, rest = re.match(r"(第.+?章|Chapter \d+)[：:]\s*(.+)", name).groups()
            main, _, sub = re.sub(" — |——", "\n", rest, count=1).partition("\n")
            state.update(section=main, sub="")
            return rf"\paperchapter{{{label}}}{{{self.text(main)}}}{{{self.text(sub)}}}{{{target}}}{{{state['chapter']}}}"
        if name == self.words["references"]:
            state["refs"] = True
            return (rf"\clearpage\renewcommand{{\chapterhead}}{{{name}}}\papersection{{}}{{{name}}}{{{target}}}{{5}}"
                    r"\begingroup\fontsize{7.5}{9.15}\selectfont\setlength{\parindent}{0pt}\linespread{1}\selectfont")
        if node.tag == "h2":
            number, title = re.match(r"(\d+\.\d+)?\s*(.+)", name).groups()
            state.update(section=title, sub="")
            return rf"\papersection{{{number or ''}}}{{{self.text(title)}}}{{{target}}}{{{state['need']}}}"
        state["sub"] = name
        return rf"\papersubsection{{{self.text(name)}}}{{{target}}}{{{state['need']}}}"

    def body(self):
        source = re.sub(r"<!--.*?-->", "", self.source, flags=re.S)
        source = source[re.search(r"^# (第零章|Chapter 0)", source, re.M).start():]
        source = re.sub(r"</?details>", "", source)
        source = re.sub(r"<summary>(.*?)</summary>", r"\n### \1\n", source)
        nodes = [n for n in SyntaxTreeNode(MD.parse(source)).children if n.type != "hr"]
        state = {"seen": {}, "chapter": -1, "section": "", "sub": "", "refs": False, "tables": {}, "after": ""}
        out, i = [], 0
        while i < len(nodes):
            node, following = nodes[i], nodes[i + 1] if i + 1 < len(nodes) else None
            i += 1
            state["need"] = self.lines(nodes, i - 1)
            if node.type != "table":
                state["after"] = node.type
            if node.type == "heading":
                out.append(self.heading(node, state))
            elif node.type == "blockquote":
                out.append("\\begin{thesis}\n" + "\n\n".join(map(self.block, node.children)) + "\n\\end{thesis}")
            elif node.type == "table":
                title = state.pop("lead", None)
                if not title:
                    title = state["section"] + (f"（{state['sub']}）" if self.lang == "zh-TW" else f" ({state['sub']})") * bool(state["sub"])
                    key = (state["chapter"], title)
                    self.captions[key] = self.captions.get(key, 0) + 1
                    if self.captions[key] > 1:
                        title += f"（{self.captions[key]}）" if self.lang == "zh-TW" else f" ({self.captions[key]})"
                note = ""
                if following is not None and following.type == "paragraph":
                    parts = following.children[0].children
                    if len(parts) == 1 and parts[0].type == "em":
                        note = rf"\tablenote{{{''.join(map(self.inline, parts[0].children))}}}"
                        i += 1
                state["tables"][state["chapter"]] = count = state["tables"].get(state["chapter"], 0) + 1
                ref = f"{state['chapter']}.{count}"
                if state["after"] == "paragraph":  # tables float, so the text names each one
                    out[-1] += f"（表 {ref}）" if self.lang == "zh-TW" else rf" \mbox{{(Table {ref})}}"
                else:
                    out.append(f"見表 {ref}。" if self.lang == "zh-TW" else rf"See \mbox{{Table {ref}}}.")
                state["after"] = "table"
                out.append(self.table(node, self.text(title), note))
            elif node.type == "paragraph":
                ref = re.match(r"\[(\d+)\]\s+(.*)", node.children[0].content, re.S) if state["refs"] else None
                if ref:
                    text = re.sub(r"\s*\[src-\d+(?:[,;] ?src-\d+)*\]", "", ref[2])
                    text = re.sub(r"(?<![(<\]])(https?://[^\s\])]+)", r"<\1>", text)
                    out.append(rf"\entry{{{ref[1]}}}{{{self.reference(text)}}}")
                    continue
                parts = [c for c in node.children[0].children if plain(c).strip(" ：:")]
                if following is not None and following.type == "table" and len(parts) == 1 and parts[0].type == "strong":
                    state["lead"] = plain(parts[0]).strip(" ：:")
                    state["after"] = "lead"
                    continue
                run_in = len(parts) == 1 and parts[0].type == "strong"
                out.append((rf"\Needspace{{{state['need']}\baselineskip}}\addvspace{{5pt}}\noindent " if run_in else "") + self.block(node))
            else:
                out.append(self.block(node))
        return "\n\n".join(out + [r"\endgroup"])

    def reference(self, text):
        def walk(node):
            if node.type == "link" and plain(node) == node.attrs["href"] or node.type == "link" and "%" in node.attrs["href"]:
                return r"\url{" + node.attrs["href"].replace("%", r"\%").replace("#", r"\#") + "}"
            if node.type == "text":
                return self.text(node.content, cite=False)
            return "".join(map(walk, node.children)) if node.type == "inline" else self.inline(node)
        return walk(SyntaxTreeNode(MD.parseInline(text)).children[0])

    def abstract(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        text = re.search(rf"^## {self.words['abstract']}\n(.*?)^## ", readme, re.M | re.S)[1].strip()
        return self.text(text).replace("\n\n", "\n\n" + (r"\hspace{2em}" if self.lang == "zh-TW" else r"\hspace{1.4em}"))

    def render(self):
        body = self.body()
        year, month, day = map(int, self.date.split("-"))
        date = f"{year} 年 {month} 月 {day} 日" if self.lang == "zh-TW" else f"{day} {calendar.month_name[month]} {year}"
        notes = NOTES[self.lang].replace("@V@", self.version[1:]).replace("@DOI@", self.doi)
        notes = notes.replace("@R@", f"{REPO}/blob/{self.version}").replace("@T@", f"{REPO}/tree/{self.version}")
        zh = self.lang == "zh-TW"
        main, _, sub = self.title.partition(": ")
        values = {"LANGUAGE": r"\Chinesetrue" if zh else "", "TITLE": self.title,
                  "VERSION": self.version, "KEYWORDS": KEYWORDS[self.lang], "LANG": self.lang,
                  "TABLENAME": self.words["table"], "DATE": date, "ABSTRACTNAME": self.words["abstract"],
                  "TITLETEX": main + (rf":\\ {sub}" if sub else ""),
                  "ALTTITLE": self.words["other"], "ABSTRACT": self.abstract(),
                  "KEYWORDSNAME": self.words["keywords"], "FRONTNOTES": notes,
                  "CONTENTSNAME": self.words["contents"], "BODY": body}
        template = (ROOT / "latex/paper.tex").read_text(encoding="utf-8")
        tex = re.sub(r"@([A-Z]+)@", lambda m: values[m[1]], template)
        entries = set(re.findall(r"\\entry\{(\d+)\}", tex))
        missing = set(re.findall(r"\\cf\{(\d+)\}", tex)) - entries
        linked = set(re.findall(r"\\hyperlink\{(h\d+)\}", tex)) - set(re.findall(r"\\hypertarget\{(h\d+)\}", tex))
        if missing or linked:
            raise ValueError(f"{self.lang}: unresolved references {sorted(missing)} or anchors {sorted(linked)}")
        return tex


def build(lang, out_dir, keep):
    paper = Paper(lang)
    name = f"taiwan-national-strategy-{paper.version}-{lang}"
    with tempfile.TemporaryDirectory() as tmp:
        tex = Path(tmp) / f"{name}.tex"
        tex.write_text(paper.render(), encoding="utf-8")
        if keep:
            shutil.copy(tex, out_dir)
        epoch = calendar.timegm((*map(int, paper.date.split("-")), 0, 0, 0))
        run = subprocess.run(["tectonic", "-Z", "deterministic-mode", "--keep-logs", tex.name], cwd=tmp,
                             env={**os.environ, "SOURCE_DATE_EPOCH": str(epoch)}, capture_output=True, text=True)
        if run.returncode:
            raise SystemExit(f"{lang}:\n{run.stderr[-3000:]}")
        log = tex.with_suffix(".log").read_text(encoding="utf-8", errors="replace")
        if keep:
            shutil.copy(tex.with_suffix(".log"), out_dir)
        glyphs = sorted(set(re.findall(r"Missing character: There is no (\S+)", log)))
        if glyphs:
            raise SystemExit(f"{lang}: missing glyphs {glyphs}")
        shutil.copy(tex.with_suffix(".pdf"), out_dir)
    print(out_dir / f"{name}.pdf")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "output/pdf")
    parser.add_argument("--keep-tex", action="store_true", help="also keep the generated LaTeX and log")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(lambda lang: build(lang, args.out, args.keep_tex), ("en", "zh-TW")))
