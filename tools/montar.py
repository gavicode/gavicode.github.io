"""Monta as páginas do portfólio (português na raiz, inglês em /en).

Uso: python tools/montar.py            escreve as páginas no repositório
     python tools/montar.py PASTA      escreve uma prévia completa em PASTA (sem PDF, sem indexação)
"""
import html, json, math, re, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from textos import T, LING, REDES, LI, GH, MAIL, EMPRESA
from textos_mais import TEC, NOMES_EN
from icones import ICONES

RAIZ = Path(__file__).resolve().parent.parent
PREVIA = len(sys.argv) > 1
SAIDA = Path(sys.argv[1]) if PREVIA else RAIZ
SITE = "https://gavicode.github.io/"
e = html.escape
PROJ = json.loads(subprocess.check_output(["node", "-e", "const f=require('fs');const o=new Function(f.readFileSync('data.js','utf8')+';return PROJ')();console.log(JSON.stringify(o))"], cwd=RAIZ))
ARQ = {"pt": dict(inicio="index.html", caso="caso-painel.html", notas="caso-notas.html", cv="curriculo.html"),
       "en": dict(inicio="index.html", caso="case-dashboard.html", notas="case-invoices.html", cv="resume.html")}
CSP = "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; media-src 'self'; base-uri 'none'; form-action 'none'"


def loc(v, l):
    return v if isinstance(v, str) else (v or {}).get(l, "")


def fora(url, texto, classe=""):
    c = f' class="{classe}"' if classe else ""
    return f'<a{c} href="{url}" target="_blank" rel="noopener">{texto}</a>'


def pagina(l, qual, corpo, titulo, desc, classe=""):
    t, r = T[l], "" if l == "pt" else "../"
    o = t["outra_l"]
    irmao = ("en/" if l == "pt" else "../") + ARQ[o][qual]
    pasta = "" if l == "pt" else "en/"
    irmao_l = irmao + ("?lang=pt" if o == "pt" and qual == "inicio" and not PREVIA else "")
    end = lambda x, q: SITE + ("" if x == "pt" else "en/") + ("" if q == "inicio" else ARQ[x][q])
    ini = ARQ[l]["inicio"] if qual != "inicio" else ""
    nav = "".join(f'<a href="{ini}#{i}">{e(n)}</a>' for i, n in t["nav"])
    pessoa = {"@context": "https://schema.org", "@type": "Person", "name": "Gabriel Souza", "alternateName": "GaviCode", "url": SITE,
              "image": SITE + "assets/novo/gabriel.webp", "jobTitle": t["v_cargo"], "email": "mailto:" + MAIL,
              "address": {"@type": "PostalAddress", "addressCountry": "BR"}, "knowsLanguage": ["pt-BR", "en"],
              "alumniOf": [{"@type": "CollegeOrUniversity", "name": "UTFPR"}, {"@type": "CollegeOrUniversity", "name": "Estácio"}],
              "memberOf": {"@type": "Organization", "name": "APDADOS"},
              "knowsAbout": [x for _, v in t["v_hab"] for x in v.split(", ")], "sameAs": [u for _, u in REDES]}
    ld = f'<script type="application/ld+json">{json.dumps(pessoa, ensure_ascii=False)}</script>' if qual == "inicio" else ""
    rob = '<meta name="robots" content="noindex">\n' if PREVIA else ""
    seg = "" if PREVIA else f'<meta http-equiv="Content-Security-Policy" content="{CSP}">\n'
    rod = "".join(f'<a href="{u}">{e(n)}</a>' for n, u in t["mais"])
    corpo = re.sub(r">([^<]+)<", lambda m: ">" + re.sub(r"\be-mails?\b", r'<span class="nq">\g<0></span>', m[1]) + "<", corpo)
    h = f"""<!DOCTYPE html>
<html lang="{'pt-BR' if l == 'pt' else 'en'}">
<head>
<meta charset="utf-8">
<title>{e(titulo)}</title>
{rob}{seg}<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(desc)}">
<meta name="author" content="Gabriel Souza">
<meta name="theme-color" content="#ffd60a">
<link rel="canonical" href="{end(l, qual)}">
<link rel="alternate" hreflang="pt-BR" href="{end('pt', qual)}">
<link rel="alternate" hreflang="en" href="{end('en', qual)}">
<link rel="alternate" hreflang="x-default" href="{end('en', qual)}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{end(l, qual)}">
<meta property="og:site_name" content="Gabriel Souza">
<meta property="og:locale" content="{'pt_BR' if l == 'pt' else 'en_US'}">
<meta property="og:image" content="{SITE}assets/novo/capa-{l}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t['alt'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{r}assets/novo/icone.svg">
<link rel="icon" sizes="32x32" href="{r}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="preload" href="{r}assets/novo/letra.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/novo/site.css">
<script src="{r}assets/novo/porta.js"></script>
{f'<script src="{r}assets/novo/retrato.js" defer></script>' if qual == "inicio" else ""}{ld}
</head>
<body class="p-{qual}{' ' + classe if classe else ''}" data-l="{l}" data-irmao="{irmao_l}">
{porta() if qual == "inicio" and l == "pt" else ""}<a class="pula" href="#conteudo">{e(t['pula'])}</a>
<header class="topo">
<a class="marca" href="{ARQ[l]['inicio']}">Gabriel Souza</a>
<nav aria-label="{e(t['menu'])}">{nav}<a class="n-cv" href="{ARQ[l]['cv']}"{' aria-current="page"' if qual == 'cv' else ''}>{e(t['cv'])}</a></nav>
<button class="b-cmd" type="button" data-cmd hidden><span class="gr">{e(t['comandos'])} <kbd>Ctrl K</kbd></span><span class="pq">{e(t['menu'])}</span></button>
<a class="idioma" href="{irmao_l}" hreflang="{'en' if o == 'en' else 'pt-BR'}" lang="{'en' if o == 'en' else 'pt-BR'}" data-idioma="{o}">{e(t['outra'])}</a>
</header>
<main id="conteudo" tabindex="-1">
{corpo}
</main>
<footer class="rodape"><p>© 2026 Gabriel Souza. {e(t['rodape'])}</p><p>{nav}{rod}</p></footer>
<script src="{r}assets/novo/site.js" defer></script>
</body>
</html>
"""
    f = SAIDA / pasta / ARQ[l][qual]
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(h, encoding="utf-8")


