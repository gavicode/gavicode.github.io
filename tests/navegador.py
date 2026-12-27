"""Abre o portfólio num Chromium de verdade, confere e fotografa.
Uso: python tests/navegador.py PASTA_SAIDA [caminho do axe.min.js]"""
import functools
import http.server
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
SAI = Path(sys.argv[1])
SAI.mkdir(parents=True, exist_ok=True)
AXE = Path(sys.argv[2]).read_text() if len(sys.argv) > 2 else None
PAG = ["index.html", "caso-painel.html", "caso-notas.html", "curriculo.html", "en/index.html", "en/case-dashboard.html", "en/case-invoices.html", "en/resume.html"]
TELAS = [("pc", 1440, 900, False), ("baixo", 1366, 620, False), ("faixa", 2294, 769, False), ("largo", 1920, 1080, False), ("tablet", 820, 1180, True), ("cel", 390, 844, True), ("mini", 320, 640, True)]
FORA = """()=>[...new Set([...document.querySelectorAll('h1,h2,h3,p,a,button,li,dt,dd,b,summary span')].filter(e=>{if(e.closest('pre,.so-leitor,.pula,[aria-hidden=true],[hidden]')||!e.offsetWidth||!e.checkVisibility())return false;const b=e.getBoundingClientRect();return b.right>innerWidth+1||b.left<-14}).map(e=>e.textContent.trim().slice(0,40)))].slice(0,5)"""
SOBRE = """()=>{const V=[...document.querySelectorAll('h1,h2,h3,p,button,summary span,dt,dd,.bt,figcaption')].filter(e=>e.offsetWidth&&e.checkVisibility()&&!e.closest('.so-leitor,.pula,[aria-hidden=true],[hidden],.capa h1,.topo,.onde-usei,.pausa')&&e.textContent.trim());const r=[];for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++){const x=V[i],y=V[j];if(x.contains(y)||y.contains(x))continue;const a=x.getBoundingClientRect(),b=y.getBoundingClientRect(),w=Math.min(a.right,b.right)-Math.max(a.left,b.left),h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(w>6&&h>8)r.push(x.textContent.trim().slice(0,24)+' x '+y.textContent.trim().slice(0,24)+' '+Math.round(h))}return r.slice(0,4)}"""


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


PDFS = []


sv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(RAIZ)))
threading.Thread(target=sv.serve_forever, daemon=True).start()
U = f"http://127.0.0.1:{sv.server_address[1]}/"


def roda(tela):
    n, w, h, cel = tela
    R = []

    def ok(t, c, x=""):
        R.append(("ok    " if c else "FALHA ") + f"{n}: {t}" + ("" if c else f" -> {x}"))

    try:
        _roda(n, w, h, cel, ok)
    except Exception as x:
        ok("o teste parou", False, str(x)[:500])
    return R


