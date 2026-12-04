# Corte orgânico em boneco no Blender (lemarque0)

Fonte: https://www.youtube.com/watch?v=GxxQ8cgx5UM (18:47, gravado em 05/09/2026, Blender 5.1.2). Fala lida inteira em 12/11/2026; telas lidas nos trechos 1:48–2:28, 14:20–15:05, 15:25–16:08 e 17:50–18:12 (o vídeo só existe em 720p).

## Para que serve
Emenda que segue o contorno do corpo (o braço "entra" na manga), em vez do corte reto da máscara do Sculpt. Esconde a emenda e facilita pintar cada peça separada.

## Passo a passo (dito e visto)
1. Cursor 3D na junção. Shift A → Cubo, Tab, M → "No centro" (vira um vértice).
2. Modificador **Envelopar** (Shrinkwrap). Na tela: método "Pontos mais próximos", modo "Na superfície", deslocamento 0 mm, alvo = o boneco.
3. Snap em **Faces** com o ímã. Extrude com E em volta do membro até fechar; feche com Shift-clique nos dois pontas e F. Aplique o Envelopar.
4. Alt-clique seleciona o anel. E + S pra fora (afasta do modelo; conserte o ponto que vazar pra dentro). Pivô em "Ponto mediano".
5. **Limpeza obrigatória:** Alt N → recalcular normais pra fora, e M → fundir por distância. É a causa número 1 de o corte falhar.
6. Gire o objeto até a face de corte ficar pra baixo. Repita E + S pra dentro. Pra deixar a base reta: pivô "Elemento ativo", S Z 0.
7. **Subdivisão de superfície** nível 2, com corte em anel (loop cut) dos dois lados do anel inicial, pra o contorno não arredondar. Aplique.
8. Conector: E, S pro centro, mova pra baixo (vira um tubo), E + M "No centro" pra fechar. **Ponta do pino mais estreita**, pra entrar fácil.
9. **Solidificar** e aplique. Volte a rotação pra 0, 0, 0.
10. No boneco: **Booleana Diferença**, operando Objeto, solucionador **Exato**. Aplique e apague o cortador. Um "leve corte" visível na malha é sinal de que deu certo.
11. Tab, Alt A, passe o mouse na peça, L, P → Seleção. Separa as duas peças.

## Só na tela
- **Espessura do Solidificar = 0,01 mm** (o padrão). Ele testou 0,906 mm e voltou pra 0,01. Ou seja, o corte não deixa folga: o encaixe depende da ponta mais estreita e de lixa.
- Para encaixe fixo (o quadrado no pé que entra na bola) ele usa o add-on **Bool Tool** (Auto Boolean / Brush Boolean).

## Pra impressão (dele)
- Pense na orientação antes de cortar. Peça que vai de ponta-cabeça (corpo) fica com o corte **reto**, sem pino, pra apoiar na mesa e ter menos suporte. O pino fica na peça que imprime em pé.
- Bases retas = menos suporte.

## O que muda para a A1 (decisão nossa)
- Folga de 0,2 mm por lado: Solidificar com espessura 0,2 mm em vez dos 0,01 dele (vira a folga do corte inteiro).
- A limpeza do passo 5 e o solucionador Exato valem pra qualquer Booleana nossa por script.