def porta():
    """Pergunta o idioma antes de abrir. Só aparece na raiz, com JavaScript e sem escolha guardada."""
    p, i = T["pt"], T["en"]
    return f"""<div class="porta" role="dialog" aria-modal="true" aria-labelledby="porta-t">
<p id="porta-t">{e(p['porta_t'])} <span lang="en">{e(i['porta_t'])}</span></p>
<a class="p-pt" href="#top" data-idioma="pt" data-fica><small>{e(p['porta_s'])}</small><b>{e(p['porta_b'])}</b></a>
<a class="p-en" href="en/index.html" hreflang="en" lang="en" data-idioma="en"><small>{e(i['porta_s'])}</small><b>{e(i['porta_b'])}</b></a>
<div class="porta-foto" data-retrato="porta"><img src="assets/novo/gabriel-560.webp" srcset="assets/novo/gabriel-560.webp 560w, assets/novo/gabriel.webp 867w" sizes="(max-width:900px) 70vw, 60vh" width="867" height="1136" alt=""></div>
</div>
"""


def letras(palavra):
    return f'<span class="t">{"".join(f"<i>{c}</i>" for c in palavra)}</span>'


def tecnologias(l):
    t, i = T[l], 0 if l == "pt" else 1
    grupos = ""
    for nome, itens in TEC:
        grupos += f'<div class="grupo"><h3>{e(nome[i])}</h3><ul>' + "".join(
            f'<li><button type="button" class="{"g" if x[1] else "m"}" data-onde="{e(x[2 + i])}">{e(NOMES_EN.get(x[0], x[0]) if i else x[0])}</button></li>' for x in itens) + "</ul></div>"
    return f"""<section class="tec" id="tecnologias">
<div class="cab"><h2 class="abre">{e(t['tec_h'])}</h2><p>{e(t['tec_p'])}</p></div>
<div class="muro">{grupos}</div>
<p class="onde-usei" aria-hidden="true"><b></b> <span>{e(t['tec_ini'])}</span></p>
</section>"""


