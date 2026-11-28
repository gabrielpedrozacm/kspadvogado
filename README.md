# Kilian de Sousa Pinget · Advogado / Avocat / Lawyer

Site estático (HTML + CSS + JS puro, sem dependências) em três línguas:

| Língua | Caminho |
|---|---|
| Português | `index.html` |
| Français | `fr/index.html` |
| English | `en/index.html` |

Política de Privacidade: `privacidade.html`, `fr/confidentialite.html`, `en/privacy.html` (textos em `privacy_content.py`; rever se o site ganhar formulário, mapa ou estatísticas).

O seletor PT · FR · EN fica no topo e no rodapé de cada página.

## Editar textos

Todos os textos estão em `build.py` (dicionário `CONTENT`, uma entrada por língua).
Depois de editar, gere de novo as três páginas:

```bash
python3 build.py
```

Contactos (telefone, email, morada) ficam no topo de `build.py`.

## Visual

Paleta e conteúdo vêm do site original no onepage.io (página PT, a versão revista):
verde-escuro `#13221D`, verde `#264139`, cinza-verde `#EAEFEC`, branco; fonte Rethink Sans.
Logótipo e foto em `assets/` (extraídos do onepage).

## Publicar

Publicado com GitHub Pages (branch `main`, pasta raiz) no domínio `kspadvogado.pt` (ficheiro `CNAME`).
Cada push para `main` atualiza o site em 1 a 2 minutos.
