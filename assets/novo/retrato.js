"use strict";
/* O retrato feito de código: a foto fica embaixo e, onde o ponteiro passa, aparece a versão em caracteres que não param de trocar. */
(() => {
  const raiz = document.documentElement;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const LETRAS = " .:-+<>/=*{}[]01#&%$@", COLS = 62;
  const VS = "attribute vec2 p;varying vec2 u;void main(){u=p*.5+.5;gl_Position=vec4(p,0.,1.);}";
  const FS = `precision highp float;varying vec2 u;uniform sampler2D foto,cel,gli,masc;uniform vec2 gr;uniform float t,n;
float h(vec2 v){return fract(sin(dot(v,vec2(127.1,311.7)))*43758.5453);}
void main(){vec2 q=u;float faixa=floor(u.y*30.);float salto=step(.965,h(vec2(faixa,floor(t*11.))));q.x+=salto*(h(vec2(faixa,floor(t*17.)))-.5)*.09;
float m=texture2D(masc,u).a;m+=(h(floor(u*gr))-.5)*.34*step(.02,m)*step(m,.98);
float a=smoothstep(.42,.5,m);if(a<=0.){gl_FragColor=vec4(0.);return;}
vec4 f=texture2D(foto,q);float al=f.a;vec3 c=f.rgb/max(al,.001);float l=dot(c,vec3(.3,.59,.11));
vec2 g=q*gr,id=floor(g);float s=texture2D(cel,(id+.5)/gr).r;float r=h(id);float troca=floor(t*(1.5+7.*r*r)+r*9.);
float k=clamp(pow(s,.7)*1.05+(h(id+troca)-.5)*.42,0.,.999);float i=floor(k*n);vec2 z=fract(g);
float v=texture2D(gli,vec2((i+z.x)/n,z.y)).a;
vec3 ti=vec3(.082,.075,.169),ro=vec3(.357,.169,.878),am=vec3(1.,.839,.039);
vec3 o=mix(ti,ro,smoothstep(.06,.95,l)*.85);vec3 lz=mix(am,vec3(1.),step(.93,h(id+troca+3.)));o=mix(o,lz,v*(.42+.58*smoothstep(.05,.5,s)));
o=mix(am,o,smoothstep(.42,.5,m));
gl_FragColor=vec4(o*al*a,al*a);}`;

  class Retrato {
    constructor(caixa) {
      this.caixa = caixa; this.porta = caixa.dataset.retrato === "porta"; this.img = caixa.querySelector("img");
      const c = this.c = document.createElement("canvas"); c.setAttribute("aria-hidden", "true");
      const gl = this.gl = c.getContext("webgl", { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: "low-power" });
      if (!gl) return;
      this.m = document.createElement("canvas"); this.m.width = 96; this.m.height = 126; this.x = this.m.getContext("2d");
      this.alvo = null; this.ult = null; this.corte = .5; this.quer = .5; this.vista = true; this.t0 = performance.now(); this.passa = 0;
      if (!this.arma()) return;
      caixa.append(c);
      c.addEventListener("webglcontextlost", (e) => { e.preventDefault(); this.fim = true; c.remove(); });
      const zona = this.porta ? caixa.parentElement : caixa.closest(".capa");
      zona.addEventListener("pointermove", (e) => {
        const b = c.getBoundingClientRect(), x = (e.clientX - b.left) / b.width, y = (e.clientY - b.top) / b.height;
        if (this.porta) { const l = zona.dataset.lado; this.quer = (l === "pt" ? .72 : l === "en" ? .26 : .5) + Math.max(-.1, Math.min(.1, (x - .5) * .12)); } else if (x > -.15 && x < 1.15 && y > -.15 && y < 1.1) { this.alvo = [x, y]; this.mexeu = performance.now(); }
      }, { passive: true });
      if ("IntersectionObserver" in window) new IntersectionObserver((es) => { this.vista = es[0].isIntersecting; this.anda(); }).observe(caixa);
      document.addEventListener("visibilitychange", () => this.anda());
      raiz.addEventListener("movimento", () => { if (raiz.classList.contains("quieto")) this.limpa(); this.anda(); });
      if (!this.porta) { this.x.fillRect(0, 0, 96, 126); this.abre = performance.now(); }
      this.anda();
    }
    tex(n, fonte, liso) {
      const gl = this.gl, t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE0 + n); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
      [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, liso], [gl.TEXTURE_MAG_FILTER, liso]].forEach(([a, b]) => gl.texParameteri(gl.TEXTURE_2D, a, b));
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, fonte);
    }
    arma() {
      const gl = this.gl, p = gl.createProgram();
      for (const [tipo, s] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const x = gl.createShader(tipo); gl.shaderSource(x, s); gl.compileShader(x); gl.attachShader(p, x); }
      gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) return false;
      gl.useProgram(p); this.u = (n) => gl.getUniformLocation(p, n);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      gl.enableVertexAttribArray(0); gl.bindAttribLocation(p, 0, "p"); const lp = gl.getAttribLocation(p, "p"); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
      const lin = Math.round(COLS * 1136 / 867 * .62);
      const c = document.createElement("canvas"); c.width = COLS; c.height = lin; const cx = c.getContext("2d");
      cx.fillStyle = "#000"; cx.fillRect(0, 0, COLS, lin); cx.imageSmoothingQuality = "high"; cx.drawImage(this.img, 0, 0, COLS, lin);
      const cw = 24, ch = 39, a = document.createElement("canvas"); a.width = cw * LETRAS.length; a.height = ch; const ax = a.getContext("2d");
      ax.font = "700 34px LegivelMono,monospace"; ax.textAlign = "center"; ax.textBaseline = "middle"; [...LETRAS].forEach((s, i) => ax.fillText(s, cw * (i + .5), ch / 2 + 1));
      try { this.tex(0, this.img, gl.LINEAR); this.tex(1, c, gl.NEAREST); this.tex(2, a, gl.LINEAR); this.tex(3, this.m, gl.LINEAR); } catch (e) { return false; }
      ["foto", "cel", "gli", "masc"].forEach((n, i) => gl.uniform1i(this.u(n), i));
      gl.uniform2f(this.u("gr"), COLS, lin); gl.uniform1f(this.u("n"), LETRAS.length); this.ut = this.u("t");
      return true;
    }
    limpa() { this.x.globalCompositeOperation = "source-over"; this.x.clearRect(0, 0, 96, 126); if (this.porta) { this.x.fillStyle = "#000"; this.x.fillRect(48, 0, 48, 126); } this.pinta(performance.now()); }
    ponto(x, y, r) { const g = this.x.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, "rgba(0,0,0,1)"); g.addColorStop(.55, "rgba(0,0,0,.85)"); g.addColorStop(1, "rgba(0,0,0,0)"); this.x.fillStyle = g; this.x.fillRect(x - r, y - r, 2 * r, 2 * r); }
    pinta(t) {
      const gl = this.gl, c = this.c, d = Math.min(devicePixelRatio || 1, 1.6), w = Math.min(900, Math.round(c.clientWidth * d)) || 1, h = Math.round(w * 1136 / 867);
      if (c.width !== w) { c.width = w; c.height = h; gl.viewport(0, 0, w, h); }
      gl.activeTexture(gl.TEXTURE3); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, this.m);
      gl.uniform1f(this.ut, ((t - this.t0) / 1000) % 600); gl.drawArrays(gl.TRIANGLES, 0, 3);
    }
    mascara(t) {
      const x = this.x;
      if (this.porta) {
        this.corte += (this.quer - this.corte) * .14; const k = this.corte * 96;
        x.globalCompositeOperation = "source-over"; x.clearRect(0, 0, 96, 126);
        const g = x.createLinearGradient(k - 5, 0, k + 5, 0); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "#000"); x.fillStyle = g; x.fillRect(0, 0, 96, 126); return;
      }
      x.globalCompositeOperation = "destination-out"; x.fillStyle = "rgba(0,0,0," + (t - this.abre < 1700 ? .012 : .05) + ")"; x.fillRect(0, 0, 96, 126);
      if (t - this.abre < 500) { x.globalCompositeOperation = "source-over"; x.fillStyle = "#000"; x.fillRect(0, 0, 96, 126); return; }
      let p = null;
      if (this.alvo && t - this.mexeu < 900) p = [this.alvo[0] * 96, this.alvo[1] * 126, 19];
      else if (t - this.abre > 3200) { const s = (t - this.abre) / 1000; p = [48 + 40 * Math.sin(s * .55 + .6), 88 + 26 * Math.sin(s * .83), 15]; }
      x.globalCompositeOperation = "source-over";
      if (p) { const u = this.ult || p, n = Math.min(12, 1 + Math.hypot(p[0] - u[0], p[1] - u[1]) / 5 | 0); if (n < 12) for (let i = 1; i <= n; i++) this.ponto(u[0] + (p[0] - u[0]) * i / n, u[1] + (p[1] - u[1]) * i / n, p[2]); this.ult = p; }
    }
    anda() {
      if (this.anda1 || this.fim) return;
      const passo = (t) => {
        if (this.fim || !this.vista || document.hidden || raiz.classList.contains("quieto")) { this.anda1 = 0; return; }
        this.anda1 = requestAnimationFrame(passo);
        if (t - this.passa < 30) return; this.passa = t;
        this.mascara(t); this.pinta(t);
      };
      this.anda1 = requestAnimationFrame(passo);
    }
    acaba() { this.fim = true; const x = this.gl && this.gl.getExtension("WEBGL_lose_context"); if (x) x.loseContext(); }
  }
  const letra = document.fonts ? document.fonts.load("700 34px LegivelMono").catch(() => 0) : 0;
  const liga = (caixa) => { const i = caixa.querySelector("img"); Promise.all([i.decode ? i.decode().catch(() => 0) : 0, letra]).then(() => { if (i.naturalWidth) caixa.retrato = new Retrato(caixa); }); };
  const capa = document.querySelector("[data-retrato=capa]"), porta = document.querySelector("[data-retrato=porta]");
  if (porta && raiz.classList.contains("pergunta")) { liga(porta); raiz.addEventListener("entrou", () => { if (porta.retrato) porta.retrato.acaba(); if (capa) liga(capa); }, { once: true }); }
  else if (capa) liga(capa);
})();