def iso(x, y, z):
    return f"{320 + (x - y) * .866:.1f},{430 + (x + y) * .5 - z:.1f}"


def torre():
    """Prédio em perspectiva, um andar por grupo, para cada andar acender e abrir."""
    s = ""
    for k in range(11):
        z, a, h = k * 33, 92 - (k // 4) * 9, 25
        p = lambda *q: " ".join(iso(*x) for x in q)
        jan = "".join(f'<path class="j{" l" if (k * 7 + j * 5) % 4 else ""}" d="M{iso(-a + 10 + j * 2 * a / 6, a, z + 7)}L{iso(-a + 10 + (j + .62) * 2 * a / 6, a, z + 7)}L{iso(-a + 10 + (j + .62) * 2 * a / 6, a, z + 19)}L{iso(-a + 10 + j * 2 * a / 6, a, z + 19)}Z"/>'
                      f'<path class="j{" l" if (k * 5 + j * 3) % 3 else ""}" d="M{iso(a, a - 10 - j * 2 * a / 6, z + 7)}L{iso(a, a - 10 - (j + .62) * 2 * a / 6, z + 7)}L{iso(a, a - 10 - (j + .62) * 2 * a / 6, z + 19)}L{iso(a, a - 10 - j * 2 * a / 6, z + 19)}Z"/>' for j in range(6))
        s += (f'<g class="andar"><polygon class="e" points="{p((-a, a, z), (a, a, z), (a, a, z + h), (-a, a, z + h))}"/><polygon class="d" points="{p((a, a, z), (a, -a, z), (a, -a, z + h), (a, a, z + h))}"/>'
              f'<polygon class="c" points="{p((-a, a, z + h), (a, a, z + h), (a, -a, z + h), (-a, -a, z + h))}"/>{jan}</g>')
    return f'<svg viewBox="150 -20 340 560" aria-hidden="true">{s}</svg>'


def sistemas(l):
    t = T[l]
    ocup = {0: (1, 2, 4), 1: (0, 2, 3), 2: (1, 3), 3: (0, 1, 3, 4), 4: (0, 2)}
    agenda = '<div class="v-agenda" aria-hidden="true">' + "".join(f"<div><b>{e(d)}</b>" + "".join(f'<i{" class=x" if j in ocup[k] else ""}></i>' for j in range(5)) + "</div>" for k, d in enumerate(t["dias"])) + "</div>"
    media = '<div class="v-media" aria-hidden="true">' + "".join(f"<span>{e(x)}</span>" for x in t["media"]) + "</div>"
    onda = "M0 24H40L50 6L62 42L72 24H130L140 12L150 34L158 24H220L230 4L242 44L252 24H320"
    central = '<div class="v-central" aria-hidden="true">' + "".join(f'<p><b>{e(x)}</b><svg viewBox="0 0 320 48" preserveAspectRatio="none"><path d="{onda}" pathLength="1"/></svg><i></i></p>' for x in t["central"]) + "</div>"
    cenas = [agenda, media, central, f'<div class="v-torre">{torre()}</div>']
    paineis = "".join(f'<li class="s{k}"><div><h3>{e(n)}</h3><p>{e(d)}</p><p class="sit"><b>{e(t["sit"])}:</b> {e(s)}</p></div>{cenas[k]}</li>' for k, (n, d, s) in enumerate(t["sis"]))
    outros = "".join(f"<li><h3>{e(n)}</h3><p>{e(d)}</p><p><b>{e(t['sit'])}:</b> {e(s)}</p></li>" for n, d, s in t["sis_o"])
    return f"""<section class="sis" id="sistemas">
<div class="cab"><h2 class="abre">{e(t['sis_h'])}</h2><div><p>{e(t['sis_p'])}</p><p>{fora(EMPRESA, e(t['emp_a']), 'lig')}</p></div></div>
</section>
<ul class="pilha">{paineis}</ul>
<ul class="outros">{outros}</ul>"""


def dia(l):
    """144 conferências num dia, uma a cada 10 minutos."""
    t = T[l]
    return f"""<figure class="dia"><div aria-hidden="true">{"<i></i>" * 144}</div><p aria-hidden="true"><span>{t['n_h0']}</span><span>{t['n_h1']}</span><span>{t['n_h2']}</span></p><figcaption>{e(t['n_fig'])}</figcaption></figure>"""


def contato(l):
    t = T[l]
    redes = "".join(f'<li><a href="{u}" target="_blank" rel="noopener me" aria-label="{n}" title="{n}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{ICONES[n]}"/></svg></a></li>' for n, u in REDES)
    return f"""<section class="fim" id="contato">
<h2 class="abre">{e(t['fim_h'])}</h2>
<div><p>{e(t['fim_p'])}</p>
<p class="acoes">{fora(LI, e(t['b_li']), 'bt')}<a class="bt claro" href="mailto:{MAIL}">{MAIL}</a><button class="lig" type="button" data-copia="{MAIL}" data-ok="{e(t['copiado'])}" data-erro="{e(t['copia_f'])}" hidden>{e(t['copiar'])}</button></p>
<p class="ouve" role="status"></p>
<h3>{e(t['redes'])}</h3><ul class="redes">{redes}</ul></div>
</section>"""


def corrida(l):
    t = T[l]
    c = "<i></i>" * 85
    n = lambda x: x.replace(".", ",") if l == "pt" else x
    return f"""<div class="corrida" data-corre data-lendo="{e(t['parar'])}" data-novo="{e(t['de_novo'])}" data-fim="{e(t['corrida_fim'])}">
<div class="lado"><p class="rot">{e(t['antes'])}</p><p class="tempo"><b data-t="6.8">{n('6.8')}</b> {t['seg']}</p><div class="quadros" aria-hidden="true">{c}</div><p>{e(t['c85'])}</p></div>
<div class="lado"><p class="rot">{e(t['depois'])}</p><p class="tempo"><b data-t="0.1">{n('0.1')}</b> {t['seg']}</p><div class="quadros" aria-hidden="true">{c}</div><p>{e(t['c1'])}</p></div>
<p class="pe"><button class="bt amarelo" type="button" hidden>{e(t['correr'])}</button><span>{e(t['corrida_n'])}</span></p>
<p class="so-leitor" role="status"></p>
</div>"""


def inicio(l):
    t, r = T[l], "" if l == "pt" else "../"
    ficha = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in t["ficha"])
    abas, paineis = "", ""
    i18 = 0 if l == "pt" else 1
    for k, (n, rs, rep, arq, cod, faz) in enumerate(LING):
        idn = re.sub(r"\W", "", n.lower().replace("#", "sharp"))
        abas += f'<a href="#l-{idn}" id="a-{idn}">{e(n)}</a>'
        onde = "".join(f"<li>{fora(f'{GH}/{x}', x)}</li>" for x in rs)
        paineis += f"""<div class="prova" id="l-{idn}" aria-labelledby="a-{idn}"><h3>{e(n)}</h3><p>{e(faz[i18])}</p>
<pre tabindex="0"><code>{e(cod)}</code></pre>
<p class="arq">{fora(f'{GH}/{rep}/blob/main/{arq}', e(t['ver_arq']))}</p><div class="onde"><h4>{e(t['onde'])}</h4><ul>{onde}</ul></div></div>"""
    pr, dest = t["prod"], (3, 1, 8)
    prod = "".join(f"<li><h3>{e(pr[k][0])}</h3><p>{e(pr[k][1])}</p></li>" for k in dest)
    prod2 = "".join(f"<li><b>{e(a)}.</b> {e(b)}</li>" for k, (a, b) in enumerate(pr) if k not in dest)
    linhas = ""
    for p in sorted(PROJ, key=lambda x: -(x.get("feat") or 0)):
        v = p.get("video")
        if v:
            mid = f'<video controls muted playsinline loop preload="none" poster="{r}assets/video/{v}.webp" width="1280" height="720" aria-label="{e(p["name"])}: {e(t["video"])}"><source src="{r}assets/video/{v}.mp4" type="video/mp4"></video>'
        elif p.get("cover"):
            mid = f'<img src="{r}assets/covers/{p["cover"]}.webp" alt="" width="1100" height="550" loading="lazy">'
        else:
            mid = ""
        tec = ", ".join(p["tech"][:4]).replace("Índices", "Indexes" if l == "en" else "Índices").replace("IA", "AI" if l == "en" else "IA").replace("Automação", "Automation" if l == "en" else "Automação").replace("Reforma tributária", "Tax reform" if l == "en" else "Reforma tributária").replace("Observabilidade", "Observability" if l == "en" else "Observabilidade").replace("E-mail", "Email" if l == "en" else "E-mail").replace("Zero deps", "No dependencies" if l == "en" else "Sem dependências")
        linhas += f"""<details class="ferr" name="ferr" id="p-{p['id']}" data-nome="{e(p['name'])}"><summary><span class="nm">{e(p['name'])}</span><span class="oq">{e(loc(p['what'], l))}</span><span class="tc">{e(tec)}</span></summary>
<div class="dentro{'' if mid else ' sem'}">{f'<div class="midia">{mid}</div>' if mid else ''}<div class="hist"><p><b>{e(t['dor'])}</b> {e(loc(p['p'], l))}</p><p><b>{e(t['sol'])}</b> {e(loc(p['s'], l))}</p><p><b>{e(t['res'])}</b> {e(loc(p['r'], l))}</p><p><b>{e(t['quem'])}</b> {e(loc(p['who'], l))}</p><p>{fora(f"{GH}/{p['repo']}", e(t['abrir_gh']), 'bt')}</p></div></div></details>"""
    corpo = f"""<section class="capa" id="top">
<div class="riscos" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
<h1 aria-label="Gabriel Souza"><span aria-hidden="true">{letras('Gabriel')} {letras('Souza')}</span></h1>
<div class="retrato" data-retrato="capa"><img src="{r}assets/novo/gabriel.webp" srcset="{r}assets/novo/gabriel-560.webp 560w, {r}assets/novo/gabriel.webp 867w" sizes="(max-width:900px) 84vw, 40vw" width="867" height="1136" alt="{e(t['alt'])}" fetchpriority="high"></div>
<div class="frase"><p class="aberto">{e(t['aberto'])}</p><p class="diz">{e(t['frase'])}</p>
<p class="acoes"><a class="bt" href="{ARQ[l]['cv']}">{e(t['b_cv'])}</a>{fora(LI, e(t['b_li']), 'bt claro')}</p></div>
<button class="pausa" type="button" data-outro="{e(t['mexe2'])}" hidden>{e(t['mexe'])}</button>
</section>
<dl class="ficha">{ficha}<div><dt>{e(t['ficha_c'])}</dt><dd>{fora(LI, 'LinkedIn')}<br><a href="mailto:{MAIL}">{MAIL}</a></dd></div></dl>
{tecnologias(l)}
<section class="lgpd" id="lgpd"><h2 class="abre">{e(t['lg_h'])}</h2>
<ul class="prod">{''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t['lg'])}</ul>
<p>{fora(GH + '/GaviLGPD', e(t['lg_a']), 'lig')}</p></section>
<section class="caso" id="caso">
<div class="cab"><h2 class="abre">{e(t['caso_h'])}</h2><div><p>{e(t['caso_p'])}</p><p><a class="lig" href="{ARQ[l]['caso']}">{e(t['caso_a'])}</a></p></div></div>
{corrida(l)}
</section>
<section class="caso notas">
<div class="cab"><h2 class="abre">{e(t['n_h'])}</h2><div><p>{e(t['n_p'])}</p><p><a class="lig" href="{ARQ[l]['notas']}">{e(t['n_a'])}</a></p></div></div>
{dia(l)}
</section>
<section class="ling" id="linguagens">
<div class="cab"><h2 class="abre">{e(t['ling_h'])}</h2><p>{e(t['ling_p'])}</p></div>
<div class="mesa"><div class="abas">{abas}</div><div class="provas">{paineis}</div></div>
</section>
{sistemas(l)}
<section class="fechado" id="producao">
<h2 class="abre">{e(t['prod_h'])}</h2>
<p class="conta">{e(t['prod_p1'])} <button class="tarja" type="button" aria-label="{e(t['tarja'])}" data-falas="{e(json.dumps(t['tarja_r'], ensure_ascii=False))}"></button>{e(t['prod_p2'])} <span class="fala" role="status"></span></p>
<ul class="prod">{prod}</ul><ul class="resto">{prod2}</ul>
</section>
<section class="proj" id="projetos">
<div class="cab"><h2 class="abre">{e(t['proj_h'])}</h2><p>{e(t['proj_p'])}</p></div>
<div class="lista">{linhas}</div>
</section>
<section class="emp"><h2>{e(t['emp_h'])}</h2><div><p>{e(t['emp_p'])}</p><p>{fora(EMPRESA, e(t['emp_a']), 'bt amarelo')}</p></div></section>
{contato(l)}"""
    pagina(l, "inicio", corpo, t["titulo"], t["desc"])


