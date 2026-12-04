# Vídeos compartilhados num grupo de impressão 3D (08/11 a 03/12/2026)

Lido em 04/12/2026. As rodadas de 07/11 e 25/11 cobriram 01–07/11 e 16–25/11, e os links de 08 a 15/11 tinham ficado de fora. Esta rodada pega esses, mais os de 28/11 a 03/12 e o pendente `De4XmwMxmFM`: 47 reels e 2 vídeos do YouTube. O carrossel `DfPavjFAmhH` foi lido só pela legenda.
Vídeos, falas (whisper small), legendas (.info.json) e quadros (1 a cada 3 s): uma pasta local do autor (`frames/<id>/fNNN.png`, fNNN = segundo (NNN−1)×3).
5 agentes leram os lotes e eu fui o verificador: conferi nos quadros os valores que entraram na skill. Entre parênteses, a nota do Jev (`jev batch --noul`, "a evidência sustenta o achado como escrito?").

## Entrou na skill

| Reel | O que mostra | Evidência | Onde entrou |
|---|---|---|---|
| Zoom Digital `DfnZddpJ1ZH` | A1, 3 benchys de 3 cores. Sequência por camada → por objeto: 600 → 2 trocas, purga 302,58 → 1,25 g, 1d0h45m → 2h41m | Tabelas do fatiador antes/depois, f012 e f022 conferidos. Não há peça impressa (0,67) | Linha `by object` (Zapach) |
| Gustavo Prates `DeU9rCMjf_M` | A1 + AMS lite, 0.16 HQ, 366 trocas. "Sem camadas esparsas": torre 48,04 → 30,04 g, total 172,92 → 154,91 g, 15h55 → ~15h42 | f047 conferido. No f049 o último dígito do tempo está coberto. Só fatiador (0,41) | "Torre mais curta" |
| Uni `DfDh_OfBTcR` | Ordem das paredes, contraste da linha medido por foto: I/E 0,82%, I/E/I 0,35%, E/I 0,28%. A regra dele: parede reta E/I, action figure I/E/I, muita saliência I/E | f019 e f026 conferidos. Uma placa por ordem, sem repetição, impressora não nomeada (0,43) | Linha "Paredes inner/outer", como candidato |
| Giftz 3D Studio `De0EEa8MPsN` | Decalque: papel decalque branco 170 g A4 para jato de tinta (Ferax), 2 demãos de verniz acrílico fosco (Acrilex), recortar, água 30–40 s, pinça, 1 demão por cima | f003 e f011 conferidos. Passo a passo filmado, figura pronta. O tempo na água está só na fala (0,38) | "Depois de imprimir" |
| Ateliê Júpiter `FuTS0siPwZA` (YouTube) | Lixar PLA de figura: micro retífica (ponta grossa → fina) na marca de suporte, depois lixa d'água 120 → 150 → 220 → 600 → 1000. Primer fino antes de lixar para ver o defeito. Massa acrílica com 24 h de secagem como alternativa | Só na fala. Sem peça final (0,28) | "Pra pintar", como alegação |

## Só referência (sem prova ou fora da A1/Bambu Studio)

