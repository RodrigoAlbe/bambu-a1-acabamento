# Tripo para mascote em partes (3D Rocket)

Fonte: https://www.youtube.com/watch?v=yWqdERiCMLE (28:46). Fala lida inteira em 12/11/2026. Telas lidas em 1080p nos trechos 4:15–5:55, 7:05–8:45, 11:55–12:50, 17:05–18:45 e 20:55–23:45. O resto do vídeo não foi visto quadro a quadro.

## Fluxo dele
1. **Imagem antes, no ChatGPT** (ou Nano Banana Pro no Google Flow, de graça). Gerar direto na Tripo "não fica bem". No prompt ele pede:
   - fundo branco, alta resolução, sem nome e sem número;
   - sola da chuteira lisa e ponta nivelada com o chão;
   - cabelo com pouco detalhe;
   - boca fechada;
   - **cortes retos** entre braço e ombro, perna e calção, camisa e calção, pra facilitar separar.
2. **Tripo, Workspace → Generate → Model**, com conta paga.
   - Na tela: modelo **H3.1 Best Quality**, HD Model, Ultra Mesh Quality e AI Complete ligados, textura desligada (30 créditos; com textura, 50).
   - Topologia **Triangle com 2.000.000** de polígonos. Quad trava em 50.000 e custa 35. O modelo saiu com 1.964.811 faces.
3. **Generate in Parts** (6–15 partes no "Balanced") ou **Segment → Smart Segment** "Detailed" (saiu com 21 partes).
   - Junte o que deve ser uma peça só: Ctrl/Cmd + clique e Merge (juba, orelhas com o rosto, mangas com a camisa).
   - Deixe separado o que é de outra cor (nariz, olho).
   - **Save antes de exportar.**
4. **Fill Parts** (Complete Mode, beta): Quick Cap ou AI Completion, depois "Part Completion". Sem isso, cada peça sai oca e furada. Ele diz que nenhum dos dois está bom ainda, mas que já funciona. Na tela, o Quick Cap aparece marcado.
5. Exporte em **3MF** (ou STL 4K). No Bambu Studio ele aceita multipart, escala pra 250 mm e pinta cada peça com uma cor.

## Encaixe
- **No Bambu (tela):** corte planar com conector **Dowel**, sextavado, profundidade 3,00 mm, tamanho 2,50 mm e as duas tolerâncias em 0,10 mm. Ele mesmo diz que esses cortes "não se encaixam muito bem".
- **No Blender, com o plugin pago dele (3D Rocket):** pino de raio 2,50 e profundidade 10,00, **folga 0,20**, "conservar pino" e "aplicar furo/fêmea" nos dois lados. O pino é impresso separado.
- O Bambu acusou **4 arestas não-manifold** no modelo de 2.092.816 triângulos. Saem também pedacinhos soltos ("esfarelado"): apague depois do Split.

## Leitura pra nós (inferência)
- O Smart Segment + Fill Parts entrega peça por cor pronta. Vale testar antes de cortar à mão uma figura que vai ser impressa por cor.
- A folga de 0,20 dele cai dentro da nossa faixa de 0,15–0,30. O 0,10 do Dowel do Bambu está abaixo dela: teste num pino antes.
- O prompt com "cortes retos" e "sola lisa" resolve na imagem o que daria trabalho no Blender.
