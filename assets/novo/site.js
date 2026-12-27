"use strict";
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const parado = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const l = document.body.dataset.l, pt = l === "pt", base = pt ? "" : "../";
  const guarda = (f) => { try { return f(); } catch (e) { return null; } };
  $$("button[hidden]").forEach((b) => { b.hidden = parado && b.classList.contains("pausa"); });

  /* troca de página: tarjas cobrem, a próxima página descobre */
  const alturas = [9, 17, 11, 26, 12, 15, 10];
  function tarjas(nome) {
    const d = document.createElement("div");
    d.id = "troca"; d.setAttribute("aria-hidden", "true");
    let y = 0;
    alturas.forEach((h, k) => { const i = document.createElement("i"); i.style.top = y - .2 + "%"; i.style.height = h + .4 + "%"; i.style.setProperty("--n", (k * 3) % 7); d.append(i); y += h; });
    const b = document.createElement("b"); b.textContent = nome; d.append(b);
    document.body.append(d);
    return d;
  }
  const raiz = document.documentElement;
  if (raiz.classList.contains("chega")) {
    if (parado) raiz.classList.remove("chega");
    else {
      const d = tarjas(window.TROCA);
      $$("i,b", d).forEach((x) => { x.style.transition = "none"; });
      d.classList.add("cobre"); d.getBoundingClientRect();
      raiz.classList.remove("chega");
      requestAnimationFrame(() => requestAnimationFrame(() => {
        $$("i,b", d).forEach((x) => { x.style.transition = ""; });
        d.classList.remove("cobre"); d.classList.add("descobre");
        setTimeout(() => d.remove(), 900);
      }));
    }
  }
  /* pergunta do idioma: tarjas cobrem a pergunta e descobrem a página */
  const porta = $(".porta"), resto = $$("body > :not(.porta):not(script)");
  function entra() {
    const some = () => { raiz.classList.remove("pergunta"); resto.forEach((x) => { x.inert = false; }); porta.remove(); raiz.dispatchEvent(new Event("entrou")); $("#conteudo").focus({ preventScroll: true }); scrollTo(0, 0); nome3d(); };
    if (parado) { some(); return; }
    const d = tarjas(pt ? "Oi!" : "Hi!"); d.getBoundingClientRect(); d.classList.add("cobre");
    setTimeout(() => { some(); d.classList.remove("cobre"); d.classList.add("descobre"); setTimeout(() => d.remove(), 900); }, 620);
  }
  if (raiz.classList.contains("pergunta") && porta) {
    resto.forEach((x) => { x.inert = true; }); porta.tabIndex = -1; porta.focus({ preventScroll: true });
    porta.addEventListener("pointerover", (e) => { const a = e.target.closest("a"); if (a) porta.dataset.lado = a.dataset.idioma; });
    porta.addEventListener("focusin", (e) => { if (e.target.dataset.idioma) porta.dataset.lado = e.target.dataset.idioma; });
    porta.addEventListener("keydown", (e) => { const k = { ArrowLeft: 0, ArrowUp: 0, ArrowRight: 1, ArrowDown: 1 }[e.key]; if (k !== undefined) { e.preventDefault(); $$("a", porta)[k].focus(); } });
  } else if (porta) porta.remove();
  addEventListener("pageshow", (e) => { if (e.persisted) { const t = $("#troca"); if (t) t.remove(); raiz.classList.remove("chega"); } });
  let indo = false;
  function vai(url, nome) {
    if (indo) return;
    if (parado) { location.href = url; return; }
    indo = true;
    guarda(() => sessionStorage.setItem("troca", nome));
    const d = tarjas(nome); d.getBoundingClientRect(); d.classList.add("cobre");
    setTimeout(() => { location.href = url; indo = false; }, 600);
  }
  document.addEventListener("click", (e) => {
    const a = e.target.closest && e.target.closest("a[href]");
    if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target || a.hasAttribute("download")) return;
    const cru = a.getAttribute("href");
    if (a.dataset.idioma) guarda(() => localStorage.setItem("gv-lang", a.dataset.idioma));
    if ("fica" in a.dataset) { e.preventDefault(); entra(a.textContent.trim()); return; }
    if (/^(#|https?:|mailto:)/.test(cru)) return;
    const u = new URL(a.href, location.href);
    const limpo = (p) => p.replace(/index\.html$/, "");
    if (limpo(u.pathname) === limpo(location.pathname) && u.hash) { e.preventDefault(); if (location.hash === u.hash) abre(); else location.hash = u.hash; return; }
    e.preventDefault();
    if (["/privacidade/", "/termos/"].some((x) => u.pathname.includes(x))) { location.href = a.href; return; }
    vai(a.href, (a.dataset.n || a.textContent).trim().slice(0, 40));
  });

  /* títulos cobertos até entrarem na tela */
  if (!parado && "IntersectionObserver" in window) {
    const olho = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.remove("coberto"); e.target.classList.add("ve"); olho.unobserve(e.target); } }), { rootMargin: "0px 0px -12% 0px" });
    $$(".abre").forEach((h) => { const s = document.createElement("span"); s.append(...h.childNodes); h.append(s); h.classList.add("coberto"); olho.observe(h); });
    $$(".leque").forEach((f) => { $$(".f", f).forEach((p, i) => p.style.setProperty("--i", i)); olho.observe(f); });
  }

  /* letras que trocam de informação */
  const SIMB = "#@01<>/*_{}[]$%&+=";
  const sorteia = () => SIMB[Math.random() * SIMB.length | 0], quieto = () => raiz.classList.contains("quieto");
  function gira(i, vezes, espera, ritmo) {
    if (i.on) return; i.on = true;
    const c = i.dataset.c; let k = 0;
    setTimeout(function passo() {
      if (k++ < vezes) { i.textContent = sorteia(); i.classList.add("vibra"); setTimeout(passo, ritmo || 75); }
      else { i.textContent = c; i.classList.remove("vibra"); i.on = false; }
    }, espera);
  }
  let vivo = false;
  function nome3d() {
    const L = $$(".capa h1 i"); if (!L.length || parado || vivo || raiz.classList.contains("pergunta")) return;
    vivo = true;
    const comeca = () => {
      L.forEach((i) => { i.dataset.c = i.textContent; });
      const larg = L.map((i) => i.getBoundingClientRect().width / parseFloat(getComputedStyle(i).fontSize));
      L.forEach((i, k) => { i.style.width = larg[k].toFixed(4) + "em"; });
      L.forEach((i, k) => gira(i, 4 + (k >> 2), 70 * k, 170));
      let volta = 0;
      setInterval(() => {
        if (quieto() || document.hidden || scrollY > innerHeight) return;
        volta++;
        if (volta % 7 === 0) L.forEach((i, k) => gira(i, 3, 60 * k, 170));
        else { gira(L[Math.random() * L.length | 0], 6, 0); if (volta % 2) gira(L[Math.random() * L.length | 0], 5, 160); }
      }, 850);
      L.forEach((i) => i.addEventListener("pointerenter", () => { if (!quieto()) gira(i, 8, 0); }));
    };
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(comeca);
  }
  nome3d();
  function embaralha(el) {
    if (parado || quieto() || el.on || el.children.length) return; el.on = true;
    const t = el.dataset.n = el.dataset.n || el.textContent, w = el.getBoundingClientRect().width; let k = 0;
    if (getComputedStyle(el).display !== "inline") el.style.width = w + "px"; el.style.whiteSpace = "nowrap";
    (function passo() {
      const n = k++ * t.length / 7;
      if (n >= t.length) { el.textContent = t; el.style.width = el.style.whiteSpace = ""; el.on = false; return; }
      el.textContent = [...t].map((c, i) => i < n || c === " " ? c : sorteia()).join(""); setTimeout(passo, 40);
    })();
  }
  if (matchMedia("(hover:hover)").matches) $$(".topo nav a, .muro button").forEach((a) => a.addEventListener("pointerenter", () => embaralha(a)));

  /* parar o movimento da página */
  $$(".pausa").forEach((b) => b.addEventListener("click", () => { const q = raiz.classList.toggle("quieto"); if (q && $(".capa")) $(".capa").removeAttribute("style"); const o = b.dataset.outro; b.dataset.outro = b.textContent; b.textContent = o; raiz.dispatchEvent(new Event("movimento")); return q; }));

  /* onde usei cada tecnologia */
  const usei = $(".onde-usei");
  if (usei) {
    const B = $$(".muro button");
    const diz = (b) => { if (b.classList.contains("sel")) return; B.forEach((x) => x.classList.toggle("sel", x === b)); $("b", usei).textContent = (b.dataset.n || b.textContent) + "."; $("span", usei).textContent = b.dataset.onde; };
    B.forEach((b) => { b.dataset.n = b.textContent; b.setAttribute("aria-description", b.dataset.onde); if (b.textContent === "Docker") diz(b); ["pointerenter", "focus", "click"].forEach((ev) => b.addEventListener(ev, () => diz(b))); });
  }

  /* cenas dos sistemas só andam quando estão na tela */
  if ("IntersectionObserver" in window) {
    const c = new IntersectionObserver((es) => es.forEach((e) => { e.target.classList.toggle("ve", e.isIntersecting); if (e.isIntersecting) e.target.classList.add("viu"); }), { threshold: .3 });
    $$(".v-agenda i.x, .v-central p, .andar, .dia i").forEach((x) => x.style.setProperty("--k", [...x.closest("li, .dia").querySelectorAll(x.matches(".x") ? ".x" : x.matches(".andar") ? ".andar" : x.matches("p") ? ".v-central p" : "i")].indexOf(x)));
    $$(".pilha > li, .dia").forEach((x) => { if (!parado) x.classList.add("cena"); c.observe(x); });
  }

  /* a demonstração aparece ao passar o mouse na ferramenta */
  if (matchMedia("(hover:hover) and (pointer:fine)").matches && !parado && innerWidth > 1000) {
    let v = null, qual = null;
    $$(".ferr").forEach((d) => {
      const s = $("summary", d), de = $(".midia video source", d); if (!de) return;
      s.addEventListener("pointerenter", () => {
        if (d.open || quieto()) return;
        if (!v) { v = document.createElement("video"); v.className = "espia"; v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute("aria-hidden", "true"); v.tabIndex = -1; document.body.append(v); }
        qual = d; v.poster = $(".midia video", d).poster; v.src = de.src; v.classList.add("on"); const p = v.play(); if (p) p.catch(() => {});
      });
      s.addEventListener("pointermove", (e) => { if (v && qual === d) { v.style.left = Math.min(innerWidth - 440, e.clientX + 28) + "px"; v.style.top = Math.max(76, Math.min(innerHeight - 250, e.clientY - 120)) + "px"; } });
      const sai = () => { if (v && qual === d) { v.classList.remove("on"); v.pause(); qual = null; } };
      s.addEventListener("pointerleave", sai); s.addEventListener("click", sai);
    });
  }

  /* o retrato acompanha o ponteiro, de leve */
  const capa = $(".capa");
  if (capa && !parado && matchMedia("(hover:hover) and (pointer:fine)").matches) {
    let q = 0;
    capa.addEventListener("pointermove", (e) => { if (q || quieto()) return; q = requestAnimationFrame(() => { q = 0; capa.style.setProperty("--x", (e.clientX / innerWidth * 2 - 1).toFixed(3)); capa.style.setProperty("--y", (e.clientY / innerHeight * 2 - 1).toFixed(3)); }); });
  }

  /* os dois painéis, com os tempos do caso real */
  $$("[data-corre]").forEach((c) => {
    const b = $("button", c), lados = $$(".lado", c), fim = $("[role=status]", c);
    const f = (n) => { const s = n.toFixed(1); return pt ? s.replace(".", ",") : s; };
    let on = false, para = false;
    function corre() {
      if (on) { para = true; return; } on = true; para = false;
      b.textContent = c.dataset.lendo; fim.textContent = "";
      const L = lados.map((x) => { const t = $("[data-t]", x), q = $$("i", x); q.forEach((i) => i.classList.add("vazio")); return { t, q, s: +t.dataset.t, k: 0 }; });
      const t0 = performance.now();
      (function passo(t) {
        const s = para ? 99 : Math.max(0, (t - t0) / 1000); let falta = false;
        L.forEach((x, n) => {
          x.t.textContent = f(Math.min(s, x.s));
          const ate = s >= x.s ? 85 : n ? 0 : Math.floor(s / x.s * 85);
          while (x.k < ate) x.q[x.k++].classList.remove("vazio");
          if (s < x.s) falta = true;
        });
        if (falta) requestAnimationFrame(passo);
        else { on = false; b.textContent = c.dataset.novo; fim.textContent = c.dataset.fim; }
      })(t0);
    }
    b.addEventListener("click", corre);
    if (!parado && "IntersectionObserver" in window) {
      const o = new IntersectionObserver((es) => { if (es[0].isIntersecting) { o.disconnect(); corre(); } }, { threshold: .55 });
      o.observe($(".quadros", c));
    }
  });

  /* linguagens em abas */
  const abas = $$(".abas a"), provas = $$(".prova");
  if (abas.length) {
    $(".abas").setAttribute("role", "tablist");
    const mostra = (k, foco) => abas.forEach((a, i) => {
      a.setAttribute("aria-selected", i === k); a.tabIndex = i === k ? 0 : -1; provas[i].hidden = i !== k;
      if (i === k && foco) a.focus();
    });
    abas.forEach((a, i) => {
      a.setAttribute("role", "tab"); a.setAttribute("aria-controls", provas[i].id); provas[i].setAttribute("role", "tabpanel");
      a.addEventListener("click", (e) => { e.preventDefault(); mostra(i); });
      a.addEventListener("keydown", (e) => {
        const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (d) { e.preventDefault(); mostra((i + d + abas.length) % abas.length, true); }
        if (e.key === " ") { e.preventDefault(); mostra(i); }
      });
    });
    window.MOSTRA = (id) => { const i = provas.findIndex((p) => p.id === id); if (i >= 0) { mostra(i); $("#linguagens .mesa").scrollIntoView(); } };
    mostra(0);
  }

  /* endereço com ferramenta ou linguagem abre o lugar certo */
  function abre() {
    const id = guarda(() => decodeURIComponent(location.hash.slice(1))) || "";
    if (/^l-/.test(id) && window.MOSTRA) window.MOSTRA(id);
    const d = /^p-/.test(id) && document.getElementById(id);
    if (d && d.tagName === "DETAILS") { d.open = true; d.scrollIntoView(); }
  }
  addEventListener("hashchange", abre); abre();
  $$(".ferr").forEach((d) => d.addEventListener("toggle", () => {
    const v = $("video", d); if (!v) return;
    if (d.open && !parado) { const p = v.play(); if (p) p.catch(() => {}); } else v.pause();
  }));

  /* a tarja que não sai */
  const tj = $(".tarja");
  if (tj) {
    const falas = JSON.parse(tj.dataset.falas), diz = $(".fala"); let n = 0;
    tj.addEventListener("click", () => { diz.textContent = falas[n++ % falas.length]; tj.classList.remove("puxa"); tj.getBoundingClientRect(); tj.classList.add("puxa"); });
  }

  /* copiar e imprimir */
  $$("[data-copia]").forEach((b) => b.addEventListener("click", async () => {
    const o = $(".ouve", b.closest("section"));
    try { await navigator.clipboard.writeText(b.dataset.copia); o.textContent = b.dataset.ok; } catch (e) { o.textContent = b.dataset.erro + " " + b.dataset.copia; }
  }));
  $$("[data-imprime]").forEach((b) => b.addEventListener("click", () => print()));

  /* Ctrl K: terminal e atalho num lugar só */
  let cx, C;
  const sem = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  function falas(v) {
    const [c, ...r] = sem(v).trim().split(/\s+/);
    const D = {
      whoami: "Gabriel Souza (@GaviCode)\n" + $("meta[name=description]").content,
      help: pt ? "Digite o nome de um projeto, uma linguagem ou um lugar.\nTambém valem: whoami, ls, lang en" : "Type the name of a project, a language or a place.\nThese work too: whoami, ls, lang pt",
      ls: C.lugares.filter((x) => /#p-/.test(x[1])).map((x) => x[0].split(":")[0]).join("  "),
    };
    D.ajuda = D.help; D.projetos = D.projects = D.ls;
    if (c === "lang" && ["pt", "en"].includes(r[0]) && r[0] !== l) { guarda(() => localStorage.setItem("gv-lang", r[0])); vai(document.body.dataset.irmao, $(".idioma").textContent); return " "; }
    return D[c];
  }
  function lista() {
    const v = sem($("input", cx).value.trim()).replace(/^(abrir|open|cd|cat)\s+/, ""), u = $("ul", cx), r = $(".resp", cx);
    const f = v && falas(v); r.hidden = !f; r.textContent = f || "";
    u.replaceChildren(...C.lugares.filter((x) => !v || sem(x[0]).includes(v)).slice(0, f ? 0 : 40).map((x, i) => {
      const li = document.createElement("li"), a = document.createElement("a");
      a.textContent = x[0]; a.href = x[1]; a.id = "op-" + i; a.tabIndex = -1; li.setAttribute("role", "presentation"); a.setAttribute("role", "option"); a.setAttribute("aria-selected", !i); if (/^http/.test(x[1])) { a.target = "_blank"; a.rel = "noopener"; }
      if (!i) li.className = "sel"; li.append(a); return li;
    }));
    marca();
  }
  function marca() {
    const s = $("li.sel a", cx), i = $("input", cx);
    $$("li a", cx).forEach((a) => a.setAttribute("aria-selected", a === s));
    if (s) i.setAttribute("aria-activedescendant", s.id); else i.removeAttribute("aria-activedescendant");
  }
  function monta() {
    cx = document.createElement("dialog");
    cx.innerHTML = '<form><label for="cmd"></label><input id="cmd" autocomplete="off" spellcheck="false"><button type="button"></button></form><p class="resp" role="status" hidden></p><ul id="ops" role="listbox"></ul>';
    Object.entries({ role: "combobox", "aria-expanded": "true", "aria-controls": "ops", "aria-autocomplete": "list" }).forEach(([k, v]) => $("input", cx).setAttribute(k, v)); $("ul", cx).setAttribute("aria-label", C.titulo);
    $("label", cx).textContent = C.titulo; $("input", cx).placeholder = C.dica; $("button", cx).textContent = C.fechar;
    document.body.append(cx);
    $("button", cx).onclick = () => cx.close();
    cx.addEventListener("click", (e) => { if (e.target === cx || e.target.closest("li a")) cx.close(); });
    $("input", cx).addEventListener("input", lista);
    $("input", cx).addEventListener("keydown", (e) => {
      const d = { ArrowDown: 1, ArrowUp: -1 }[e.key]; if (!d) return;
      e.preventDefault(); const L = $$("li", cx); if (!L.length) return; const k = L.findIndex((x) => x.classList.contains("sel"));
      L[k].classList.remove("sel"); const n = L[(k + d + L.length) % L.length]; n.classList.add("sel"); marca(); n.scrollIntoView({ block: "nearest" });
    });
    $("form", cx).addEventListener("submit", (e) => { e.preventDefault(); const a = $("li.sel a", cx); if (a) a.click(); });
  }
  function abreCmd() {
    const vai2 = () => { if (!cx) monta(); if (!cx.open) { $("input", cx).value = ""; lista(); cx.showModal(); (matchMedia("(pointer:coarse)").matches ? $("button", cx) : $("input", cx)).focus(); } };
    if (C) return vai2();
    const s = document.createElement("script"); s.src = base + "assets/novo/comandos-" + l + ".js";
    s.onload = () => { C = window.COMANDOS; vai2(); }; document.head.append(s);
  }
  $$("[data-cmd]").forEach((b) => b.addEventListener("click", abreCmd));
  addEventListener("keydown", (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k" && !raiz.classList.contains("pergunta")) { e.preventDefault(); abreCmd(); } });
})();
