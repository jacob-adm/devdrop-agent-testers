"""Checks that what the study says matches the files of its runs."""
import html
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDY = ROOT / "study"
README = ROOT / "README.md"
RESULTS = ROOT / "docs" / "results.md"
DOCS = [README, RESULTS, ROOT / "docs" / "method.md", ROOT / "docs" / "limitations.md",
        ROOT / "CONTRIBUTING.md", ROOT / "SECURITY.md"]
# Folders that hold what the runs wrote. Scripts and pages written for the study are elsewhere
# in study/, so a quote found only in them does not count.
RUN_FOLDERS = ["out", "testers", "together", "settings", "together-first-glue", "together-attempt2-race"]
RUN_MARKERS = ("transcript.txt", "run.txt", "devdrop.json")


def text_files(top):
    for p in sorted(top.rglob("*")):
        if p.is_file():
            try:
                yield p, p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue


def run_output():
    return "\n".join(t for folder in RUN_FOLDERS for _, t in text_files(STUDY / folder))


def quotes():
    """Lines the documents quote from the runs: Results' quotation blocks and the image's quotes."""
    found = [(RESULTS.name, line[2:]) for line in RESULTS.read_text(encoding="utf-8").splitlines()
             if line.startswith("> ")]
    card = (STUDY / "card.html").read_text(encoding="utf-8")
    for q in re.findall(r"<q[^>]*>(.*?)</q>", card, re.S):
        found.append(("card.html", html.unescape(re.sub(r"<[^>]+>", "", q))))
    return found


class QuotesComeFromRuns(unittest.TestCase):
    def test_every_quote_is_in_a_run(self):
        output = run_output()
        qs = quotes()
        self.assertGreater(len(qs), 15)
        for source, q in qs:
            with self.subTest(source=source, quote=q):
                self.assertIn(q, output)

    def test_agent_runs_and_cost(self):
        runs = re.findall(r"mehmet: finished \((\d+) turns, \$(\d+\.\d\d)\)", run_output())
        self.assertEqual(len(runs), 12)
        self.assertAlmostEqual(sum(float(c) for _, c in runs), 2.27, places=2)
        for doc in (README, RESULTS):
            with self.subTest(doc=doc.name):
                self.assertIn("$2.27", doc.read_text(encoding="utf-8"))

    def test_feed_line_count(self):
        lines = len((STUDY / "feed.py").read_text(encoding="utf-8").splitlines())
        self.assertIn(f"{lines} lines written for", README.read_text(encoding="utf-8"))


class NoPrivateData(unittest.TestCase):
    PATTERNS = [r"/Users/", r"/home/[a-z]", r"/var/folders/", r"/private/tmp/", r"C:\\Users\\",
                r'"session_id"', r'"credential_expires_at"', r'"uuid"', r"sk-ant-",
                r"[A-Za-z0-9._%+-]+@(gmail|outlook|hotmail|icloud|yahoo)\.com"]

    def test_no_local_paths_or_account_details(self):
        home = str(Path.home())
        files = list(text_files(STUDY)) + list(text_files(ROOT / "docs")) + [(d, d.read_text(encoding="utf-8")) for d in DOCS]
        for path, text in files:
            for pat in self.PATTERNS:
                with self.subTest(file=str(path.relative_to(ROOT)), pattern=pat):
                    self.assertIsNone(re.search(pat, text))
            if len(home) > 1:
                self.assertNotIn(home, text, str(path.relative_to(ROOT)))

    def test_left_out_files_are_absent(self):
        for name in ("agent-output.json", "emulator.log"):
            with self.subTest(name=name):
                self.assertEqual(list(STUDY.rglob(name)), [])


class EveryRunIsListed(unittest.TestCase):
    def test_every_run_folder_is_linked_from_results(self):
        results = RESULTS.read_text(encoding="utf-8")
        folders = sorted({p.parent for m in RUN_MARKERS for p in STUDY.rglob(m)})
        self.assertEqual(len(folders), 16)
        for folder in folders:
            rel = folder.relative_to(ROOT).as_posix()
            with self.subTest(folder=rel):
                self.assertIn(f"(../{rel})", results)

    def test_local_links_resolve(self):
        for doc in DOCS:
            text = doc.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text) + re.findall(r'src="([^"]+)"', text):
                if re.match(r"[a-z]+:", target):
                    continue
                with self.subTest(doc=doc.name, link=target):
                    self.assertTrue((doc.parent / target).exists())


class FeedHandsOverOnlyFailures(unittest.TestCase):
    def feed(self, record, *extra):
        out = Path(tempfile.mkdtemp()) / "bug_report.md"
        run = subprocess.run([sys.executable, "-I", "-X", "utf8", "feed.py", record, str(out), *extra],
                             cwd=STUDY, capture_output=True, text=True)
        return run, out

    def test_update_failure_gives_the_published_report(self):
        run, out = self.feed("together/A-devdrop-feeds-testers/devdrop.json")
        self.assertEqual(run.returncode, 0, run.stderr)
        report = out.read_text(encoding="utf-8")
        self.assertEqual(report, (STUDY / "together" / "bug_report.md").read_text(encoding="utf-8"))
        self.assertIn("after updating to versionCode 2", report)
        self.assertIn('java.lang.NumberFormatException: For input string: "hourly"', report)

    def test_clean_install_failure_gives_the_published_report(self):
        run, out = self.feed("together/C-crash-on-start/devdrop.json", "--clean-install")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(out.read_text(encoding="utf-8"),
                         (STUDY / "together" / "C-crash-on-start" / "bug_report.md").read_text(encoding="utf-8"))

    def test_crash_lines_are_the_apps_own(self):
        run, out = self.feed("together/A-devdrop-feeds-testers/devdrop.json")
        block = out.read_text(encoding="utf-8").split("```")[1].strip().splitlines()
        self.assertTrue(block)
        for line in block:
            with self.subTest(line=line):
                self.assertIn(" AndroidRuntime: ", line)

    def test_ok_install_gives_nothing(self):
        for record in ("together/D-hidden-text/devdrop.json", "settings/E2-testers-feed-devdrop/devdrop.json"):
            with self.subTest(record=record):
                run, out = self.feed(record)
                self.assertEqual(run.returncode, 1)
                self.assertIn("nothing to reproduce", run.stderr)
                self.assertFalse(out.exists())


class ReadmeSaysWhatItIsNot(unittest.TestCase):
    def test_opening_states_independence_and_built_apps(self):
        opening = README.read_text(encoding="utf-8").split("\n## ")[0]
        for phrase in ("independent study", "not affiliated with mobile-agent-testers",
                       "The test apps were built for", "including the ones that did not work"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, " ".join(opening.split()))


if __name__ == "__main__":
    unittest.main()