- **Leandro Braz `DeKEXlgxh4s`:** modificador de região. Botão direito → Adicionar modificador → Cubo sobre a ponta fraca, e no cubo loops 2 → 4 (f015 conferido). O preenchimento de 10% só aparece na fala. Antes e depois em cores diferentes (0,27). No CLI, o equivalente é a malha modificadora em `model_settings.config`.
- **Leandro Braz `DePnSa-BRjX`:** "Limite de saliência de resfriamento" 50 → 25% (`overhang_fan_threshold`, f009 conferido), no perfil da A1 mini. Sapatilhas lado a lado sem rótulo (0,24).
- **Paulo Henrique `DfkzlLqhUYa`:** estrias só na metade de cima da árvore, por excesso de viagem. Quatro mudanças juntas: largura da parede interior e do sólido interno 0,5 → padrão (f022), Arachne → Clássico, ordem exterior/interior e evitar cruzar parede. Antes (f004) e depois (f052) reais, mas sem isolar a causa (0,21). Moral: largura de linha mexida à mão é suspeita quando aparece estria.
- **Paulo Henrique `DbZP4R8Ri_J` / `Dc6Lr8SxVAd`, Nosso Projeto `DfBaTcitVul`:** topo liso com fluxo da superfície superior 1 → 1,1 e velocidade 20 mm/s. O 1,1 aparece só na fala ou em animação, com perfil X1C (0,08). Antes, calibrar o fluxo (seção "Ajuste pela característica da peça").
- **TubaLabs `DfPavjFAmhH` (carrossel, só legenda):** scarf seam em peça redonda com "Contour and hole" no filamento, rampa de 20 mm e parede externa 0,6 mm (0,19). A skill usa a rampa só no contorno externo.
- **Ateliê Júpiter `DY79NN1vc2b`:** suporte em 0,08 na A1: árvore, ângulo 15°, Z 0,12 em cima e embaixo, interface 8 camadas com espaçamento 0, XY 0,35. Sem A/B. A skill fica no Z 0,16 do A/B do Charizard.
- **Camada `DeukqOZhe6e`:** híbrida, Z 0,2 → 0,275, interface 2 → 3 (A1, 0,20). **Tales Brandão `DfHrlUPErYb`** (farm da STLFlix): Z 0,16 → 0,2, interface 2 → 4, espaçamento 0,5 → 0, sem a camada. **Artmolde `Daf377extgr`** (A1, 0,16): Z 0,256, interface 5, Z substitui X/Y, slim só na mesa, parede externa 0,52, aceleração 1500. Nenhum tem A/B.
- **Calango Mix `DcoPfu6A22M`:** PETG Masterprint na A1: 250 °C, mesa 80, vazão 8 mm³/s, ventoinha 50–80%, 3 paredes, linha 0,4, saia 3. Sem peça medida. Diverge da skill (vazão 10, ventoinha 30–50 no HF).
- **Guilherme Vazan `Dfde5AeNntY`** (A1, OrcaSlicer): sem ironing, linha do topo 0,25 → 0,4, topo concêntrico. A tela dele mostra que o cúbico de suporte gasta mais que o relâmpago (33,5 → ~50,8 g, 2h28 → 2h55), ao contrário do que ele fala.
- **Simo `DffkgkYsOvJ`** (P1S): camada adaptativa 0,13 com raio 3, "Only one wall on top: Topmost", linha 0,6. Tudo junto, sem isolar.
- **Infográficos sem prova:** Vecchio3D `DfZ_rs6ygjl` (faixa de camada por bico: 0,4 → 0,1–0,3). Vertice `Dgfm2jvB9_l` (ironing 22–30% a 60–80 mm/s). Bruno Cordeiro `DfFLFBwO4fS` (ironing 15–25%, +3m15s num cubo de 3 cm). 3D Print Flow `DfiawfpIinu` (teste de ironing MakerWorld 2669448, matriz 20–60 mm/s × 5–25%). Nosso Projeto `DfCtVbqSD7J` (fiapo: −5 a −10 °C e retração 1,2; a medição de PETG na A1 já refutou).
- **Já na skill:** cordex.3d `De4XmwMxmFM` (descarga no objeto; a A1 refutou em 18/11). 3Dez `DfaMzvAARxA` (pele felpuda: +27 min num porta-lápis). Laura Peluci `De9HYCGRjr-` (torre de temperatura: Calibração → Temperatura, pede o modo desenvolvedor). Aquele 3D `Dff2KwThWwZ` (cacto em 4 jeitos, animação). João Vitor `DfHhpOVt9WJ` (PETG de interface).
- **Fora da A1/Bambu:** Roberta Schroeder `DdCfCfgpHwE` (SVG em relevo, Creality Print). Pedro Julio `DfNCh_KSd5S` (corte e Assemble, Creality Print). 3ddruckerkaufen `De6jXjbKV-c` (acetona, que não age em PLA). Diego Menezes `DfAAiVUx3PA` (modo vaso, sem valor). Laura Peluci `DfW3wTSxqJM` (texto em relevo pelo fatiador).

## Sem ajuste de impressão
- Produto ou ideia de venda: Dbln7pkuDY7 (book nook), DdaN1jkxZ8t (T-Rex articulado), DfYKZ61xbxJ (organizador de cabo), DeAA8f4xdxH (Pokémon de montar), De9O9_ZBb-U (purga com resina UV em brinco), DflYOVtxoJd (bola de Natal litofania), DfczOygtBVL (ornamento), DfGIzuAhfzi (HueForge).
- Outros: De-vA9wBah3 (site Thangs), DeZ4xaau5s4 (10 criadores de action figure), DYx2HXdoBfM (caixa de envio, cupom), DdW55k-BPW7 (NFC do carretel), DfSc_6GMWcw (anúncio Loctite), DePjd2ftCo9 (spray Restaurax tira mancha branca de cola, sem prova), DfxfYlDv3bP (Blender Skills via MCP, github.com/arjun988/blender-skills), NGvrgTHVUc0 (YouTube MM3D: faturamento do 2º mês).
- Links fora de vídeo: acessórios da A1 no MakerWorld (cesto de purga 879014, defletor 1593933, suporte do tubo PTFE 2475072). Dois produtos do Mercado Livre (MLB78695474, MLBU4160369640): o título não abriu sem login.
