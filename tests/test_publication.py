"""Check the publication surfaces, reference locations and shipped audit snapshot."""
import csv
import re
import unittest
from collections import Counter
from urllib.parse import unquote

from scripts import citation_index as index
from scripts import fulltext_evidence as evidence


class PublicationTests(unittest.TestCase):
    def test_chapter_concordance(self):
        self.assertEqual(index.DEST.read_text(encoding="utf-8"), index.render())
        with index.DEST.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([int(r["number"]) for r in rows], sorted(evidence.reference_entries()))
        for row in rows:
            self.assertEqual(bool(row["chapters"]), int(row["body_uses_per_language"]) > 0)
            self.assertEqual(bool(row["urls"]), row["link_scope"] != "no_url")

    def test_version_and_title(self):
        root = evidence.ROOT
        readme = (root / "README.md").read_text()
        cff = (root / "CITATION.cff").read_text()
        version = re.search(r'^version: "([^"]+)"$', cff, re.M)[1]
        released = re.search(r'^date-released: "([^"]+)"$', cff, re.M)[1]
        title = re.search(r'^title: "([^"]+)"$', cff, re.M)[1]
        self.assertIn("releases/tag/v" + version, readme)
        self.assertIn("releases/tag/v" + version, cff)
        self.assertIn(f"## [{version}] - {released}", (root / "CHANGELOG.md").read_text())
        self.assertEqual(readme.splitlines()[0], "# " + title)
        self.assertEqual(evidence.DOCS[1].read_text().splitlines()[0], "# " + title)
        doi = re.search(r'^doi: "(10\.5281/zenodo\.\d+)"$', cff, re.M)[1]
        self.assertIn(f"doi          = {{{doi}}}", readme)
        self.assertIn(f"Zenodo. https://doi.org/{doi}", readme)
        for path in evidence.DOCS:
            self.assertIn(f"[doi:{doi}](https://doi.org/{doi})", path.read_text())
            self.assertIn(f"v{version} · {released}", path.read_text().splitlines()[2])
            self.assertIn(f"v{version}", path.with_name("verification-report.md").read_text().splitlines()[2])

    def test_reading_links_and_headings(self):
        # The chapter and section headings used in navigation have no inline HTML.
        root = evidence.ROOT
        paths = [root / "README.md", *(root / "docs").glob("*/*.md")]
        self.assertEqual({p.name for p in (root / "docs/en").glob("*.md")},
                         {p.name for p in (root / "docs/zh-TW").glob("*.md")})
        headings = {}
        for page in paths:
            for dest in re.findall(r"\]\(([^)\n]+)\)", page.read_text().split("<details>")[0]):
                if dest.startswith(("http:", "https:", "<http", "mailto:")):
                    continue
                name, _, fragment = unquote(dest).partition("#")
                target = (page.parent / name).resolve() if name else page
                self.assertTrue(target.exists(), f"{page.name} links to missing {dest}")
                if fragment:
                    if target not in headings:
                        titles = re.findall(r"^#{1,6} (.+)$", target.read_text(), re.M)
                        headings[target] = {re.sub(r"[^\w\s-]", "", s.lower()).replace(" ", "-")
                                            for s in titles}
                    self.assertIn(fragment, headings[target], f"{page.name} links to missing #{fragment}")

    def test_release_link_snapshot(self):
        root = evidence.ROOT
        with (root / "references/url-audit-v1.1.0.csv").open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len({r["source_id"] for r in rows if r["source_id"]}), 393)
        by_url = {row["url"]: row["status"] for row in rows}
        self.assertEqual(Counter(by_url.values()), dict(reachable=347, access_restricted=85, other=20))
        for row in rows:
            self.assertEqual(row["status"], by_url[row["url"]])
            self.assertEqual(row["checked_tw"], "2026-12-17")
            if row["status"] == "reachable":
                self.assertEqual(row["last_http"], "200")
        # These are release-specific counts. Later versions retain the frozen checks.
        if 'version: "1.1.0"' in (root / "CITATION.cff").read_text():
            registry = evidence.read("references/source-registry.json")["registry"]
            self.assertEqual({(r["source_id"], r["url"], r["status"]) for r in registry},
                             {(r["source_id"], r["url"], r["status"]) for r in rows if r["source_id"]})
            all_urls = {url for ref in evidence.reference_entries().values() for url in index.URL.findall(ref)}
            self.assertEqual(set(by_url), all_urls | {r["url"] for r in registry})
