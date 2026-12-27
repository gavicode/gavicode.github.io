# gavicode.github.io

Portfólio de Gabriel Souza (@GaviCode), em português e inglês: [gavicode.github.io](https://gavicode.github.io)

Portfolio of Gabriel Souza (@GaviCode), in Portuguese and English: [gavicode.github.io/en](https://gavicode.github.io/en/)

![Gabriel Souza](assets/novo/capa-pt.png)

## O que tem aqui

- `index.html` e `en/index.html`: pergunta do idioma, apresentação, tecnologias com o lugar onde foram usadas, dois casos, código para conferir, sistemas da GaviCode e 14 ferramentas abertas.
- `caso-painel.html`: como 85 consultas ao SQL Server viraram uma, de 6,8 para 0,1 segundo.
- `caso-notas.html`: como a entrada de mais de 40 mil notas por mês deixou de depender de varredura manual.
- `curriculo.html`: currículo em uma página, com versão em PDF.
- `Ctrl K` abre a busca por comandos em qualquer página.

HTML, CSS e JavaScript puros, sem framework, sem rastreador e sem arquivo de outro site. Funciona sem JavaScript e respeita quem prefere menos movimento.

## Mexer no site

Os textos ficam em `tools/textos.py` e `tools/textos_mais.py`, e as ferramentas em `data.js`.

```bash
python tools/montar.py                      # monta as páginas
python -m unittest discover -s tests        # confere links, idiomas e regras
python tests/navegador.py saida             # abre num Chromium, confere e fotografa (precisa do playwright)
```

Letra: Atkinson Hyperlegible Next, licença OFL (`assets/novo/LICENCA-LETRA.txt`). Código sob [licença MIT](LICENSE).