def _roda(n, w, h, cel, ok):
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--enable-unsafe-swiftshader"])
        c = b.new_context(viewport=dict(width=w, height=h), is_mobile=cel, has_touch=cel, locale="pt-BR")
        g = c.new_page()
        g.goto(U + "index.html")
        g.wait_for_timeout(1300)
        g.screenshot(path=str(SAI / f"{n}-porta.jpg"), type="jpeg", quality=70)
        ok("pergunta o idioma antes de abrir", g.locator(".porta").is_visible() and g.locator(".porta b").all_inner_texts() == ["Português", "English"])
        ok("pergunta cabe na tela", not g.evaluate("[...document.querySelectorAll('.porta b,#porta-t')].filter(e=>{const b=e.getBoundingClientRect();return b.left<0||b.right>innerWidth||b.top<0||b.bottom>innerHeight}).length"))
        ok("resto da página espera a escolha", g.evaluate("document.querySelector('main').inert"))
        if not cel:
            g.mouse.move(w * .3, h * .5)
            g.wait_for_timeout(900)
            g.screenshot(path=str(SAI / f"{n}-porta-lado.jpg"), type="jpeg", quality=70)
        g.locator(".p-pt").click()
        g.wait_for_timeout(500)
        g.screenshot(path=str(SAI / f"{n}-porta-sai.jpg"), type="jpeg", quality=60)
        for k, ms in enumerate((420, 400, 500, 900, 1500)):
            g.wait_for_timeout(ms)
            g.screenshot(path=str(SAI / f"{n}-nome-{k}.jpg"), type="jpeg", quality=66)
        ok("entra em português", g.evaluate("!document.querySelector('.porta')&&!document.querySelector('main').inert&&!document.documentElement.classList.contains('pergunta')"))
        ok("retrato em código ligado", g.evaluate("!!document.querySelector('.retrato canvas')"))
        ok("nome volta às letras certas", g.evaluate("new Promise(r=>{let n=0;const v=()=>{const t=[...document.querySelectorAll('.capa h1 i')].map(i=>i.dataset.c).join('');r(t)};setTimeout(v,300)})") == "GabrielSouza")
        x = g.evaluate("(()=>{const c=document.querySelector('.capa').getBoundingClientRect(),t=document.querySelector('.topo').getBoundingClientRect();return [...document.querySelectorAll('.capa h1 i,.frase')].filter(e=>{const b=e.getBoundingClientRect();return b.top<t.bottom-b.height*.12||b.bottom>c.bottom+2}).length})()")
        ok("nome e frase inteiros na abertura", x == 0, x)
        x = g.evaluate("(()=>{const f=document.querySelector('.frase').getBoundingClientRect(),h=[...document.querySelectorAll('.capa h1 i')].map(e=>e.getBoundingClientRect());return Math.max(...h.map(b=>b.top+b.height*.9))-f.top})()")
        ok("nome não encosta na frase", x < 12, x)
        if not cel:
            q = g.locator(".retrato").bounding_box()
            for k in range(14):
                g.mouse.move(q["x"] + q["width"] * (.25 + .035 * k), q["y"] + q["height"] * (.12 + .02 * k))
                g.wait_for_timeout(45)
            g.screenshot(path=str(SAI / f"{n}-revela.jpg"), type="jpeg", quality=70)
        g.locator(".pausa").click()
        ok("dá para parar o movimento", g.evaluate("document.documentElement.classList.contains('quieto')"))
        g.goto("about:blank")
        g.goto(U + "index.html")
        ok("não pergunta de novo", not g.locator(".porta").count())
        g.close()
        g = c.new_page()
        er = []
        g.on("console", lambda m: er.append(m.text) if m.type == "error" else None)
        g.on("pageerror", lambda x: er.append(str(x)))

        def foto(q):
            g.screenshot(path=str(SAI / f"{n}-{q}.jpg"), type="jpeg", quality=66)

        for q in PAG:
            nome = q.replace("/", "-").replace(".html", "")
            er.clear()
            g.goto(U + q)
            g.wait_for_timeout(1700)
            if not q.startswith("en/") or n in ("pc", "cel"):
                foto(nome + "-00")
            ok(f"{q} sem barra lateral", g.evaluate("document.documentElement.scrollWidth<=innerWidth"), g.evaluate("document.documentElement.scrollWidth"))
            x = g.evaluate("[...document.querySelectorAll('.redes a')].filter(a=>{const b=a.getBoundingClientRect();return b.width>=44&&b.height>=44&&a.getAttribute('aria-label')&&a.querySelector('path').getBBox().width>10}).length")
            ok(f"{q} ícones das redes", x == (0 if "curriculo" in q or "resume" in q else 9), x)
            x = g.evaluate(FORA)
            ok(f"{q} nada cortado na lateral", not x, x)
            x = g.evaluate("[...document.querySelectorAll('.folha .exp .dest li')].filter(e=>e.offsetWidth<e.closest('.exp>li').lastElementChild.offsetWidth*.9).length")
            ok(f"{q} itens do currículo na largura toda", x == 0, x)
            x = g.evaluate(SOBRE)
            ok(f"{q} texto sobre texto", not x, x)
            if n in ("pc", "cel") and not q.startswith("en/"):
                alt, y, k = g.evaluate("document.documentElement.scrollHeight"), h - 70, 1
                while y < alt - 60:
                    g.evaluate(f"scrollTo({{top:{y},behavior:'instant'}})")
                    g.wait_for_timeout(1050)
                    foto(f"{nome}-{k:02d}")
                    y += h - 70
                    k += 1
            x = g.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src)")
            ok(f"{q} imagens existem", not x, x)
            ok(f"{q} sem erro no console", not er, er[:3])
        if n in ("pc", "cel"):
            g.goto(U + "index.html")
            for k, ms in enumerate((120, 250, 250, 300, 300)):
                g.wait_for_timeout(ms)
                foto(f"x-abre-{k}")
            g.wait_for_timeout(900)
            g.locator(".frase .bt").first.click(no_wait_after=True)
            g.wait_for_timeout(220)
            foto("x-troca-1")
            g.wait_for_url("**/curriculo.html")
            g.wait_for_timeout(260)
            foto("x-troca-2")
            g.wait_for_timeout(1300)
            ok("troca de página termina", g.evaluate("!document.getElementById('troca')&&!document.documentElement.classList.contains('chega')"))
            g.go_back()
            g.wait_for_timeout(1500)
            ok("voltar não deixa a tela coberta", g.evaluate("!document.getElementById('troca')"))
            b1 = g.locator("[data-corre] button")
            b1.scroll_into_view_if_needed()
            g.wait_for_timeout(8200)
            b1.click()
            g.wait_for_timeout(3400)
            foto("x-corrida")
            g.wait_for_timeout(4400)
            t = g.locator("[data-t]").all_inner_texts()
            ok("corrida termina em 6,8 e 0,1", t == ["6,8", "0,1"], t)
            g.locator(".abas a").nth(2).click()
            ok("aba de linguagem", g.locator(".prova:visible").count() == 1 and "TypeScript" in g.locator(".prova:visible").inner_text())
            g.wait_for_timeout(400)
            foto("x-aba")
            g.locator(".muro button", has_text="Docker").click()
            g.wait_for_timeout(500)
            ok("tecnologia diz onde foi usada", "GaviTax" in g.locator(".onde-usei").inner_text())
            foto("x-docker")
            g.locator(".redes").scroll_into_view_if_needed()
            g.wait_for_timeout(1300)
            foto("x-redes")
            g.locator(".tarja").click()
            g.wait_for_timeout(700)
            ok("tarja responde", len(g.locator(".fala").inner_text()) > 5)
            foto("x-tarja")
            g.goto("about:blank")
            g.goto(U + "index.html#p=sql")
            g.wait_for_timeout(1600)
            ok("endereço antigo abre a ferramenta", g.evaluate("document.getElementById('p-sql').open"))
            foto("x-ferramenta")
            g.keyboard.press("Control+k")
            g.wait_for_timeout(600)
            g.locator("#cmd").fill("python")
            g.wait_for_timeout(200)
            foto("x-ctrlk")
            ok("Ctrl K acha", g.locator("dialog li").count() > 0)
            g.locator("#cmd").press("Enter")
            g.wait_for_timeout(900)
            ok("Ctrl K leva à linguagem", "Python" in g.locator(".prova:visible").inner_text())
            if not cel:
                g.goto(U + "index.html#projetos")
                g.wait_for_timeout(1500)
                g.locator(".ferr summary").nth(2).hover()
                g.mouse.move(700, 420)
                g.locator(".ferr summary").nth(3).hover()
                g.wait_for_timeout(1200)
                foto("x-espia")
            g.goto(U + "index.html")
            g.wait_for_timeout(300)
            g.locator(".idioma").click(no_wait_after=True)
            g.wait_for_url("**/en/index.html")
            ok("troca de idioma", "Open to remote" in g.inner_text("main"))
            g.evaluate("localStorage.setItem('gv-lang','pt')")
            if cel:
                g.goto(U + "index.html")
                g.wait_for_timeout(1500)
                g.locator(".b-cmd").click()
                g.wait_for_timeout(500)
                foto("x-menu")
                g.locator("dialog li a", has_text="Tecnologias").first.click()
                g.wait_for_timeout(1200)
                ok("menu do celular leva à seção", g.evaluate("Math.abs(document.getElementById('tecnologias').getBoundingClientRect().top)<160"))
            for m, o in (("parado", dict(reduced_motion="reduce")), ("semjs", dict(java_script_enabled=False))):
                c2 = b.new_context(viewport=dict(width=w, height=h), is_mobile=cel, **o)
                c2.add_init_script("try{localStorage.setItem('gv-lang','pt')}catch(e){}")
                g2 = c2.new_page()
                g2.goto(U + "index.html")
                g2.wait_for_timeout(1500 if m == "semjs" else 300)
                g2.screenshot(path=str(SAI / f"{n}-{m}.jpg"), type="jpeg", quality=45, full_page=True, scale="css")
                c2.close()
            if AXE:
                c3 = b.new_context(viewport=dict(width=w, height=h), is_mobile=cel, reduced_motion="reduce", bypass_csp=True)
                g3 = c3.new_page()
                g3.goto(U + "index.html")
                g3.wait_for_timeout(400)
                g3.evaluate(AXE)
                v = g3.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','best-practice']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.slice(0,3).map(n=>n.target.join(' ')).join(' | ')))")
                ok("pergunta do idioma: acessibilidade (axe)", not v, v)
                g3.evaluate("localStorage.setItem('gv-lang','pt')")
                for q in PAG:
                    g3.goto(U + q)
                    g3.wait_for_timeout(300)
                    g3.evaluate(AXE)
                    v = g3.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','best-practice']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.slice(0,3).map(n=>n.target.join(' ')).join(' | ')))")
                    ok(f"{q} acessibilidade (axe)", not v, v)
        b.close()


