# Site v6 (design ao estilo Aveno)

Páginas PT novas, servidas como HTML estático em `public/` (mesmas rewrites do v5, lista em `site-v5/paginas.json`).

```bash
python3 site-v6/fontes/gen.py   # gera site-v6/out/*.html (protótipo, abre-se no browser)
python3 site-v6/prod.py         # passa para public/ com CSS/JS/imagens em public/assets/v6/
```

- Fontes: `fontes/base.html` (página inicial), `fontes/pages_head.py` e `fontes/pages_sub.py` (restantes páginas),
  `fontes/extra.css` e `fontes/extra2.css`, `fontes/common.js`, `fontes/footer.html`, `fontes/logo/`.
- `fontes/vendor/medicao.js` é o `site.js` do v5: aviso de cookies, GA4, Clarity, Pixel da Meta e origem da visita.
- O formulário envia para `/api/lead` (campos `nome`, `empresa`, `email`, `telefone`, `servico`, `mensagem`, `origem`, armadilha `website`).
- Os botões "Agendar reunião" apontam para a página de marcações do Google Calendar (`BOOK` em `fontes/gen.py`).
- Continuam no v5: versão inglesa (`/en`), artigos do blog, casos (`/trabalhos/<slug>`), páginas legais e `/analise-gratuita`.
- Não correr `site-v5/gerador/atualizar_blog.py` sem rever: reescreve `public/blog/index.html`, que agora é do v6.
  Para um artigo novo, acrescentar a entrada em `ART` (`fontes/pages_sub.py`) e voltar a gerar.
