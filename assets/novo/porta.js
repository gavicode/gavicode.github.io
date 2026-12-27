"use strict";
/* Roda antes da pintura: liga o modo com JavaScript, cobre a página que chega pela troca, leva endereço antigo ao lugar novo e decide se pergunta o idioma. */
(() => {
  const R = document.documentElement, L = location;
  R.classList.add("js");
  const guarda = (f) => { try { return f(); } catch (e) { return null; } };
  const nome = guarda(() => { const n = sessionStorage.getItem("troca"); sessionStorage.removeItem("troca"); return n; });
  if (nome) { R.classList.add("chega"); window.TROCA = nome; }
  const raiz = R.lang === "pt-BR" && /\/(index\.html)?$/.test(L.pathname) && !/\/(privacidade|termos)\//.test(L.pathname);
  const q = new URLSearchParams(L.search).get("lang");
  const velho = { "#sobre": "#top", "#atividade": "#projetos", "#stack": "#tecnologias" }[L.hash] || L.hash.replace(/^#p=/, "#p-").replace(/^#a=.*/, "#projetos");
  if (velho !== L.hash) history.replaceState(null, "", L.pathname + L.search + velho);
  if (q === "pt" || q === "en") guarda(() => localStorage.setItem("gv-lang", q));
  if (!raiz) return;
  const salvo = q === "pt" || q === "en" ? q : guarda(() => localStorage.getItem("gv-lang"));
  const robo = /bot|crawl|spider|preview|lighthouse/i.test(navigator.userAgent);
  const dentro = nome || (document.referrer && guarda(() => new URL(document.referrer).origin === L.origin && L.origin !== "null"));
  if (salvo === "en" && !robo && !dentro) L.replace("en/index.html" + velho);
  else if (!salvo && !robo && !dentro && !velho) R.classList.add("pergunta");
})();