def leque(l, n):
    """Desenho: painel à esquerda, banco à direita, n linhas de consulta entre eles."""
    t = T[l]
    linhas = ""
    for i in range(n):
        y = -60 + i * (520 / (n - 1)) if n > 1 else 200
        linhas += f'<path d="M150 200C250 {y:.1f} 390 {y:.1f} 490 200" pathLength="1" class="f"/>'
    q = "".join(f'<rect x="{34 + (i % 6) * 17}" y="{137 + (i // 6) * 17}" width="13" height="13"/>' for i in range(48))
    d = t["c_fig_a"] if n > 1 else t["c_fig_d"]
    return f"""<figure class="leque {'muitas' if n > 1 else 'uma'}"><svg viewBox="0 0 640 400" role="img" aria-label="{e(d)}">{linhas}
<g class="tela"><rect x="20" y="110" width="130" height="180" rx="6"/><g class="q">{q}</g><text x="85" y="320">{e(t['painel'])}</text></g>
<g class="bd"><path d="M490 130v140c0 14 29 24 65 24s65-10 65-24V130"/><ellipse cx="555" cy="130" rx="65" ry="24"/><path class="v" d="M490 178c0 14 29 24 65 24s65-10 65-24M490 226c0 14 29 24 65 24s65-10 65-24"/><text x="555" y="322">{e(t['banco'])}</text></g></svg><figcaption>{e(d)}</figcaption></figure>"""


