import hashlib
import json
import re
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGINAS = ["index.html", "caso-painel.html", "caso-notas.html", "curriculo.html", "en/index.html", "en/case-dashboard.html", "en/case-invoices.html", "en/resume.html"]
# termos que não podem aparecer, guardados só como resumo (tamanho: resumos)
PROIBIDOS = {6: ['ef93b43b2ded6172e2b7'], 7: ['4908460adf00eec96b9c', '7c9036be2fecf2176aac'], 8: ['9783c39df1b7fd5a5700', 'b42979073f455d89f4f2', '3ce7a485301932623271'], 9: ['11ef29654ec541f3c869'], 5: ['c5d8b734f61e38bc5847'], 4: ['700c784a100ebbc7467d']}
TEXTO = {".html", ".js", ".css", ".svg", ".txt", ".md", ".json", ".py", ".yml"}


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.ids, self.inline = [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if "style" in a or any(k.startswith("on") for k in a) or tag == "style" or (tag == "script" and not a.get("src") and a.get("type") != "application/ld+json"):
            self.inline.append(tag)
        for k in ("src", "href", "poster"):
            if a.get(k) and not (tag == "link" and a.get("rel") in ("canonical", "alternate")):
                self.refs.append(a[k])


def ler(p):
    r = Leitor()
    r.feed((ROOT / p).read_text(encoding="utf-8"))
    return r


class SiteTests(unittest.TestCase):
    def test_termos_proibidos(self):
        vistos = {}
        for f in ROOT.rglob("*"):
            if f.is_file() and f.suffix in TEXTO and ".git" not in f.relative_to(ROOT).parts:
                t = f.read_text(encoding="utf-8", errors="ignore").lower()
                for n in PROIBIDOS:
                    for x in {t[i:i + n] for i in range(len(t) - n + 1)}:
                        vistos.setdefault((n, x), f)
        for (n, x), f in vistos.items():
            self.assertNotIn(hashlib.sha256(("gavicode:" + x).encode()).hexdigest()[:20], PROIBIDOS[n], f"termo proibido em {f.relative_to(ROOT)}")

    def test_links_e_arquivos(self):
        ids = {p: ler(p).ids for p in PAGINAS}
        for p in PAGINAS:
            self.assertEqual(len(ids[p]), len(set(ids[p])), f"id repetido em {p}")
            for r in ler(p).refs:
                if re.match(r"(https?|mailto):", r):
                    self.assertNotIn("http://", r)
                    continue
                arq, _, ancora = r.partition("#")
                arq = arq.partition("?")[0]
                alvo = ((ROOT / p).parent / arq).resolve() if arq else (ROOT / p).resolve()
                self.assertTrue(alvo.exists(), f"{p}: falta {r}")
                rel = alvo.relative_to(ROOT).as_posix()
                if ancora and rel in ids:
                    self.assertIn(ancora, ids[rel], f"{p}: {r}")

    def test_sem_codigo_em_linha(self):
        for p in PAGINAS:
            self.assertEqual(ler(p).inline, [], p)
            self.assertIn("Content-Security-Policy", (ROOT / p).read_text(encoding="utf-8"))

    def test_indexavel(self):
        for p in PAGINAS:
            t = (ROOT / p).read_text(encoding="utf-8")
            self.assertNotIn("noindex", t)
            for tag in ('rel="canonical"', 'property="og:image"', 'name="twitter:card"', 'hreflang="en"', 'rel="icon"'):
                self.assertIn(tag, t, p)

    def test_idiomas_iguais(self):
        import sys
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(ROOT / "tools"))
        from textos import T

        def forma(v):
            return [forma(x) for x in v] if isinstance(v, (list, tuple)) else None
        self.assertEqual(T["pt"].keys(), T["en"].keys())
        for k in T["pt"]:
            self.assertEqual(forma(T["pt"][k]), forma(T["en"][k]), k)
        for v in T.values():
            self.assertNotRegex(json.dumps(v, ensure_ascii=False), "[\u2013\u2014]")

    def test_paginas_em_dia(self):
        antes = {p: (ROOT / p).read_text(encoding="utf-8") for p in PAGINAS}
        subprocess.run(["python3", str(ROOT / "tools/montar.py")], check=True, capture_output=True)
        for p in PAGINAS:
            self.assertEqual(antes[p], (ROOT / p).read_text(encoding="utf-8"), f"{p}: rode tools/montar.py")


if __name__ == "__main__":
    unittest.main()
