# Vídeos compartilhados num grupo de impressão 3D (16 a 25/11/2026)

Lido em 25/11/2026: 17 reels que ainda não estavam na skill (5 de 16–20/11, 12 de 21–25/11). Vídeos, legendas (.info.json) e quadros: uma pasta local do autor (`frames/<id>/t<s>.png`). Assistidos com imagem (quadros em tamanho cheio) + fala (whisper-cli small). Os valores que entraram na skill eu conferi nos quadros. Nota do Jev (`jev batch --noul`, "a evidência sustenta o achado como escrito?") entre parênteses.

## Entrou na skill

| Reel | O que mostra | Evidência | Onde entrou |
|---|---|---|---|
| Calango Mix `DeZ_SdHgoI7` + avantsmartslz `DgK_e2hRpmU` | Suporte na A1, 0.20mm Standard, PLA: Z de cima 0,25/0,24, interface 5 camadas, Z substitui X/Y, XY 0,50 (Calango), interface de suporte 40 mm/s (avant) | Quadros t57/t69 e t66/t84. Sem peça antes/depois. Fatiado por mim no bloco em L (uma pasta local do autor): Z 0,24/0,25 = 0,20 no G-code; 5 camadas = +45 s/+0,3 g; com 40 mm/s, +1m52 (0,42; a nota baixa vem das alegações dos vídeos, a medição é minha) | "Teto plano em balanço" |
| Massistec 3D `DgEAWhvicWZ` | Pele felpuda modo Contorno, distância 0,15, espessura 0,12 (padrão 0,8/0,3), perfil 0.20 da A1 | Quadros t38/t54. Só preview, sem peça impressa (0,59) | Bullet novo "Parede à vista fosca" |
| Clube Das Ferramentas `Df-WdZiBQI6` | Ímã por conector Cavilha da ferramenta Cortar: círculo 8, profundidade 2,80 para ímã 8×2,7; campo 0,10 sem rótulo legível | Quadros t22/t56/t90, X1C, ímãs entrando na bancada (0,20) | "Ímã escondido" |
| INKCLOUD `Dd898zRlHq4` (fornecedor) | PETG transparente: mais quente (legenda 270–290, tela até 270), camada 0,24–0,28, ventoinha 30–50% (só na fala); "15 mm/s" é só a 1ª camada | X2D; peças comparadas com formas diferentes, sem números (0,08) | Linha no PETG, como alegação |
| 3Dez Gestão `DfGCDycEjY_` | Torre "Sem camadas esparsas": torre 10,9 → 0,26 g num modelo com 1 troca no topo (já estava na receita `tipo=relevo`). **Guia de montagem** nativo: conexões Clipe/Cola/Parafuso, notas, linha do tempo, exporta PDF/Markdown/MP4 | Quadros t12/t20_5/t27/t31 (H2D). O binário 02.08.02.61 instalado tem `AssemblyStepsUtils::render_assembly_guide_panel` (0,69) | Memória `impressao-3d-montagem-visual` |

## Só referência (sem prova ou fora da A1/Bambu Studio)

- **FilipeMultfila `DgHrsxRyHG1`:** 4 paredes + 15–25% giroide no lugar de 2 + 100%. Números são estimativa do fatiador, sem teste de força (0,07). A skill já diz isso na linha "Leva carga".
- **Kexcelled `DgLBjSvBghW`:** camada variável Adaptive (Quality 0,50). A skill já cobre (`adaptive.py`). Rótulos "2 hours × 1 hour" sem camadas nem tempo do fatiador.
- **TubaLabs `Dffud2NE6oQ`:** "5 ajustes, 2x mais rápido". Cartões e locução dão listas diferentes (0,60 × 0,55 mm de linha); infográfico, sem fatiador.
- **Hugo Lopes / @3d.humbe `DaNuFseCVGN`:** wave overhangs só existe no fork OrcaSlicer-WaveOverhangs v0.3.2 (A1 mini). Não existe no Bambu Studio (0,06).
- **Diego Menezes `Df0AN9bh-OM`:** peça que segura água: 3–4 paredes, 0,20, selante, PETG. Só fala, sem teste (0,09).

## Sem ajuste de impressão
- Tiarnan `Dfz6fVgixU7`: "Text to CAD" (build123d + Claude) com checagem de impressão; demo de tela.
- ELEGOO `DdL8W-igTqf`: anúncio de litofane colorido (Centauri Carbon 2, PLA CMYK).
- Pierri 3D `DgA-TjUhjZS`: quadro do Homem-Aranha em camadas finas (ideia de produto).
- OROSI `DdyAWc3tCiX`: lâmpada de sombra (produto).
- Jorge Guilherme `DfdNaHTJd7S`: paletas de cor para web.
- Deise `DgGWVAjhqjY`: porta-esponja do Bob Esponja (produto de marketplace).