def caso(l):
    t = T[l]
    a = """for (const loja of lojas) {
  const r = await db.query(
    `SELECT SUM(total) AS total
       FROM vendas
      WHERE loja_id = @id AND dia = @hoje`,
    { id: loja.id, hoje });
  painel.push(r);
}"""
    d = """SELECT loja_id,
       SUM(total) AS total
  FROM vendas
 WHERE dia = @hoje
 GROUP BY loja_id;"""
    if l == "en":
        for x, y in (("lojas", "stores"), ("loja_id", "store_id"), ("loja", "store"), ("vendas", "sales"), ("dia", "day"), ("hoje", "today"), ("painel", "dashboard")):
            a, d = re.sub(rf"\b{x}\b", y, a), re.sub(rf"\b{x}\b", y, d)
    fatos = "".join(f"<div><dt>{e(x)}</dt><dd>{e(y)}</dd></div>" for x, y in t["cf"])
    corpo = f"""<section class="c-capa"><h1 class="abre">{e(t['ch'])}</h1><p class="diz">{e(t['cl'])}</p><dl>{fatos}</dl></section>
<section class="c-dor"><h2 class="abre">{e(t['c_dor_h'])}</h2><div>{''.join(f'<p>{e(x)}</p>' for x in t['c_dor'])}</div></section>
<section class="c-fig">{leque(l, 85)}{leque(l, 1)}</section>
<section class="c-fiz"><h2 class="abre">{e(t['c_fiz_h'])}</h2><ol>{''.join(f'<li><h3>{e(x)}</h3><p>{e(y)}</p></li>' for x, y in t['c_fiz'])}</ol></section>
<section class="c-cod"><h2 class="abre">{e(t['c_cod_h'])}</h2><div class="duas"><figure><figcaption>{e(t['c_cod_a'])}</figcaption><pre tabindex="0"><code>{e(a)}</code></pre></figure><figure class="bom"><figcaption>{e(t['c_cod_d'])}</figcaption><pre tabindex="0"><code>{e(d)}</code></pre></figure></div><p class="nota">{e(t['c_cod_n'])}</p></section>
<section class="caso c-res"><h2 class="abre">{e(t['c_res_h'])}</h2><ul class="numeros">{''.join(f'<li><b>{e(x)}</b><span>{e(y)}</span></li>' for x, y in t['c_res'])}</ul>
{corrida(l)}</section>
<section class="c-ab"><h2>{e(t['c_ab_h'])}</h2><div><p>{e(t['c_ab'])}</p><p class="acoes">{fora(GH + '/GaviSQL', e(t['c_ab_a']), 'bt')}<a class="bt claro" href="{ARQ[l]['cv']}">{e(t['b_cv'])}</a></p></div></section>
{contato(l)}"""
    pagina(l, "caso", corpo, t["ct"], t["cd"])


