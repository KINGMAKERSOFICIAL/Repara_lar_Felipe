# Site ReparaLar Felipe

Página de vendas da **ReparaLar Marido de Aluguel 24h** (Brasília/DF).

- Encanador, eletricista e montador 24h
- WhatsApp: (61) 98488-2026
- Avaliações e fotos do perfil do Google

Página única (`index.html`) com CSS, JS e imagens embutidos. Para publicar, basta hospedar o arquivo (GitHub Pages, Netlify, Vercel ou a hospedagem do domínio reparalarbsb.com).

## Estrutura

- `index.html`: o site pronto, com tudo embutido. É o único arquivo necessário para publicar.
- `src/template.html`: o código-fonte editável (textos, layout, animações, formulário).
- `src/build.py`: junta o template com as imagens de `assets/` e gera o `index.html`. Rode `python3 src/build.py`.
- `assets/felipe-maia.jpg`: foto do Felipe (sem o texto de fundo).
- `assets/logo.jpg`: logo da ReparaLar.
- `assets/itens/`: maleta (fechada e aberta) e os 14 itens de material, sem fundo.
- `assets/compartilhar.jpg`: imagem de compartilhamento (1200x630) usada no WhatsApp e nas redes sociais. O modelo está em `src/compartilhar.html`.
- `assets/icone-512.png`, `assets/apple-touch-icon.png`, `assets/favicon-48.png`: ícones do site.

## SEO e compartilhamento

O título, a descrição, as tags Open Graph/Twitter e os dados estruturados usam o nome do perfil do Google, "Repara Lar- Marido de aluguel 24h". As imagens de compartilhamento são carregadas pelo endereço público do GitHub (`IMGBASE` em `src/build.py`). Quando o site estiver no domínio próprio, troque `IMGBASE` e rode o build de novo.
- `llms.txt`: resumo do negócio em texto simples para assistentes de IA (ChatGPT, Gemini, Claude, Perplexity).
- `robots.txt`: libera o Google, o Bing e os robôs das IAs para lerem o site.

Palavras-chave trabalhadas: "Repara Lar- Marido de aluguel 24h", "SOS faz tudo", "faz tudo em Brasília", "marido de aluguel 24h". As perguntas frequentes viram dados estruturados FAQPage automaticamente no build.
