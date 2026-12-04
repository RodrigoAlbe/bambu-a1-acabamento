# Corte de figura pela máscara do Sculpt + pino de cubo (Alien Explorer)

Fonte: https://www.youtube.com/watch?v=RTQkTJbgqaU (21:46, publicado em 24/08/2025, Blender 4.3, mascote de gavião). Fala lida inteira e tela lida em 1080p nos comandos (4:48, 9:15, 9:35, 15:14, 18:15, 19:22, 19:55, 20:55) em 20/11/2026.

## Quando usar
Cortar figura de IA (Tripo ou STL baixado) em peças para imprimir: braço no ombro, tronco na cintura. É o caminho padrão da skill para cortar no Blender. Para emenda em luva (membro entrando na manga), use o Envelopar de `corte-organico-blender-2026-09.md`.

## Cortar (modo Sculpt)
1. Importe o STL (arrastar para a janela ou Arquivo → Importar → STL). Modo **Sculpt**.
2. Pincel **Draw Face Sets** (Shift Espaço, 4). Pinte a área da peça a separar até a linha de corte.
   - Cada traço novo cria outra cor, e cada cor vira outro corte. Para continuar a mesma cor, segure **Ctrl** e comece o traço **em cima da cor**. Ctrl começando no branco apaga.
   - **F** muda o tamanho do pincel: pequeno na junção, grande no resto.
   - Não deixe buraco sem pintar: vira corte a mais e malha aberta.
3. Borda lisa: pincel grande, segure **Shift** e passe por cima do contorno. A borda fica reta, e o corte sai liso.
4. **H** com o mouse sobre a cor esconde o resto. **Mask → Fill Mask**. **Shift H** mostra tudo de novo.
5. **Mask → Mask Slice to New Object**. Sai um objeto novo com a peça, e os dois buracos ficam fechados (na tela, a tampa do ombro aparece plana).
6. Repita para cada corte (ele cortou braço e cintura: 3 peças).

## Pino (modo Objeto)
7. Shift A → Malha → Cubo. Escala pelo círculo de fora (proporcional) até caber no centro da emenda; gire para seguir a linha da peça.
8. Ponta mais estreita: Tab, modo **Face**, selecione a face de cima, S para diminuir. O pino vira tronco de pirâmide e entra sem travar.
9. O pino tem que ficar todo dentro das duas peças. Se sair pela superfície, imprime errado.
10. Na peça que recebe o furo: **Adicionar Modificador → Gerar → Booleana**, **Diferença**, operando Objeto, conta-gotas no pino, solucionador **Exato**. Um modificador por pino. Aplique (seta → Aplicar): não tem volta.
11. Exporte cada peça: deixe visível só a peça, Arquivo → Exportar → STL. Ele exportou o braço junto com o pino, por isso o pino sai grudado no braço no fatiador.

## O que muda para a A1 (decisão nossa)
- **Folga de 0,2 mm por lado.** No vídeo, o furo é a cópia exata do pino: folga zero. Antes do passo 10, duplique o pino (Shift D, Esc), Tab, A, **Alt S** e engorde 0,2 mm, e use essa cópia como cortador. Confira a unidade no painel N: se a peça de 65 mm aparece como 0,065 m, 0,2 mm é 0.0002.
- **Grude o pino de verdade** na peça que leva o pino: Booleana **União**, Exato, com o pino original, em vez de exportar dois objetos sobrepostos.
- **Pino de pelo menos 5 mm de lado** e entrando pelo menos 5 mm em cada peça. Pino mais fino quebra no PLA (lingueta de 0,85 mm reprovada, `peca-funcional-espessura-minima`).
- Corpo único: depois de aplicar, confira se cada peça é um corpo só (memória `cad-conferir-corpo-unico`).
- A tampa do Mask Slice fecha o buraco seguindo a borda pintada: borda torta dá tampa torta. Se a peça vai apoiar na mesa pela emenda, planifique a tampa (Tab, selecione a tampa, S Z 0) antes do pino.