def notas(l):
    t = T[l]
    fatos = "".join(f"<div><dt>{e(x)}</dt><dd>{e(y)}</dd></div>" for x, y in t["nf"])
    corpo = f"""<section class="c-capa"><h1 class="abre">{e(t['nh'])}</h1><p class="diz">{e(t['nl'])}</p><dl>{fatos}</dl></section>
<section class="c-dor"><h2 class="abre">{e(t['c_dor_h'])}</h2><div>{''.join(f'<p>{e(x)}</p>' for x in t['n_dor'])}</div></section>
<section class="c-dia">{dia(l)}</section>
<section class="c-fiz"><h2 class="abre">{e(t['c_fiz_h'])}</h2><ol>{''.join(f'<li><h3>{e(x)}</h3><p>{e(y)}</p></li>' for x, y in t['n_fiz'])}</ol></section>
<section class="c-fuso"><h2 class="abre">{e(t['n_erro_h'])}</h2><div><p>{e(t['n_erro'])}</p><dl><div><dt>{e(t['n_erro_a'])}</dt><dd>22:40 <small>{e(t['n_hoje'])}</small></dd></div><div class="ruim"><dt>{e(t['n_erro_b'])}</dt><dd>01:40 <small>{e(t['n_amanha'])}</small></dd></div></dl><p class="nota">{e(t['n_erro_n'])}</p></div></section>
<section class="caso c-res"><h2 class="abre">{e(t['c_res_h'])}</h2><ul class="numeros iguais">{''.join(f'<li><b>{e(x)}</b><span>{e(y)}</span></li>' for x, y in t['n_res'])}</ul></section>
<section class="c-ab"><h2>{e(t['n_ab_h'])}</h2><div><p>{e(t['n_ab'])}</p><p class="acoes">{fora(GH + '/GaviNota', e(t['n_ab_a']), 'bt')}<a class="bt claro" href="{ARQ[l]['cv']}">{e(t['b_cv'])}</a></p></div></section>
{contato(l)}"""
    pagina(l, "notas", corpo, t["nt"], t["nd"])


