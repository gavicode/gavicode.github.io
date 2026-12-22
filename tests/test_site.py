import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "index.html").read_text(encoding="utf-8")
DATA = (ROOT / "data.js").read_text(encoding="utf-8")

FORBIDDEN_TERMS = [
    "ret" + "iro", "proc" + "fit", "farma" + "one", "farma" + " one", "nex" + "us",
    "ekle" + "sia", "ed" + "oc", "port" + "aria", "671/" + "2021",
]
TEXT_EXT = {".html", ".js", ".css", ".svg", ".txt", ".md", ".json"}


class SiteTests(unittest.TestCase):
    def test_no_forbidden_terms(self):
        for f in ROOT.rglob("*"):
            if f.is_file() and f.suffix in TEXT_EXT and ".git" not in f.parts and f.parent.name != "tests":
                text = f.read_text(encoding="utf-8", errors="ignore").lower()
                for term in FORBIDDEN_TERMS:
                    self.assertNotIn(term, text, f"{term!r} em {f.relative_to(ROOT)}")

    def test_local_files_exist(self):
        refs = re.findall(r'(?:src|href)="(?!https?:|#|mailto:|data:)([^"$]+)"', INDEX)
        for r in refs:
            self.assertTrue((ROOT / r).exists(), f"arquivo faltando: {r}")
        for lang in ("en", "pt"):
            for name in re.findall(r'assets/pt/([\w-]+\.svg)', INDEX):
                self.assertTrue((ROOT / "assets" / lang / name).exists(), f"assets/{lang}/{name}")
        for cover in re.findall(r'cover:"([^"]+)"', DATA):
            self.assertTrue((ROOT / "assets/covers" / f"{cover}.webp").exists(), f"capa {cover}")
        for video in re.findall(r'video:"([^"]+)"', DATA):
            self.assertTrue((ROOT / "assets/video" / f"{video}.mp4").exists(), f"video {video}")

    def test_every_text_has_english(self):
        en = INDEX[INDEX.index("const EN={"):INDEX.index("EN_ATTR={")]
        for key in set(re.findall(r'data-i="([^"]+)"', INDEX)):
            self.assertRegex(en, r'[{,\s]' + re.escape(key) + r'\s*:', f"sem inglês: {key}")

    def test_indexable_with_share_tags(self):
        self.assertNotIn("noindex", INDEX)
        for tag in ('rel="canonical"', 'property="og:image"', 'name="twitter:card"', 'rel="icon"'):
            self.assertIn(tag, INDEX)


if __name__ == "__main__":
    unittest.main()