with sync_playwright() as p:  # o PDF do currículo e a imagem de compartilhar saem do mesmo navegador
    b = p.chromium.launch()
    c = b.new_context(viewport=dict(width=1200, height=630), reduced_motion="reduce", bypass_csp=True)
    c.add_init_script("try{localStorage.setItem('gv-lang',location.pathname.includes('/en/')?'en':'pt')}catch(e){}")
    g = c.new_page()
    for q, a in (("curriculo.html", "Gabriel-Souza-curriculo.pdf"), ("en/resume.html", "Gabriel-Souza-resume.pdf")):
        g.goto(U + q)
        g.wait_for_timeout(400)
        g.pdf(path=str(SAI / a), prefer_css_page_size=True, print_background=True, tagged=True)
        PDFS.append(("ok    " if (SAI / a).read_bytes().count(b"/Type /Page\n") == 1 else "FALHA ") + f"{a} em uma página")
    for q, a in (("index.html", "capa-pt.png"), ("en/index.html", "capa-en.png")):
        g.goto(U + q)
        g.add_style_tag(content=".topo,.pausa{display:none!important}.capa{min-height:630px!important}.frase .acoes{display:none}")
        g.wait_for_timeout(500)
        g.screenshot(path=str(SAI / a))
    b.close()
with ThreadPoolExecutor(4) as ex:
    R = PDFS + [x for r in ex.map(roda, TELAS) for x in r]
(SAI / "resultado.txt").write_text("\n".join(R), encoding="utf-8")
F = [x for x in R if x.startswith("FALHA")]
print(len(R) - len(F), "de", len(R))
print("\n".join(F))