def lista(d):
    return f"<p>{e(d)}</p>" if isinstance(d, str) else '<ul class="dest">' + "".join(f"<li>{e(x)}</li>" for x in d) + "</ul>"


def curriculo(l):
    t = T[l]
    pdf = "" if PREVIA else f'<a class="bt" href="{t["v_arq"]}" download>{e(t["pdf"])}</a>'
    imp = "" if PREVIA else f'<button class="bt claro" type="button" data-imprime hidden>{e(t["imprimir"])}</button>'
    exp = "".join(f"<li><p class='q'>{e(a)}</p><div><h3>{e(b)}</h3><p class='o'>{e(c)}</p>{lista(d)}</div></li>" for a, b, c, d in t["v_exp"])
    corpo = f"""<div class="botoes"><p class="acoes">{pdf}{imp}</p></div>
<article class="folha">
<header><h1>Gabriel Souza</h1><p class="cargo">{e(t['v_cargo'])}</p>
<p class="cont"><a href="mailto:{MAIL}">{MAIL}</a><a href="{LI}">linkedin.com/in/gabrielvsouza</a><a href="{GH}">github.com/gavicode</a><a href="{SITE}{'' if l == 'pt' else 'en/'}">gavicode.github.io{'' if l == 'pt' else '/en'}</a><span>{e(t['v_tel'])}</span></p></header>
<p class="resumo">{e(t['v_res'])}</p>
<section><h2>{e(t['v_exp_h'])}</h2><ol class="exp">{exp}</ol></section>
<section><h2>{e(t['v_lg_h'])}</h2><ul class="dest">{''.join(f'<li>{e(x)}</li>' for x in t['v_lg'])}</ul></section>
<section><h2>{e(t['v_dest_h'])}</h2><p>{e(t['v_dest'][0])}</p></section>
<section><h2>{e(t['v_for_h'])}</h2><ol class="exp curta">{''.join(f"<li><p class='q'>{e(a)}</p><p>{e(b)}</p></li>" for a, b in t['v_for'])}</ol></section>
<section><h2>{e(t['v_hab_h'])}</h2><dl>{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in t['v_hab'])}</dl></section>
<section><h2>{e(t['v_out_h'])}</h2><ul class="dest">{''.join(f'<li>{e(x)}</li>' for x in t['v_out'])}</ul></section>
</article>"""
    pagina(l, "cv", corpo, t["vt"], t["vd"])


