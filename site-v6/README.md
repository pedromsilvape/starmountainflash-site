# Site v6 (design ao estilo Aveno)

Todo o site (PT e EN) é HTML estático em `public/`, gerado por Python. **Não se edita o HTML de `public/` à mão**:
muda-se a fonte em `site-v6/fontes/` e volta-se a gerar.

```bash
python3 site-v6/fontes/gen.py   # gera site-v6/out/*.html (abre-se no browser para ver)
python3 site-v6/prod.py         # passa para public/ (CSS/JS/imagens em public/assets/v6/, rotas, hreflang, 404)
```

## Onde está cada coisa (`site-v6/fontes/`)

| Ficheiro | O que tem |
|---|---|
| `gen.py` | Moldura de todas as páginas: barra de navegação, rodapé, `page()`, link de marcação `BOOK`, `LP_NAV`/`LP_FOOTER` das landing pages |
| `base.html` + `pages_head.py` | Página inicial |
| `pages_sub.py` | Páginas principais (métodos, trabalhos, sobre, contacto, ferramentas, blog e lista de artigos `ART`) |
| `pages_v5.py` | Artigos, casos (`/trabalhos/<caso>`), páginas legais, `/analise-gratuita` e 404, a partir do conteúdo em `fontes/v5/` |
| `pages_lp.py` | Landing page dos anúncios de automação (`/reuniao-gratuita`, sem menu, noindex) |
| `pages_en.py` + `en_map.py` | Versão inglesa (`/en`): páginas principais traduzidas com o dicionário `en_map.py`; artigos, casos e legais vêm de `fontes/v5/en/` |
| `extra.css`, `extra2.css`, `common.js` | Estilos e comportamento (o JS muda os textos para inglês quando `lang="en"`) |
| `vendor/medicao.js` | Aviso de cookies, GA4, Clarity, Pixel da Meta, origem da visita e envio da análise gratuita |
| `fontes/v5/` | Conteúdo das páginas antigas usado como fonte (não é publicado diretamente) |

`prod.py` também escreve `src/lib/pagina404.ts`, que o Next usa para a página 404 (PT e EN).

## Regras

- **Nada vai para `main` sem pré-visualização aprovada pelo Pedro.** Trabalhar num ramo, abrir PR e partilhar o link do Netlify (`deploy-preview-<n>--subtle-lamington-13117e.netlify.app`).
- Texto novo em português nas páginas principais precisa da tradução em `en_map.py` (correspondência exata do texto), senão fica em português em `/en`. `gen.py` imprime `EN por traduzir: N` e lista em `site-v6/out/falta-en.json`.
- Página nova: registar a rota em `ROTAS` (`prod.py`) ou `ROTAS_V5`, e acrescentar o caminho a `site-v5/paginas.json`.
- Sem preços no site (exceto os 2 artigos "quanto custa", que estão fora da listagem do blog). Sem travessões longos no texto.
- O formulário envia para `/api/lead` (campos `nome`, `empresa`, `email`, `telefone`, `servico`, `mensagem`, `origem`, armadilha `website`).
- Os botões "Agendar reunião" apontam para o Google Calendar (`BOOK` em `gen.py`).

## Artigo novo no blog

1. Escrever o artigo em markdown em `content/blog/<slug>.md` (e `content/blog/en/<slug>.md`), como os existentes.
2. Gerar o HTML v5 do artigo **numa pasta temporária**, nunca em `public/`: `site-v5/gerador/atualizar_blog.py` reescreve o índice do blog se correr sobre `public/`.
   Copiar o resultado para `site-v6/fontes/v5/blog/<slug>/` e `site-v6/fontes/v5/en/blog/<slug>/`.
3. Acrescentar a entrada em `ART` (`pages_sub.py`), o título em `en_map.py` e o caminho em `site-v5/paginas.json`.
4. Gerar (`gen.py` e `prod.py`), rever a pré-visualização e só depois publicar.
