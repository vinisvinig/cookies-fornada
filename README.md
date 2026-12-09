# Fornada • cookies

Site conceito de uma loja de cookies fictícia em Porto Alegre. A abertura é a palavra FORNADA gigante: onde o mouse passa, abre uma poça de chocolate com gotas escorrendo e as letras viram massa assada por dentro. No rodapé, o mesmo efeito revela uma fornada de cookies atrás da palavra QUENTINHO. Sem mouse (celular ou tela parada), um cursor automático faz o efeito sozinho.

Tudo em código puro (HTML, CSS e JavaScript com canvas). Sem WordPress, sem plugin, sem biblioteca, sem fotos: os cookies são desenhados em código.

**Ver online:** https://vinisvinig.github.io/cookies-fornada/

![Abertura no desktop](previews/hero-desktop.png)

## O que tem no site

- **Abertura com hover que assa as letras** (metaballs em canvas, com gotas que escorrem).
- **Sabores em carrossel:** cada cookie com sua cor de fundo, etiquetas que entram uma a uma e detalhe que nasce do cookie clicado.
- **Monte sua caixa:** escolha o tamanho (4, 6 ou 12), os sabores voam pra dentro da caixa e o pedido termina com confete.
- **Avaliações, horários e aviso de fornada** por WhatsApp.

## Princípios de animação aplicados

• números que rolam (sacola e total) • entrada escalonada • erro que treme (telefone inválido) • detalhe que cresce a partir do cookie • botão que vira loading e depois check • carrossel com scroll snap • seletor que estica e amassa • efeito elástico no fim do carrossel • mostrar o trabalho enquanto espera • esqueleto antes das avaliações • destaque da caixa mais pedida • cookie que voa até a sacola • final com confete • puxar pra baixo pra fechar • animações que podem ser interrompidas no meio

Respeita `prefers-reduced-motion`.

![Sabores](previews/sabores-desktop.png)
![Monte sua caixa](previews/caixa-desktop.png)
![Rodapé](previews/rodape-desktop.png)

## Como editar

- `index.html` é o site pronto, num arquivo só (fontes embutidas).
- O código editável está em `fonte/src/index.src.html`.
- Para gerar o `index.html` de novo: `python3 fonte/src/build.py .` na raiz.

Marca, endereço, preços e avaliações são fictícios.