def comandos():
    """Dados do atalho Ctrl K, um arquivo por idioma."""
    for l in T:
        t = T[l]
        d = dict(titulo=t["cmd_t"], dica=t["cmd_p"], fechar=t["fechar"], lugares=[[n, ARQ[l]["inicio"] + "#" + i] for i, n in t["nav"]]
                 + [[t["v_lg_h"], ARQ[l]["inicio"] + "#lgpd"], [t["cv"], ARQ[l]["cv"]], [t["ch"], ARQ[l]["caso"]], [t["nh"], ARQ[l]["notas"]]]
                 + [[p["name"] + ": " + loc(p["what"], l), ARQ[l]["inicio"] + "#p-" + p["id"]] for p in PROJ]
                 + [[n, ARQ[l]["inicio"] + "#l-" + re.sub(r"\W", "", n.lower().replace("#", "sharp"))] for n, *_ in LING]
                 + [[n, u] for n, u in REDES])
        (SAIDA / "assets/novo").mkdir(parents=True, exist_ok=True)
        (SAIDA / f"assets/novo/comandos-{l}.js").write_text("window.COMANDOS=" + json.dumps(d, ensure_ascii=False) + ";\n", encoding="utf-8")


if PREVIA:
    SAIDA.mkdir(parents=True, exist_ok=True)
    for p in ("assets/novo", "assets/covers", "assets/video", "assets/favicon-32.png", "assets/apple-touch-icon.png", "privacidade/index.html", "termos/index.html"):
        o, d = RAIZ / p, SAIDA / p
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(o, d, dirs_exist_ok=True) if o.is_dir() else shutil.copy(o, d)
for l in T:
    inicio(l), caso(l), notas(l), curriculo(l)
comandos()
if not PREVIA:
    (SAIDA / "404.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{e(T['pt']['p404_h'])}</title>
<meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" type="image/svg+xml" href="/assets/novo/icone.svg">
<link rel="stylesheet" href="/assets/novo/site.css">
</head>
<body>
<main class="fim"><h1>{e(T['pt']['p404_h'])}. <span lang="en">{e(T['en']['p404_h'])}.</span></h1><p class="acoes"><a class="bt" href="/">{e(T['pt']['p404_a'])}</a><a class="bt claro" href="/en/" lang="en">{e(T['en']['p404_a'])}</a></p></main>
</body>
</html>
""", encoding="utf-8")
print("ok", SAIDA)
