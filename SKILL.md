---
name: bambu-a1-acabamento
description: Prepara um modelo (MakerWorld, 3MF ou STL) para imprimir na Bambu Lab A1 0.4 com AMS lite com o melhor acabamento possível. Baixa o 3MF pelo Safari logado, converte o perfil de outra impressora (P1S, X1C, P2S) para a A1, identifica o tipo de peça (figura, plana, chapada multicor, parede reta, casca de luminária) e aplica a receita daquele tipo, escolhe a altura de camada medindo (0,08 uniforme × 0,12 × camada adaptativa), corta o desperdício de purga e une placas. Fatia pelo CLI do Bambu, confere o G-code e abre no Bambu Studio. Use sempre que o usuário mandar um link do MakerWorld ou Printables, pedir pra imprimir "da melhor forma", "bem liso", "profissional" ou "parecendo resina", perguntar de camada adaptativa ou variável, linha de camada, marca no topo da peça, costura, suporte, purga ou desperdício do AMS, pedir pra deixar tudo de uma cor ou numa placa só, ou perguntar qual a melhor configuração para um tipo de peça (chaveiro, placa, pote, caixa, luminária, boneco). Também cobre o checklist antes de apertar Imprimir (slot, Flow Dynamics, filamento úmido) e o acabamento depois (pintura, fosco).
---

# Acabamento profissional na Bambu A1

Objetivo: arquivo pronto, aberto no Bambu Studio, com tempo e peso medidos no fatiador. Quem aperta Imprimir é sempre o usuário, nunca mande imprimir.

Decida a configuração pela peça com o que está aqui: tipo de peça → receita → ajuste pela característica. Não proponha cupom, A/B nem impressão de teste, e não escreva "falta teste" ou "candidato" (pedido do usuário em 20/11). Comparar opções no fatiador continua sendo o método.

Equipamento do autor (troque pelo seu): Bambu Lab A1, bico 0,4, AMS lite, mesa **BIQU CryoGrip Pro Frostbite** (desde 04/11/2026; antes era Textured PEI). Na Frostbite, o `a1_convert.py` já grava o tipo "Cool Plate" com PLA a 45 °C em todo tipo de mesa (padrão de 10/11; com 30 uma figura soltou em 08/11), tira a musiquinha (M1006) e põe viagem 400 mm/s e aceleração 3000. Pela wiki da BIQU: PLA 30 °C (mínimo), PETG 50 °C, só PLA/PETG/ABS, e limpeza só com água e sabão, sem álcool. Se a A1 reclamar da mesa, desligue a detecção de placa nas configurações da impressora. Os filamentos não são da Bambu: use Generic PLA @BBL A1. Cores em casa: preto (fosco), branco, vermelho, amarelo e verde (brilhante). Pergunte qual slot usar, porque o slot 1 já travou ao puxar filamento.

## Fluxo

0. **Buscar e comparar (skill `pp-makerworld`).** `makerworld-pp-cli designs get <designId> --agent --select title,downloadCount,instances.weight,instances.needAms,instances.materialCnt` traz peso, AMS e número de cores de cada perfil sem abrir o site, e `movers` mostra o que está subindo. Ler não precisa de conta; baixar continua no passo 1, pelo Safari.
1. **Baixar.** `scripts/makerworld.sh info <designId>` lista os perfis com tempo e peso. Compare as versões "NO AMS" e AMS: a AMS de um boneco pequeno costuma ser 80–90% purga (Bulbasaur: 24 g sem AMS contra 144 g com AMS). Depois `scripts/makerworld.sh get <instanceId> dl/modelo.3mf`. O curl direto toma bloqueio da Cloudflare; o Safari já está logado.
2. **Olhar o modelo antes de mexer.** Abra o zip: `Metadata/model_settings.config` (objetos, placas, extrusor), `project_settings.config` (impressora, camada, suporte e o que o autor mudou em `different_settings_to_system`) e `Metadata/plate_1.png`. Mantenha as escolhas deliberadas do autor, como `support_on_build_plate_only`.
3. **Dizer o tipo de peça.** `python3.14 scripts/tipo.py dl/modelo.3mf` mede cada objeto e sugere o tipo. Confira com o `plate_1.png` e escolha a linha da tabela "Tipo de peça" abaixo. Nunca converta sem tipo: a receita de figura numa placa liga suporte de árvore à toa, e a de placa numa figura tira o suporte.
   Peças do nosso CAD (STL), mais de uma: monte o projeto com `python3.14 scripts/monta_placas.py saida.3mf 8 a.stl b.stl ...` (skill `bambu-3mf-export`). Ela distribui as peças pelas placas com o arrumar do próprio Studio, grava as posições no 3MF e mostra o menor vão por placa. Depois converta (passo 4) e fatie sem `--arrange`. O arrumar puro deixa só 2 mm entre peças; a margem 8 dá ~18 mm. Peça com lado acima de 240 mm precisa de margem menor. Testado em 17/11: 6 peças do kit em 4 placas, fatiadas limpas na A1, mesa a 45 °C.
4. **Converter para a A1.** `python3 scripts/a1_convert.py <camada> dl/modelo.3mf saida.3mf '<cor>' tipo=<tipo> [chave=valor]`. Ele aplica o perfil High Quality da A1, Generic PLA em todos os slots, o bloco "vale sempre" e a receita do tipo. Para perfil que não é High Quality, passe o nome inteiro: `'0.20mm Standard'`. O conversor roda com `python3`. Os scripts que usam numpy (`tipo.py`, `pontas.py`, `troncos.py`, `teia.py`, `adaptive.py`, `bloqueia.py`, `contatos.py`, `monta_placas.py`) rodam com `python3.14`, sem `-I`: o `python3` padrão é o 3.15, que não tem numpy.
5. **Escolher a camada medindo.** A tabela dá o ponto de partida; a seção "Altura de camada" decide.
   Peça que leva peso ou que vai ser manuseada (bandeja, base, suporte, gancho): antes de fatiar, rode a seção "Peça que leva peso: simular antes de fatiar".
6. **Fatiar e conferir.** `scripts/slice_report.sh saida.3mf` (some `--arrange` se juntou peças numa placa). Confira: `printer_model = Bambu Lab A1`, a camada certa, a costura (item 9 do portão), M620 = 1 se a peça é de uma cor, e nenhum warning além do timelapse.
   Figura com suporte: rode `python3.14 scripts/pontas.py <fatiado/s.3mf> <fonte.3mf>` (o numpy está no 3.14; o `python3` padrão é o 3.15, sem numpy) e veja onde o suporte encosta (seção abaixo). Rode com `zsh`, não `bash`, o `slice_report.sh`.
   Teia: rode `python3.14 scripts/teia.py <fatiado>/plate_N.gcode` em toda placa e leia o item 8 do portão.
7. **Abrir e passar o checklist.** `open -a BambuStudio saida.3mf` e mande o checklist de impressão abaixo.

## Tipo de peça: o que vale sempre e o que muda

**Vale sempre** (é da máquina e do padrão de qualidade; o `a1_convert.py` grava em qualquer tipo): mesa a 45 °C, sem som, resolução 0,002 com `slice_closing_radius` 0,002 (desde 20/11), `reduce_crossing_wall`, costura escondida (item 9 do portão), viagem 400 mm/s com aceleração 3000.

**Muda com a forma.** O conversor grava a receita do tipo; o porquê de cada valor está em "Ajuste pela característica da peça".

| Tipo e sinal no `tipo.py` | Converter com | A receita grava | Decida à mão |
|---|---|---|---|
| **Figura orgânica** (bicho, boneco, busto): topo curvo + face no ar acima de 15% | `0.08 ... tipo=figura` | árvore híbrida a 30°, XY 1,5, Z de cima e de baixo 0,16, interface maciça de 8 camadas, galho a 2°, aba de 5 mm no pé do suporte, gyroid 10%, topo a 20 mm/s com aceleração 800; descarta a camada variável do autor | rosto pra frente da mesa, bloqueio de suporte no rosto, face inteira que apoia na interface (pé, pata), camada (seções "Altura de camada" e "Suporte em figura") |
| **Plana lisa** (chaveiro, plaquinha, base, tampa): achatada, uma cor ou cores em alturas diferentes | `0.12 ... tipo=plana` | sem suporte, ironing em todo topo plano, parede externa primeiro, 1ª camada a 25 mm/s (preenchimento 30), gyroid 10%, viagem 700 mm/s | frente lisa virada pra baixo na Frostbite |
| **Chapada com cores lado a lado** (placa de Pix, quadro): achatada, cores dividindo a mesma camada | `0.16 ... tipo=relevo` | sem suporte, sem ironing, gyroid 10%, topo a 20 mm/s, viagem 700 mm/s, torre sem camadas esparsas | divisa de cor, torre de limpeza fora da peça e matriz de purga ("Placa chapada multicor") |
| **Parede reta** (pote, bandeja, caixa, pino): mais de 85% de face vertical ou plana; à vista, mesmo levando carga (aí some `wall_loops=4`) | `'0.20mm Standard' ... tipo=base enable_support=0 outer_wall_speed=60 precise_outer_wall=1` | o que vale sempre + as chaves do autor + parede precisa, costura em rampa e parede externa 0,42 a 60 mm/s com aceleração 2000, como nos perfis High Quality da A1. No pote com cesto (29/11), contra a base 0.08 com camada 0,2: mesma parede externa, 13 min a menos (2h53 × 3h06), sem herdar 9 camadas de topo e 7 de fundo | folga de encaixe (`scripts/encaixe.py` no CAD; peça escalada: `xy_contour_compensation`), ponte com furo (portão 4) |
| **Casca fina que a luz atravessa** (luminária): curva, maior que 100 mm e espessura média abaixo de 2,2 mm; quem decide é o uso, não a medida | `0.16 ... tipo=base sparse_infill_density=0% wall_loops=3` (casca de 1,2 mm) ou `sparse_infill_density=100% sparse_infill_pattern=zig-zag wall_loops=5` (casca de 2 mm, esquema do MakerWorld; a 100% o fatiador recusa padrão que não seja de linha) | o que vale sempre + as chaves do autor | preenchimento vazado faz sombra com a luz acesa; camada fina só onde a cúpula fica plana; sem interface maciça de suporte (seção "Luminária") |
| **Leva carga** que não fica à vista (suporte, gancho) | `0.20mm Standard ... tipo=base wall_loops=4 sparse_infill_density=25% sparse_infill_pattern=gyroid` | o que vale sempre + as chaves do autor + 4 paredes e 25% | mais parede rende mais força que mais preenchimento; simule antes (seção "Peça que leva peso") |
| **Articulada, rosca ou vaso** | `<camada do autor> ... tipo=base` | o que vale sempre + as chaves do autor | a folga das juntas e da rosca foi calculada pelo autor naquela camada: mantenha. Articulada o `tipo.py` não reconhece (sugere figura): veja o nome e o `plate_1.png` |

**Somam a qualquer tipo** (o `tipo.py` avisa os três primeiros):
- **Alta e estreita** (altura/√contato > 1,5): `brim_type=outer_only brim_width=8 brim_object_gap=0.12` e viagem em 400 (portão 1 e 3). Em PETG, `brim_object_gap=0`.
- **Placa grande e chata** (maior lado ≥ 140 mm, altura abaixo de 15% dele): `brim_type=outer_only brim_width=8 brim_object_gap=0.12`. Sem aba as pontas levantam (portão 1). Vale mesmo em peça baixa.
- **Cores lado a lado na mesma camada:** torre de limpeza fora da peça; com ilhas pequenas (QR code, letra), `antifio.py` (portão 7).
- **Topo que ninguém vê** (face colada, fundo de bandeja): devolva `top_surface_speed=150 top_surface_acceleration=2000`. O topo lento custou +1 h numa moldura escondida (11/11).
- **Teto de tempo em peça maciça:** o tempo é volume ÷ vazão do filamento (Generic PLA: 12 mm³/s), e trocar 0,20 por 0,28 quase não muda. Compare o `filament_max_volumetric_speed` do autor com o nosso antes de prometer o tempo dele. Pergunte o teto antes de fatiar quando o perfil do autor passa de 3 h, e diga o que cedeu.
- **Figura sobre base plana:** vale `tipo=figura`; a base pode sair em 0,20 por objeto.

`tipo=base` mantém as chaves de processo que o autor mudou de propósito (paredes, preenchimento, gerador de parede; o conversor lista as que manteve) e não mantém as de filamento nem a posição da torre. Os outros tipos trocam as do autor pela receita.

Placa com peças de tipos diferentes: converta com o tipo da peça que mais aparece e ajuste as outras por objeto no `model_settings.config`. `resolution` é global: por objeto não vale.

## Altura de camada: o que aprendemos

Linha de camada aparece onde a superfície é quase horizontal: topo de cabeça, domo, barriga. Numa parede vertical ela quase não aparece. Por isso a escolha depende da forma da peça, e o critério é sempre fatiar as opções e comparar o tempo.

- **Figura orgânica (bicho, chibi, boneco): 0,08 uniforme é o padrão.** Na gecko, a camada adaptativa do autor deixava 0,12–0,15 no topo raso da cabeça e saíram anéis visíveis em PLA brilhante. Com 0,08 na peça toda o resultado ficou "bem melhor". Numa peça toda curva, a adaptativa acaba em ~0,08 quase em toda parte, então não economiza tempo.
- **Camada adaptativa (`scripts/adaptive.py`) só vale com estas três condições:** uma peça só na placa (ou todas iguais), paredes retas ou verticais em boa parte da altura, e suporte que não seja orgânico. O próprio reel que ensinou isso usou uma peça única. No Jolteon (10 peças) a adaptativa deu 8h20–8h33, contra 7h44 em 0,08 uniforme: cada peça ganha alturas próprias e o número de camadas quase dobra.
- **Mesmo com peça única, a adaptativa ganha pouco num bicho redondo.** No Bulbasaur (47 mm), a qualidade 0,5 ficou em ~0,08 em quase tudo: 2h40, igual ao 0,08 uniforme (2h39). A qualidade 0,7 levou 2h22 (−17 min), mas subiu para 0,10–0,15 nas encostas a 45°, justamente a faixa que marcou a gecko. Pra acabamento máximo, não vale.
- **0,12:** use quando o tempo pesa mais e a peça tem pouco topo raso. O Jolteon caía de ~8h40 para ~5h50 nas três placas.
- **Peça grande com topo curvo e laterais retas:** gere a adaptativa e fatie contra o 0,08. Fique com a adaptativa só se ela ganhar tempo sem engrossar o topo.

Detalhes do `adaptive.py` que custaram horas (está tudo tratado no script):
- O CLI do Bambu não calcula a camada adaptativa; o script porta o algoritmo do Prusa/Bambu (qualidade 0–1, suave com raio 5).
- `object_id=N` no `layer_heights_profile.txt` é a posição na ordem dos `<object>` do `3D/3dmodel.model`, não a do `model_settings`.
- O último z do perfil tem que ser exatamente o topo do objeto. Se não for, o slicer descarta o perfil sem avisar e o fatiamento sai idêntico ao uniforme. Sempre confira se o número de camadas mudou.
- Camada variável com `support_style = tree_organic` dá erro de validação. A receita `tipo=figura` já sai em híbrida, que aceita; em 3MF que ainda venha com orgânica, o script troca para `tree_slim`.

## Suporte em figura: onde encosta e quão grosso (Funko de 4 figuras, 05/11)

O galho subir pela frente na tela não quer dizer que toca o rosto: a maioria só segura embaixo do queixo. Meça antes de mexer.
- **Onde encosta:** `scripts/pontas.py` lista onde cada galho termina com peça logo acima, em coordenadas do objeto (y negativo = frente, se o rosto está virado pra frente da mesa). Queixo e nuca podem ficar; no rosto, bloqueie. Não confie só no `contatos.py`: ele conta só a camada de interface, e no Funko de 4 figuras deixou passar ~40 pontas finas no rosto (óculos, olhos, nariz) que o usuário viu na tela.
- **Bloquear o rosto:** `python3.14 scripts/bloqueia.py in.3mf out.3mf xmin,xmax,ymin,ymax,zmin,zmax ...` pinta bloqueador (`paint_supports="8"`) nos triângulos virados pra baixo dentro de cada caixa. Bloqueie o rosto inteiro de cada figura, da frente (y < −5) e de 1–3 mm acima do queixo pra cima, não ponto a ponto. Fatie de novo e confira com o `pontas.py`. No Funko de 4 figuras: de ~40 contatos no rosto para 2 pontinhos que o bloqueio não tira.
- **Baixar o ângulo não tira suporte do rosto:** nariz e queixo são quase planos. 30° → 20° → 15° cortou tempo (12h46 → 11h57 → 11h25) com os mesmos contatos.
- **Precisa de suporte?** Fatie com `enable_support=0` pra saber o custo (Funko de 4 figuras: 8h20/62 g contra 12h37/85 g). Cabeça de Funko mais larga que o corpo é teto (30 mm embaixo da cabeça do homem): sem suporte, desaba.
- **O tronco engorda por `tree_support_branch_diameter_angle`** (padrão 5°), não pelo `branch_diameter`. `scripts/troncos.py <s.3mf> <z>` mede os troncos numa altura. No Funko de 4 figuras, com o perfil 0,08:
  - 5°: 9 troncos de 5,4 mm na mesa e 24 g de suporte.
  - 2°: 13 troncos de 2,8 mm e 15 g. É o da receita `tipo=figura`.
  - 0°: só 2 troncos chegam na mesa, de 1,3 mm a 30 mm de altura e 9 g. O resto pousa na peça e pode tombar; não use.
- **Base do suporte a 1 camada da peça:** o 0,08 da A1 vem com `support_bottom_z_distance` 0,08. A receita usa 0,16 também embaixo, onde o tronco pousa no corpo, pela mesma razão do Z de cima (no Charizard, o 0,08 arrancou pedaço).
- **Letra em relevo também ganha suporte:** a base de cada letra é uma saliência de ~0,6 mm, e o slicer apoia. Bloqueie a área do texto junto com o rosto (imprime sem suporte).
- **Texto errado do Tripo (BKARIL, BRASN...):** confira com render só da geometria antes de fatiar (script local do autor, não incluído). Pra corrigir: um script local (não incluído) ajusta uma superfície lisa na blusa, leva as letras velhas pra ela e cola o texto novo em DIN Alternate Bold engrossada 0,1 mm (traço ≥ 0,85 mm pro bico 0,4). Confira na vista de frente inteira se outra figura tapa o texto.
- A ponta do galho fica fixa em 0,8 mm na 2.08; `tree_support_tip_diameter` só existe na 2.09 (ponta menor deixa menos marca).
- Outras técnicas, com fonte em `references/suporte-figura-2026-11.md`: inclinar 30–45° pra olho e sobrancelha dispensarem suporte, e remover depois de esfriar, girando, sem puxar (Painted4Combat).
- **Orientar pela vista** (AngelMaker): o suporte vai pra face que ninguém vê. A perna pode ir de cabeça pra baixo, com o suporte dentro da cintura. Capacete e cabeça nunca virados pra cima (o rosto continua pra frente da mesa, como o `pontas.py` espera), porque é no topo que fica o anel. Base e pedras podem sair em 0,20.

## Outros ajustes que funcionaram

- **Uma cor só:** tire os atributos `paint_color` dos triângulos em `3D/Objects/*.model` e ponha todos os objetos no extrusor 1. Isso some com a torre de limpeza e a purga (gecko: de 20,6 g para 2,8 g).
- **Várias placas numa só:** passe todas as instâncias para a placa 1 em `model_settings.config` e fatie com `--arrange` (sem girar, para manter a orientação do autor). Confira `Metadata/top_1.png` pra ver se alguma peça ficou sobreposta. O ganho é pequeno (Jolteon: −55 min), e o risco é perder tudo se falhar.
  - Multicolor em multipart (Zapach): juntar placas de cores diferentes piora (2h45 + 28 min → 4h40). Se juntar, use `print_sequence = by object`, que imprime uma peça inteira de cada vez (→ ~2h). Só funciona se o cabeçote não bater nas peças já prontas. Zoom Digital (`DfnZddpJ1ZH`, A1, 3 benchys de 3 cores, só fatiador): 600 → 2 trocas, purga 302,58 → 1,25 g, 1d0h45 → 2h41.
  - Juntar dois projetos 3MF diferentes (placa + base, 12/11): `BambuStudio --export-3mf saida.3mf a.3mf b.3mf` morre com SIGSEGV, e `--assemble` funde tudo num objeto só. Junte à mão: a malha entra como outro `3D/Objects/*.model` com um id que não se repete no 3MF inteiro, e o objeto que a embrulha precisa de id maior que o da malha. Com a ordem invertida o fatiador descarta o extrusor da peça sem avisar (a base saiu branca), e o relatório de tempo e peso parece normal. Confira no G-code o extrusor de cada peça e a ordem das trocas. Exemplo: uma pasta local do autor.
  - `by object` na A1 recusou peças a 9 mm uma da outra e aceitou a 74 mm. Ele descarta a torre de limpeza sem avisar (`enable_prime_tower=1` e nenhuma linha `Prime tower` no G-code): com cores na mesma camada, fique no modo por camada.
  - `by object` com peça acima de 25 mm (`extruder_clearance_height_to_rod` da A1): lado a lado em x o fatiador recusa ("is too tall, and collisions will be caused"); uma na frente e outra no fundo da mesa ele aceita (y 45 e y 210, peças de 39 e 35 mm, 13/11) e imprime a da frente primeiro. Confira no G-code a ordem e que nenhum movimento passa sobre a peça pronta abaixo da altura dela. No app, não use "Organizar".
  - `by object` com 4 peças (2 potes de 32 mm + 2 cestos de 20 mm, 28/11): com ~65 mm entre elas o fatiador recusou ("too close to others"); com ~95 mm aceitou (o `extruder_clearance_max_radius` da A1 é 73). Cada peça alta numa faixa de y própria, em 2×2 com as baixas na diagonal. Ele imprimiu as duas do fundo primeiro, e nenhum movimento passou sobre peça pronta. 2h24 contra 2 × 1h15 em placas separadas.
- **Multicolor com menos purga:** `flush_volumes_matrix[de*n + para]`. Baixe as trocas para o preto (gecko: 608 → 150) e confira no G-code se não manchou.
- **Trocar a torre de purga por uma peça (reel `De4XmwMxmFM` do @cordex.3d, visto em 18/11; só tela, sem números).** Passo a passo na tela, A1 com chaveiro de 2 cores: (1) duplique a peça; (2) botão direito na cópia → Opções de descarga → "Flush neste objeto"; (3) Processo → Outros → Torre de purga → desmarque Ativar. A torre some da placa e a cor de transição vai pra cópia. O app mostra aviso de que a torre melhora a qualidade multicor.
  - Chaves no 2.08 (conferidas no binário): `flush_into_objects=1` por objeto no `model_settings.config`, `enable_prime_tower=0` global; também existem `flush_into_infill` e `flush_into_support`.
  - A cópia sai com as cores misturadas: só serve se uma peça "feia" for aceitável (brinde, teste).
  - **2º reel, mesma técnica com outra peça** (`DfFpUTMSuaS`, Clube das Ferramentas, H2C, Pikachu de 80 mm; fala transcrita e tela vistas em 18/11):
    - A peça de purga pode ser outro modelo (ele usou um ovo de dragão). Importe com Adicionar, nunca "abrir como projeto", senão o Pikachu sai da placa.
    - Escale a peça de purga até a **mesma altura Z da peça principal** (80 mm), pra ter onde purgar até a última troca de cor. Com a escala uniforme desligada, ele afinou X e Y de 68 pra 60 mm pra gastar menos.
    - Ele marcou as duas opções nessa peça: "Flush neste objeto" e "Flush no preenchimento dos objetos". O menu fecha a cada clique.
    - Ao desligar a torre, o app pergunta: "A torre principal é necessária para a limpeza do bico. Pode haver falhas no modelo sem a torre principal." Ele confirmou.
    - Na tela: H2C com dois bicos (esquerdo com 1 filamento, direito com 4), por isso a purga foi pra peça sem torre lá. Na A1 não vai (medição abaixo).
    - Resultado: ovo esverdeado (preto + amarelo misturados), e ele achou que ficou bonito. Não mostrou defeito nem ganho no Pikachu, nem peso ou tempo.
  - **Medido no fatiador em 18/11 (2.08, cupom branco/preto com 51 trocas; uma pasta local do autor):** na A1, **com a torre desligada a descarga não vai pra peça**: ela sai de uma cor só e a purga na calha fica igual (4,86 cm³). O passo 3 dos reels anula o truque na A1 (o 2º reel era numa H2C, de dois bicos).
    - Com a torre ligada, a peça recebe purga, mas a torre não encolhe (3,95 → 3,90 cm³). Uma peça de 30×30 mm tirou 25% da calha (5,21 → 3,90 cm³), mas o total subiu de 12,2 para 14,5 g e o tempo, 8 min. Uma de 10×10 quase não absorve: cada troca descarrega ~100 mm³, e uma camada de 10×10×0,16 tem 16.
    - Desligar só a torre: −4,1 g e −14 min no cupom, com a mesma descarga na calha. Mesmo assim, deixe a torre ligada em peça multicor: é ela que limpa o bico antes da divisa de cor (aviso do próprio app).
- **Torre mais curta: "Sem camadas esparsas (experimental)"** (`wipe_tower_no_sparse_layers=1`; reel `DfDWTuExNZq`, A1, 18/11). **Só na receita `tipo=relevo`** desde 20/11: como padrão geral, o fatiador recusou a posição da torre no gecko e no cupom de duas cores. Em outro tipo multicor com muitas camadas sem troca, passe `=1`; se o fatiador recusar, volte para `=0`. A torre só imprime as camadas com troca de cor, e o bico desce até ela. Na GUI fica em Processo → Global → Outros e pede o modo desenvolvedor (Preferências → Outros).
  - **Medido no fatiador em 18/11 na placa de Pix:** torre de 1,69 → 0,66 cm³ (30 → 10 camadas), −1,5 g e −4 min; a calha não muda. Só ganha quando há camadas sem troca. Com troca em toda camada, não muda nada.
  - Gustavo Prates (`DeU9rCMjf_M`, A1 + AMS lite, 0.16 HQ, 366 trocas, só fatiador): torre 48,04 → 30,04 g, total 172,92 → 154,91 g, −13 min.
  - Na tela do reel (revisto quadro a quadro): torre no canto de trás, e ela arrasta a peça pra frente da mesa, longe da torre, antes de fatiar. É assim que se evita a recusa de posição.
  - Limites ditos no reel e escritos no próprio app: não combina com timelapse suave (o app troca para o tradicional), e recusa se a posição da peça em relação à torre não deixar o bico descer. Confira a pré-visualização.
  - A chave tem que entrar em `different_settings_to_system[0]`, senão o app volta ao padrão (portão 6).
- **Reel `Ddl0jfrK8oT` (propaganda da Bambu X2D; revisto quadro a quadro em 18/11, comparações só mostradas, sem números):**
  - **Superfície em relevo (onda, textura) sai lisa e brilhante impressa em pé**, girada 90° pra textura ficar na parede. Deitada, a mesma onda sai em degraus de curva de nível, áspera. Motivo: em pé, quem desenha o relevo é a parede externa; deitada, são os topos das camadas. Não confundir com face *plana*, que continua indo pra baixo na Frostbite. Relevo de uma cor (onda, textura, escama) vai em pé, com brim se ficar alto e estreito (portão 1).
  - **Bico e camada:** mesma figura com bico 0,8 (perfil 0,40 mm), 0,6, 0,4 e 0,2 (perfil "0.10mm Standard @BBL X1C 0.2 nozzle"): com 0,2, até as rugas de um shar-pei aparecem. Reforça o "Bico 0,2" de "Depois de imprimir".
  - **Camada variável:** tela com Adaptive, Quality/Speed em 0,50, Radius 5 e "Keep min" desligado, numa peça redonda única (cabeça de bicho). O antes, com anéis no topo, parece camada uniforme grossa. Bate com a seção "Altura de camada": ganha de 0,20, não de 0,08.
  - **Teia em excesso:** na A1 com AMS lite, seque o filamento primeiro (item 7 do portão). Se o fio sai ondulado do carretel, alimente direto pelo suporte de carretel em cima da impressora, como ele faz.
  - **Suporte fácil de tirar:** na X2D, um bico imprime a peça e o outro o suporte em outro material. Na A1 isso custa purga em toda camada de interface: não vale; a receita de figura (Z 0,16, interface maciça) é o caminho.
- **Costura:** `back`, ou pintada à mão numa face escondida. Antes de fatiar, gire a peça para o rosto ficar virado pra frente da mesa; assim a costura vai para a nuca. `random` cria pontinhos; só serve em textura (pelo, escama).
- **Já no `a1_convert.py` (pesquisa verificada de 04/11):** `reduce_crossing_wall=1`, que reduz marca de viagem. No Bulbasaur o custo foi zero (2h39 → 2h39).
- **Mantidos de propósito (a fonte apoia a skill):**
  - Flow Dynamics: a A1 mede com sensor e a wiki diz que é confiável. No envio, "Auto" pula se o filamento foi calibrado há pouco (SelectMachine.cpp:789): em carretel ou marca nova, marque "On".
  - Paredes inner/outer. O William Lins (ago/2026, busto, sem A/B) defende outer/inner pra não esbarrar na casca; continua fora, porque cede em overhang. Candidato: o Uni (`DfDh_OfBTcR`, placa plana, foto com a mesma luz, uma placa por ordem) mediu o contraste da linha em I/E 0,82%, I/E/I 0,35% e E/I 0,28%, e usa I/E/I em action figure. Com 2 paredes, o I/E/I vira outer/inner (`pesquisa-2026-11-verificada.md`), então só vale com 3 ou mais paredes. Testar num A/B antes de virar regra.
  - Parede externa a 60 mm/s. Imprimir a 50% da velocidade não esconde linha de camada (A/B do NuggetsInclusive, 2026). O 3D Max Builds ganhou ao baixar de 200 para 30, mas a A1 já sai de 60.
  - Sem ironing: não alisa topo curvo.
  - Não subir o tempo mínimo de camada: no A/B do Factorian, 150 s piorou.
- Face plana apoiada na mesa copia a textura da mesa. A Frostbite é lisa (confirmado 04/11), então a face de baixo sai lisa e sem linha de camada: em chaveiro, plaquinha ou base, vire a frente pra baixo.
- **Peça plana ou geométrica (chaveiro plano, placa, dado, base), nunca figura:** `tipo=plana` grava tudo: sem suporte, ironing em todo topo plano (`ironing_type=top`, "All top surfaces" na GUI), parede externa primeiro (`wall_sequence=outer wall/inner wall`, parede mais regular; peça plana não tem overhang pra ceder) e 1ª camada a 25 mm/s (o HQ da A1 vem com 50, e com 105 no preenchimento), porque a 1ª camada é a frente. À mão: frente pra baixo na Frostbite. O topo fica em 150 mm/s: o ironing alisa depois. Topo plano com sobra de material ou vão entre linhas: calibração da taxa de fluxo (seção "Ajuste pela característica da peça"). Fonte: 3D Max Builds, set/2026, A/B impresso em dado, em outra impressora.
- **Placa chapada multicor com relevo (placa de Pix, 12/11):**
  - Divisa de cor em 0,2 + n × camada: o HQ da A1 imprime a 1ª camada com 0,2. Com a divisa em múltiplo simples da camada, o plano de corte caiu em cima dela e a peça perdeu 0,04 mm. Confira no relatório se o total de camadas e o `max_z_height` batem com o modelo.
  - Cores lado a lado na mesma camada: ligue a torre de limpeza fora da peça (`wipe_tower_x` e `wipe_tower_y`) e grave uma `flush_volumes_matrix` das cores usadas. A torre padrão caiu dentro da peça ("gcode path conflicts found between WipeTower and Assembly"). O `top_1.png` do CLI não mostra a torre: meça no G-code a caixa de `Prime tower` contra a da peça, seguindo todos os movimentos e não só os que extrudam.
  - Preto em ilhas pequenas (QR code, letra) solta fio sobre o branco: item 7 do portão.
- **Peça única muito pequena** (camada travando em 8 s): imprima 2 cópias para dar tempo de esfriar. Em modo por camada, as cópias trazem de volta a travessia entre peças, que vira teia (item 8 do portão): meça com o `teia.py` antes de escolher.
- **Ímã escondido:** faça uma parte negativa do tamanho do ímã, 0,5 mm abaixo do topo. Ponha uma pausa na camada em que o furo ainda está aberto e alterne os polos.
  - **Sem modelar, com a peça cortada em duas** (Clube Das Ferramentas `Df-WdZiBQI6`, X1C, 25/11): Cortar → Conectores → **Cavilha**, forma Círculo.
    - Tamanho = diâmetro do ímã.
    - Relação de profundidade = altura do ímã + 0,1 (ímã de 8 × 2,7 → 8 e 2,80).
    - O conector sai com 8 × 8 × 5,6, ou seja, os dois furos.
    - Ao lado aparece um campo de 0,10 mm sem rótulo legível.
- **Escalar peça com encaixe:** a folga escala junto. Corrija com `xy_contour_compensation` negativo (diferença medida − 0,1 a 0,2) na peça que entra. Melhor ainda: escale antes de criar os encaixes.
- **Detalhe de outra cor sem AMS (olho, pupila, focinho):** vira inserto num rebaixo. Separe a área da cor, extrude num eixo só (o de encaixe), corte na mesma profundidade e faça a Booleana Diferença no Blender (no Fusion levou 2 h). Inserto colado: `xy_contour_compensation=-0.3` só no inserto (impresso: −0,03 entrou na pressão, −0,3 entrou fácil com espaço pra cola). Inserto de pressão: 0,10–0,15 por face, como nos kits do MakerWorld. Passo a passo: `references/kit-por-cor-insertos-2026-03.md`.
- **Detalhe fino sumindo na pré-visualização** (dedo, garra): use o gerador de parede Arachne (`wall_generator=arachne`) e confira na pré-visualização se o detalhe voltou. Fora isso, fique no Classic, que trata melhor o overhang.
- **Não fazer:** `--load-settings` no CLI (o merge sai quebrado); escrever presets em `user/<id>/` (precisam de `.info` e o app sobrescreve); fuzzy skin, lixa ou primer em peça articulada (trava as juntas).

## Ajuste pela característica da peça (decidido em 20/11)

Cada linha: quando → o que usar → por quê. O que já está na receita do tipo, o conversor grava sozinho.

- **Figura com suporte** (receita `tipo=figura`): árvore híbrida a 30°, XY 1,5 (`support_object_xy_distance`), Z de cima e de baixo 0,16, interface maciça de 8 camadas (`support_interface_top_layers=8 support_interface_spacing=0`), galho a 2° (`tree_support_branch_diameter_angle=2`), aba de 5 mm no pé do suporte (`raft_first_layer_expansion=5`). Por quê:
  - É o esquema do grupo do Pequeno Príncipe, impresso em 10/11: "ficou perfeito". Lá o Z foi 0,12. Aqui é 0,16, porque no A/B do Charizard na A1 o 0,08 arrancou pedaço e o 0,16 foi o melhor (o 3D Max Builds achou o mesmo em 0,08).
  - Híbrida no lugar da orgânica: a orgânica não põe interface em superfície curva (queixo; só 61 camadas de interface em ~1170 de suporte no Funko de 4 figuras), o tronco dela quebrou no pé da rosa (13/11) e ela não aceita camada variável.
  - Medido no fatiador (orgânica antiga × receita nova): príncipe de 10 g 2h34 → 2h29, 10,5 → 11,2 g, suporte −40%, interface ×2. As pontas encostando subiram de 61 para 86, todas atrás e embaixo; nenhuma no rosto.
  - **Onde marca:** a interface maciça marca a face inteira que apoia nela (o pé da raposa, 10/11). Antes de entregar, olhe onde uma face inteira pousa no suporte. Se for face à vista, reoriente ou bloqueie ali (`bloqueia.py`) e diga ao usuário onde vai marcar.
  - Tirar o suporte: depois de esfriar, girando, sem puxar; com alicate onde não solta.
  - A camada variável que vier no 3MF do autor é descartada (o conversor avisa): na gecko ela deixou anéis no topo. Quando a peça pedir camada variável, gere com `adaptive.py` (seção "Altura de camada").
- **Teto plano em balanço sobre suporte, em peça de parede reta com camada 0,20** (cantoneira, caixa, peça mecânica): desde 21/11 o `a1_convert.py` grava sozinho em `tipo=base` com `enable_support=1` (chave do autor ou `chave=valor` ganha): `support_interface_top_layers=3 support_interface_spacing=0.1 support_interface_pattern=rectilinear support_object_xy_distance=0.5`. Vem do reel `Df9sAypho7a` da INKCLOUD (P1S, PLA, árvore auto, bloco em L), visto quadro a quadro em 21/11, sem áudio. Na tela: Z de cima 0,16, interface de 3 camadas (a legenda diz 3–5), espaçamento 0,1, retilínea, XY 0,5 e espaçamento da base 0,5. As peças impressas: no "antes" o suporte grudou; no "depois" saiu inteiro e a face ficou lisa. Os valores do "antes" não aparecem.
  - Medido no fatiador (21/11, bloco em L de 40 mm, 0.20mm Standard da A1, padrão × reel): **o Z de 0,16 vira 0,20 no G-code**, igual ao padrão. Nos dois, a interface acaba em 29,8 e o teto começa em 30,0. O Z de cima vira múltiplo da camada: 0,16 e 0,24 saem 0,20 (1 camada). O que muda é a interface: 3 camadas a 0,1 mm contra 2 a 0,5. Custo: +36 s e +0,3 g.
  - **Reels na A1 com camada 0,20 e PLA** (Calango Mix `DeZ_SdHgoI7`, avantsmartslz `DgK_e2hRpmU`; quadros conferidos em 25/11). Eles mudam:
    - Z de cima para 0,25 e 0,24.
    - Interface de 5 camadas.
    - `top_z_overrides_xy_distance=1` (Z substitui X/Y).
    - XY 0,50 (Calango).
    - Interface de suporte a 40 mm/s (avant).

    Nenhum dos dois mostra peça antes e depois. Fatiado no mesmo bloco em L em 25/11, **o Z de 0,24 ou 0,25 sai igual ao 0,20**: nos três, a interface termina em 29,8 e o teto começa em 30,2. As 5 camadas de interface custam +45 s e +0,3 g; com a interface a 40 mm/s, +1m52. A receita da INKCLOUD (3 camadas a 0,1) fica, porque é a única com peça antes e depois.
  - Figura continua na receita `tipo=figura` (interface maciça de 8, Z 0,16 = 2 camadas de 0,08). O reel é em PLA.
- **Borda (brim) que sai inteira, sem rebarba** (reel `Df5rxM4hDdq` do Prof. André Vieira; A1, 0.24mm Draft, Bambu PLA Basic, chaveiro articulado de polvo; visto e transcrito em 21/11). Na tela: Outros → Adesão à mesa → Tipo de brim "Apenas brim externo", largura 5 mm e "Lacuna Brim-object" de 0,1 (padrão) para 0,15. Ele diz: 0,15 em peça baixa, 0,12 em peça alta, e quanto maior a lacuna, mais a peça pode soltar. Na peça pronta, a borda sai inteira com a mão, sem rebarba nos tentáculos. Não mostra A/B nem peça alta.
  - Medido no G-code (21/11, bloco de 15 × 40 mm na 1ª camada, borda de 5 mm): a lacuna afasta o anel de dentro exatamente o valor pedido. O centro do anel fica a 0,55 mm do centro da parede com 0, a 0,65 com 0,1 e a 0,70 com 0,15. Os anéis têm 0,457 mm de passo. Com 0, a borda já fica a ~0,05 mm da peça e se funde no esmagamento da 1ª camada.
  - Decidido com o usuário em 21/11: peça alta em PLA passa a 0,12 (portão 1); PETG fica em 0, como desde a v3 do suporte de celular (pontas soltaram em 15/11).
- **Casca que a luz atravessa (luminária):** sem interface maciça. Na lua ela cobriu o teto interno (5h48 → 7h43). Converta com `tipo=base`, nunca com a receita de figura.
- **Detalhe minúsculo (argola, dente, fio de cabelo, letra pequena):** `resolution` e `slice_closing_radius` em 0,002, no "vale sempre" desde 20/11. KostaWorks, A1 + Frostbite; no Bulbasaur, mesmo tempo e mesmo peso.
- **Frente plana na mesa (chaveiro, placa, base):** receita `tipo=plana` (seção "Outros ajustes").
- **Parede reta à vista ou com encaixe (pote, caixa, dado, tampa):** `precise_outer_wall=1 seam_slope_type=external override_filament_scarf_seam_setting=1`, já na linha "Parede reta" da tabela. A costura em rampa ficou visivelmente menor no dado do 3D Max Builds, e a parede precisa segura a medida do encaixe. As chaves entram no G-code (fatiado em 20/11).
- **Parede à vista fosca, sem linha de camada nem costura** (vaso, caixa decorativa, peça "de loja"): na aba Outros, pele felpuda no modo **Contorno**, distância do ponto 0,15 e espessura 0,12. O padrão 0,8/0,3 é forte demais. O Contorno deixa furos e encaixes na medida.
  - Fonte: Massistec 3D `DgEAWhvicWZ`, perfil 0,20 da A1, quadros conferidos em 25/11. Na tela só aparece o preview, sem peça impressa.
  - Em PETG transparente não use: a textura tira a transparência (inferência).
- **Chapa larga com topo à vista (placa de Pix):** topo a 20 mm/s da receita `tipo=relevo`. Numa chapa de 116 × 173 mm ele leva ~40 min de 3h00: é o preço do topo liso.
- **Topo plano com sobra de material ou vão entre linhas, mesmo com filamento seco:** calibração da taxa de fluxo (abaixo).
- **PETG** (só quando o usuário pedir; ele voltou ao PLA em 15/11): perfil "Bambu PETG HF @BBL A1" no lugar do Generic, com `filament_max_volumetric_speed=10` e mesa a 55 °C na Frostbite. O Generic roda a 255 °C com ventoinha 40–90, e foi assim que o 1º PETG (14/11) saiu com fio e esbranquiçado. Perfis do 2.08 (reel `Dez5e4UhNud`):

  | chave | Generic PETG | Bambu PETG HF | Bambu PETG Translucent |
  |---|---|---|---|
  | bico / 1ª camada | 255 / 255 | 240 / 230 | 245 / 250 |
  | ventoinha mín–máx | 40–90 | 30–50 | 10–30 |
  | vazão máx (mm³/s) | 8 | 18 | 6 |
  | espera mínima por camada | 12 s | 7 s | 8 s |
  | mesa | 80 | 70 | 70 |

  Os 18 mm³/s do HF são para PETG de alto fluxo. PETG nacional comum (Masterprint, Onion 3D) vai a 10.
  - **Transparência** (INKCLOUD `Dd898zRlHq4`, fornecedor, X2D, visto em 25/11). O vídeo pede:
    - bico mais quente (a legenda diz 270–290; a tela só mostra a faixa até 270);
    - camada de 0,24 a 0,28;
    - ventoinha a 30–50%, o que aparece só na fala.

    O "15 mm/s" da tela vale só para a 1ª camada. As peças comparadas têm formas diferentes e não há números. Isso vai contra o 230 °C da teia (abaixo): escolha pelo que importa na peça.
  - **Teia em PETG (testes impressos em 21/11, PETG transparente na A1):** use `nozzle_temperature=230` (a 1ª camada fica em 250, como no perfil: ver "Adesão" abaixo) e `filament_retraction_minimum_travel=6`, com a retração do perfil (0,3).
    - Temperatura: na torre 260→230 a teia caiu até 230; na 230→210 ficou igual em todos os blocos. Abaixo de 230 não ajuda (e a faixa da Bambu começa em 230).
    - Retração: na torre de duas colunas (0,2 → 2,0 mm), uma coluna saiu limpa já com 0,2 e a outra com teia igual até 2,0. A diferença no G-code: a coluna com teia recolhia uma vez a mais por camada, dentro dela mesma, entre a parede externa e o preenchimento (~5 mm de viagem, com limpeza arrastando na parede, salto e avanço). Na limpa, o preenchimento começava a 0,9 mm, abaixo do mínimo de 1 mm, e não recolhia. Aumentar a retração não tira essa teia; não recolher em viagem curta tira.
    - Com o mínimo em 6 mm, a coluna com teia caiu de 204 para 129 avanços no fatiador; a viagem entre peças continua recolhendo.
    - Conferir: `M104 S230` depois da 1ª camada e menos linhas `G1 E` puras que no fatiamento anterior.
  - **Topo em PETG (23/11, calço de carta):** `top_surface_pattern=monotonic`. O `monotonicline` do perfil faz cada linha do topo solta; numa borda estreita isso deu ~2.580 deslocamentos sem extrusão por cima da peça e uma bolha de PETG. Com `monotonic`, 102. Chave de processo: tem que entrar em `different_settings_to_system[0]`, senão o app volta ao perfil (o CLI não). Conferir `; top_surface_pattern = monotonic` no G-code do app. `petg_transparente.py` já grava. Mesa fica 60 °C: a 50 (valor da BIQU) as pontas soltaram em 15/11.
  - **Adesão de peça maciça na Frostbite (garra de mesa, 26/11; 4 paredes, 25%, 50 mm, 40 g):** `nozzle_temperature_initial_layer=250` (valor do perfil Translucent) e 1ª camada a `initial_layer_speed=25 initial_layer_infill_speed=30` (o `0.20mm Standard` traz 50/105). `petg_transparente.py` já grava as três.
    - 230 °C e 50/105: soltou e grudou no bico; a impressão parou na camada 38.
    - 230 °C e 25/30: soltou de novo, parou na camada 138.
    - 250 °C e 25/30 (v3): terminou as 250 camadas sem parada (estado `FINISH`, `print_error 0`).
    - Um vaso de 175 mm (modo vaso, 1 parede) saiu perfeito com 230 e 25/30 na mesma mesa: peça de 1 parede quase não puxa a borda, então não serve de prova para peça maciça.
    - Conferir no G-code do app: `M109 S250` antes da 1ª camada, `M104 S230` na camada 2.
- **Não usar:**
  - `z_direction_outwall_speed_continuous`: a wiki da Bambu diz que em peça pequena não se nota.
  - `no_slow_down_for_cooling_on_outwalls`: o topo da cabeça esfria menos.
  - Parede externa a 30 mm/s com aceleração 500 (William Lins, `references/william-lins-qualidade-resina-2026-08.md`): a A1 já sai a 60, e imprimir a 50% da velocidade não esconde linha (A/B do NuggetsInclusive).
  - Interface do suporte em PETG com distância 0: purga em toda camada de interface.
  - Torre de temperatura: Generic PLA a 220 °C é o padrão; só ilha pequena com fio vai a 200 (portão 7).

### Calibração da taxa de fluxo (reel `Df7VWcLR1IO` do @gak3d, numa A1; visto em 20/11)

- **Não é o Flow Dynamics.** O Flow Dynamics (fator K) é medido pela A1 no envio ("On" em carretel novo; "Auto" pula se calibrou há pouco). Taxa de fluxo é quanto material o fatiador manda depositar: `filament_flow_ratio`, 0,98 no Generic PLA e no Bambu PLA Basic do 2.08.
- **Quando:** só com o defeito do topo acima. O próprio app diz que filamento comum normalmente não precisa. Não é rotina por carretel.
- **Passos no app:** Calibração → Taxa de fluxo → "Calibração manual" (a automática usa Micro-Lidar, que a A1 não tem) → "Calibração completa" → bico 0,4, fluxo do bico Padrão, tipo de placa Cool Plate (é como a Frostbite entra no app; o reel usa PEI texturizada), o filamento → Calibrar. A tela tem o campo "Temperatura da mesa aquecida": deixe em 45 °C se ele aceitar edição.
  - 1ª passada: 9 plaquinhas de −20 a +20, de 5 em 5. Escolha na lista o número da de topo mais liso e linhas mais uniformes.
  - 2ª passada: 10 plaquinhas de 0 a −9, de 1 em 1 (arquivos em `Resources/calib/filament_flow/`).
  - O app grava o valor num preset de filamento ("Flow rate calibration result has been saved to preset"). Abra esse preset no app e copie o campo "Flow ratio" (Taxa de fluxo).
- **Levar pra peça:** o 3MF do `a1_convert.py` sai com Generic PLA a 0,98, não com o preset do app. Passe `filament_flow_ratio=<valor>`. Fatiado em 20/11 (0,98 × 0,93): a chave entra na lista de filamento, e parede, topo, fundo e sólido caem 4,8–5,1%; a torre de purga não muda.
- O conversor grava o mesmo valor nos 4 slots. Com marcas diferentes na mesma placa, grave por slot à mão no `filament_flow_ratio` do `project_settings`.

Fontes: `references/pesquisa-2026-11-verificada.md` (resumo) e `pesquisa-2026-11-achados.jsonl` (os 60 achados). A/B numa impressão só, quando o usuário pedir: `references/ab-numa-impressao.md`.

## Peça que leva peso: simular antes de fatiar (17/11)

Use a skill `fea` (comando `cad`, só a skill instalada em `~/.claude/skills/fea`, sem o plugin text-to-cad e com a telemetria desligada). Ela só lê STEP; nosso CAD gera STL.
1. **Converter:** `cad run scripts/stl2step.py peca.stl peca.step`. Confira se o volume do STEP bate com o do STL.
2. **Listar as faces:** `cad step solve peca.step`. Ache as faces pela área, pelo centro e pela normal (`grep "normal +Z"`). A parte se chama `Open CASCADE STEP translator 8.0 1`, e é esse nome que vai no estudo.
3. **Escrever o estudo:** prenda onde a mão segura e ponha a carga onde fica o peso. Use PLA impresso com `E_MPa 3500`, `nu 0.36` e `yield_MPa 35`, com checagem de deslocamento de 1 mm na face carregada. Diga ao dono qual carga você escolheu.
4. **Rodar:** `cad step solve peca.step --study estudo.json --out res --json`. Mostre o `res/displacement.png`.
5. **Ler como comparação, não como garantia.** O cálculo é linear e trata o PLA como maciço; a peça impressa pode ter metade da resistência. Compare com a versão anterior ou com as medidas mínimas de [[peca-funcional-espessura-minima]].

**Encaixe entre peças (tampa, lingueta, pino):** `scripts/encaixe.py` (portado do `mating.py` de flowful-ai/cad-skill para manifold3d). Monte a peça móvel na posição final e chame `checa_encaixe(fixa, movel, folga, eixos)`. A checagem falha se as peças colidem, ou se a peça deslocada folga + 0,1 mm não bate em nada (vai chacoalhar). Na tampa do pote (17/11) passou: folga de 0,3 mm em x/y, assentando no aro.

Medido em 17/11 na metade da bandeja (presa pela borda de cima, 30 N no fundo): a versão reprovada na mão (fundo 0,6 mm, parede 3,6 mm) cedeu 25,8 mm, com folga 0,7, e foi reprovada. A refeita (fundo 3,0 mm, parede 6,0 mm) cedeu 0,36 mm, com folga 21, e foi aprovada. O ponto fraco apareceu na ponta da emenda, onde o fundo fica solto até colar a outra metade. Arquivos em uma pasta local do autor.

## Peça mecânica por script (junta, rosca, dente): o que quebrou no suporte de celular (17–18/11)

Detalhe e números em `references/cad-mecanico-2026-11.md`; código em uma pasta local do autor (`juntas.py`, `cabeca.py`).
- **Junta de PLA que segura só por atrito escorrega com o tempo.** Já falharam o botão rosqueado original, a pinça de dedos (rótula v1) e a bola apertada (v2). Junta que leva o peso precisa de trava por forma: dente Hirth grande (24 dentes, flanco 45°, ~1 mm de engate). O aperto só serve pra não deixar o dente levantar.
- **Prove a ordem de montagem no CAD, não só a peça montada.** A tampa v3 não entrava: o furo dela era menor que a aba de cima e que o disco de baixo do giro. Pra cada peça, pergunte por onde ela passa e meça o raio máximo do que ela atravessa (`assert r_max < furo`).
- **Nunca espelhe peça com rosca pra virar na mesa.** O espelho inverte a rosca. Use rotação de 180° e prove rosqueando a STL impressa de volta na peça par (o espelho deu 36 mm³ de colisão).
- **No teste de rosca, ache o sentido do giro antes.** Teste os dois sinais: com o sinal errado, a "reserva de aperto" deu -0,6 mm.
- **Malha:**
  - Coroa de dente se faz numa malha polar única. A união de cascos deixa emenda de espessura zero entre dentes, e cortar a crista com cone deixa aresta encostando.
  - Ângulo vem de índice inteiro.
  - Não deixe parede ou aresta coincidente entre partes unidas: afaste 0,3 mm.
  - Confira corpo único sempre.
- **Teste de colisão de junta dentada:** gire de dente em dente (15°), senão o dente colide e parece falta de espaço. Some a colisão peça por peça, sem unir as fixas: faces coincidentes na união dão colisão falsa.
- **Medidor de balanço:** as faces da rosca dão falso positivo. Tire a faixa de raio da rosca antes de ler.
- **Falha numa placa com várias peças: achar quem caiu antes de culpar alguém.** Compare a foto com o `Metadata/plate_N.png` do fatiado e meça altura/√contato de cada objeto. Quem caiu é a peça deitada longe do próprio brim (o brim fica vazio na mesa). Espaguete se espalha pela placa inteira e enrola nas peças boas. Em 18/11 culpei o parafuso, que é alto e fino, e preparei a reimpressão dele; quem tinha caído era o Giro, com proporção 4,8.
- **Tempo de peça pequena e alta:** quem manda é `slow_down_layer_time` (8 s no Generic PLA). Ele é chave de filamento: o `a1_convert.py` já grava na lista certa desde 17/11. Com 0,20 e 4 s, o parafuso borboleta caiu de 57 para 31 min e saiu bom.

## Portão antes de entregar o arquivo (obrigatório; duas falhas em 08/11 passaram por falta disto)

Confira no G-code fatiado, não no perfil. Se algum item falhar, corrija antes de abrir no Bambu:
1. **Base de apoio:** meça a área de contato com a mesa de cada peça. Toda figura ou peça com altura/√área > 1,5 leva brim `outer_only` de 8 mm com gap 0,12 (PLA, desde 21/11: a borda sai sem rebarba) ou 0 (PETG, que solta mais). Brim só em parte das peças não basta: na placa 4 da luminária, uma figura sem brim soltou.
   - **Placa grande e chata levanta as pontas sem aba.** Dois casos em PLA, com mesa a 45 °C conferida no G-code: capa A5 de 153 × 215 × 2,1 mm (15/11, bico 220 °C, cancelada) e base LEGO de 144 × 144 × 5 mm (09/12, bico 200 °C, `no_brim`). Com maior lado ≥ 140 mm e altura abaixo de 15% dele, grave `brim_type=outer_only brim_width=8 brim_object_gap=0.12` e confira `FEATURE: Brim` no G-code.
     - Medido no fatiador na base LEGO (09/12): 758 linhas de aba na 1ª camada, +3 min e +1,1 g. A peça ocupa 16 mm a mais em cada eixo.
     - `brim_type=brim_ears` (orelha só no canto) gerou 0 linhas pelo CLI no Bambu Studio 2.8.2. Não use por `chave=valor`.
     - Nenhuma placa foi impressa com essa aba ainda. Abaixo de 140 mm não há caso medido.
   - **Acima de ~3, brim não segura.** O Giro do suporte de celular (18/11) imprimia de cabeça pra baixo, apoiado na beirada da argola (6,5 × 8,6 mm), com 36 mm de altura e um disco de 28 mm em cima: altura/√área 4,8. Mesmo com brim de 8 mm, tombou no meio da placa 2, virou espaguete e o plástico queimado no bico caiu na peça vizinha.
   - O que fazer, nesta ordem: (1) no CAD, virar a maior face plana pra mesa; (2) se a face de cima precisa ser a de encaixe (dentes), suporte só a partir da mesa servindo de escora: `enable_support=1 support_type=tree(auto) support_style=tree_hybrid support_on_build_plate_only=1 support_threshold_angle=50` (o 50 pega cone de 45°). No Giro, a base do suporte ficou com 40 × 30 mm e segurou o disco até z 31: +6 min, +7 g e 3,5 saltos de teia por camada, só dentro do suporte.
   - Nas peças do nosso CAD, meça altura/√contato de cada peça na posição de impressão antes de exportar (`section` a z 0,1 mm), não só na placa pronta. O `tipo.py` não rodou nas placas do `monta.sh` e o Giro passou.
2. **Mesa:** Frostbite com PLA a **45 °C** em todo `*_plate_temp` (o `a1_convert.py` grava). Os 30 °C da BIQU são o mínimo; donos relatam peça pequena soltando a ~33 °C.
3. **Movimento (guia da Bambu para o A1, peça alta ou estreita):** `travel_speed` ≤ 400, `travel_acceleration` e `default_acceleration` ≤ 3000. O 0,08 HQ vem com 700, 10000 e 4000, e a mesa que se mexe derruba a peça. Em peça baixa e larga (placa, chaveiro) o limite não protege nada e o deslocamento lento aumenta o fio (item 7): `tipo=plana` e `tipo=relevo` já gravam `travel_speed=700 travel_acceleration=10000`.
4. **Ponte com furo:** teto impresso sobre vão (soquete de cabeça pra baixo, tampa) com furo no meio vira macarrão. Feche o furo com uma película de 0,4 mm e fure depois.
6. **Conferir no G-code que o APP gera, não só no CLI** (08/11: a lua saiu com som, mesa 65 °C e viagem 700 mesmo com o 3MF certo). O Bambu Studio só mantém do `project_settings` as chaves listadas em `different_settings_to_system` ([0] processo, [1..n] filamentos, [-1] impressora); o resto volta ao preset do sistema. E o tipo de mesa vem da escolha do app, não do `curr_bed_type`. Liste as chaves alteradas, confira 45 °C em todo `*_plate_temp`, e depois de "Fatiar mesa" no app leia `/private/var/folders/*/*/T/bamboo_model/<data>/<hora>#<pid>#*/Metadata/.<pid>.0.gcode`: `^M1006` = 0, `M190 S45` e o `travel_speed` escolhido no item 3 (400, ou 700 em peça baixa e larga). Confira também as chaves do tipo (suporte, ironing, topo) contra a linha da tabela "Tipo de peça".
5. **Suporte de árvore isolado:** galho sozinho na mesa solta. Confira na pré-visualização se a peça depende de galhos finos pra ficar em pé; se depender, reoriente ou use brim no suporte. O brim não salva o pé: na rosa (13/11) a aba de 5 mm ficou na mesa e o tronco orgânico quebrou logo acima, durante a impressão. No G-code, 3 a 4 dos 7 troncos tinham 1,2 a 1,3 mm de largura nos primeiros 2 mm, e engrossar o galho (4 mm, 2 paredes) não mudou o pé. Com `support_style=tree_hybrid support_object_xy_distance=1.5 tree_support_branch_diameter=5 tree_support_wall_count=2` o suporte da mesma peça caiu de 24,6 m para 3,3 m e passou a apoiar na própria peça (marca onde pousa). A receita `tipo=figura` já sai em híbrida; em peça alta com galho sozinho na mesa, some essas três chaves.
   - **Medir antes de entregar, toda figura com suporte (Duo musculoso, 07/12: os galhos dos braços soltaram na impressão):** `python3.14 scripts/troncos.py <s.3mf> <z>` em z 1, 3 e 8. Se o menor tronco tiver menos de 2 mm, troque para `support_style=tree_strong tree_support_branch_diameter_angle=5`. No Duo (0,08, braços a 6–12 mm da mesa): a receita deu troncos de 0,9–1,1 mm e soltou; as três chaves acima, 0,8–1,6 mm (não resolveu); `tree_strong` com 5°, de 2,3 a 3,7 mm (mediana 4–6 mm), com 2h44 e 18,3 g, contra 2h48 e 18,0 g. Nenhum galho encostou no rosto, e a teia caiu de 2,2 para 1,6 salto por camada. Galho fino que solta também risca a peça (o bico arrasta o galho caído), e na vista de frente do G-code (`vista.py` em uma pasta local do autor) os troncos finos subiam por dentro do vão dos braços e pousavam neles; com `tree_strong` quase todos sumiram.
     - **Custo do `tree_strong` no pé (impresso em 08/12):** o Duo forte saiu com teia e o pé quebrou ao tirar os galhos. No G-code, o suporte em volta dos pés (z < 7,5) dobrou: 4,2 m na versão anterior contra 8,4 m, com anel de interface no alto das pernas. A teia no fatiador caiu (2,20 → 1,62 salto por camada), então a teia visível veio de outra causa (rolo ou temperatura, 220 °C). Em figura de pé curto ou redondo, meça o suporte em volta do pé antes de trocar para `tree_strong` e bloqueie o pé com `bloqueia.py` quando ele não precisa de suporte.
     - **Duo v7 (impresso em 08/12, "saiu muito boa", pouquinha teia):** `tree_strong` a 5°, pés e pernas bloqueados (suporte em volta dos pés 8,4 → 5,4 m), branco novo a 200 °C com a 1ª camada a 220, `Spiral Lift` (chave da impressora: vai em `different_settings_to_system[-1]`) e viagem 400. Teia no fatiador de 1,62 para 1,24 por camada. A teia nos braços e na cabeça da v3 veio dos 220 °C nesse rolo.
7. **Muitas ilhas pequenas de uma cor (QR code, letra, relevo):** sai fio fino entre as ilhas. Na placa de Pix (12/11) o preto fazia 2.600 a 4.800 saltos por camada e deixou fios sobre o branco. Todos os saltos longos tinham retração de 0,8 mm e z-hop, então não era retração faltando; aumentar a retração não foi testado nem foi preciso. O que reduziu o fio: `python3 scripts/antifio.py arquivo.3mf <nº do filamento das ilhas> 200 "Spiral Lift"`, que põe o deslocamento em 700 mm/s e 10.000, esse filamento a 200 °C e o bico subindo em espiral (em `Auto Lift` ele subia em rampa em 174 de 181 saltos).
   - Impresso: a placa inteira com 400 mm/s e 220 °C saiu com fios por toda parte; um cupom com 700 mm/s e 205 °C, com bem menos; um cupom com espiral e 200 °C, com uma linha fina em 31 ilhas. Use a receita inteira (as três mudanças juntas).
   - Se ainda vier fio, seque o filamento antes da próxima (checklist, item 3): o AMS lite deixa o rolo exposto.
   - Com temperatura diferente por filamento, confira no G-code a temperatura ativa de cada filamento carregado (`M620 S<n>A` e os `M104`/`M109` seguintes). O G-code inicial usa a temperatura do filamento 1 mesmo quando o primeiro rolo carregado é outro (duas fatiadas em 12/11, com o objeto do filamento 1 antes e depois no arquivo): com o filamento 1 a 205 °C, o branco carregado primeiro imprimiria a 205 °C. Por isso o filamento das ilhas não pode ser o 1 (o `antifio.py` recusa), e a conferência do G-code é a proteção de verdade.
8. **Teia: salto sobre o vazio (13/11).** Cada deslocamento sem extrusão que passa fora da peça puxa um fio, mesmo com recolhimento. `python3.14 scripts/teia.py <fatiado>/plate_N.gcode` conta esses saltos por camada. Referências medidas:
   - Duas figuras na mesma placa em modo por camada (rosa e raposa, 0,08, vão de 40 mm): 2.469 saltos (5 por camada), 72 m no vazio, 2.467 deles com recolhimento. Impresso: teia entre as peças e em volta do suporte.
   - As mesmas duas em modo `by object`, uma na frente e outra no fundo: 187 saltos (0,19 por camada), 2,1 m, 2h48 contra 2h53 (junto mudou a receita de suporte, veja o item 5).
   - Moldura de bandeja sozinha na placa (parede reta, 0,20): 19 saltos numa metade e 15 na outra, quase todos na última camada. Não precisa de ajuste.
   - O que fazer, nesta ordem: acima de ~1 salto por camada, tire a travessia (`by object` frente/fundo; uma peça por placa só se o dono aceitar duas impressões, e em 13/11 não aceitou). Só depois mexa em temperatura, velocidade e subida (item 7), que diminuem o fio mas não tiram.
   - Viagem a 700/10.000 não é de graça: numa peça sem salto no vazio (a moldura) o tempo do fatiador subiu 12 min (4h36 → 4h48), porque o G-code troca de aceleração a cada deslocamento (117.890 `M204` contra 693). Use só onde o `teia.py` mostra salto.
   - **Peça oca aberta com suporte (lua v4, 08/12):** os fios ficam dentro do oco, nos saltos entre a peça e o suporte. O Bambu Studio só contorna dentro da mesma ilha e imprime o suporte antes da peça (código: `AvoidCrossingPerimeters.cpp`, `GCode.cpp`), e o Orca faz igual. Medido na frente: `avoid_crossing_wall_includes_support=1` deu 0,79 contra 0,80, Arachne 0,82 e `tree_strong` 0,72. O que muda o número de saltos é onde está o suporte, não como ele é gerado. Contra o escorrimento: 195 °C e `filament_retraction_length=1` (chave de filamento, em d[1..n]), mais Flow Dynamics marcado no envio para rolo de outra marca. Pesquisa em uma pasta local do autor.
   - Timelapse: quando ligado no envio, o cabeçote vai até a lateral e volta a cada camada (2 saltos a mais por camada, que o `teia.py` mostra à parte). Mande desligar. Em `by object` o bloco nem é gerado.
   - Custo do `by object`: cada peça imprime sozinha e cai no tempo mínimo de camada (rosa: 512 de 517 camadas em 8 s).
   - Até 28/11 o script contava 1 salto falso por camada em peça com costura em rampa: a volta fecha passando de novo sobre o começo, e a regra par-ímpar esvaziava o trecho. Corrigido (o laço é cortado onde volta ao início); a tampa redonda caiu de 0,10 para 0,02, sem mudar peça sem rampa.

Fontes: [guia de colapso no A1 (cópia do guia Bambu)](https://sparklab.unbc.ca/?p=672), [wiki BIQU CryoGrip Pro](https://neo.bttwiki.com/en/docs/accessories-docs/build-plate/cyrogrippro/), [fórum Bambu: suporte de árvore isolado solta](https://forum.bambulab.com/t/bamboo-lab-a1-support-issue-please-help-me/214841).

9. **Costura escondida (regra de 28/11, vale em todo projeto).** Rode `python3 scripts/costura.py <fatiado>/plate_N.gcode` em toda placa e diga, para cada peça que fica à vista, onde a costura cai e por que não aparece. O script lê, em cada camada, a volta externa que cerca a maior área e dá o ângulo visto de cima (90 = fundo da mesa), quantas camadas caem em canto e quantas têm rampa.
   - **Peça com canto ou saliência:** `tipo=base` grava `aligned`, que põe a costura no canto côncavo. No pote redondo com bico, `back` deixou 0 de 160 camadas em canto (uma linha atrás, no corpo liso); `aligned` pôs as 160 na junção do bico com o corpo, com o mesmo tempo e peso. Os saltos subiram de 0,18 para 0,85 por camada, todos com recolhimento: leia junto com o item 8.
   - **Peça sem canto** (cilindro, tampa redonda): é o que a comunidade usa e que o `tipo=base` já grava. Rampa (scarf) só no contorno de fora (`seam_slope_type=external`), com comprimento 20 mm, início em 0 e folga 2 (`seam_slope_min_length=20 seam_slope_start_height=0 seam_slope_gap=2`). A parede externa é a da linha "Parede reta" (0,42 a 60 mm/s, aceleração 2000).
     - Não some parede externa 0,6, ordem interna-externa-interna nem parede a 100 mm/s, que vieram de testes numa X1C. Na A1, numa placa de pote com cesto em 28/11, a 0,6 entrou nas duas faces da parede do pote (~2,3 mm), cortou 42% da parede interna e virou 35 m de remendo (gap infill) por pote, contra 0,5 m antes. O remendo fica a 0,9 mm da face, atrás de uma parede interna, então não aparece, mas a parede fica mais fraca. O dono disse que as peças saíram com "linhas e marcas". Em 29/11 a mesma placa saiu com parede 0,42 a 60 mm/s e aceleração 2000 (conferido no trabalho baixado da A1), e ele achou as peças iguais: a parede externa não era a causa das marcas, que seguem sem foto. A troca fica pela estrutura da parede e pelos valores da Bambu, não pela aparência.
     - Fontes, lidas em 28/11: MakerWorld 211686, mais de 140 testes numa X1C com Orca. Comprimento abaixo de 10–15 mm piora; rampa a 50–100 mm/s; parede externa de 0,6 mm; ordem interna-externa-interna; reduzir o fluxo da rampa não ajudou; "não espere costura perfeitamente invisível". MakerWorld 2163871, perfil de Bambu Studio numa P2S com foto de antes e depois num cone: 20 / 0 / 2 / contorno e furo.
     - Na tampa redonda (0,20): a rampa foi de ~9 para ~19 mm em 97 de 98 camadas, o tempo continuou em 30 min e o fio caiu para 0,10 salto por camada. Com contorno e furo (`all`) o fio subiu para 1,24 por camada, por causa do oco da peça: use `external`.
     - O perfil padrão da A1 vinha com rampa de 10 mm, início em 10% e parede externa a 200 mm/s.
     - Diga que a costura fica mais fraca, não que some. Se um lado não aparece no uso, gire esse lado para o fundo da mesa e passe `seam_position=back`.
     - Recusados pelo dono em 28/11, mesmo com a costura 98 de 98 no canto: criar um canto no CAD (risco em V, frisos, aba). Não proponha de novo sem ele pedir. Código e imagem em `desumidificador/nosso/redondo/tampa_proposta/`.
     - Pele felpuda (Contorno, 0,15/0,12) esconde, mas custou +10 min na tampa (30 → 40 min) e não foi medida impressa.
   - **Figura:** `back` com o rosto pra frente da mesa, e a costura vai pra nuca.
   - `plana` e `relevo` ainda sem medição: confira com o script; se a costura cair em face à vista, passe `seam_position=aligned` e meça de novo.

## Luminária (peça que a luz atravessa): como o MakerWorld imprime (09/11)

Lido pela API pública (`api.bambulab.com/v1/search-service/select/design2?keyword=...` e `/design-service/design/<id>`):
- Moon Lamp 731351 (43 mil impressões): 0,2 com **0,08 só nos 2 cm de cima e de baixo** (camada variável manual, onde a cúpula fica plana), 4–7 paredes, 15%, Arachne, **sem suporte**, PLA fosco ou mármore.
- Outras luas: 0,2 com 2 paredes e **100% de preenchimento**, ou 5 paredes e 100%. A casca maciça vira litofania: a cratera aparece pela espessura, e não há vazio interno fazendo sombra.
- Lua de parede de 50 cm: peças deitadas na mesa, camada variável, sem suporte, pintada com spray claro.
- Diferença da nossa lua do Pequeno Príncipe (casca de 1,2 mm, 0%, suporte por dentro): eles desenham a casca para fechar sem suporte e mais grossa. Suporte por dentro deixa sombra com a luz acesa.

## Checklist antes de imprimir (mande ao usuário)

1. Escolher o slot da cor no diálogo de impressão (perguntar se o slot 1 ainda trava). A ordem dos filamentos no arquivo não diz onde cada rolo está no AMS: pergunte a posição ou mande conferir o mapeamento por cor na tela de envio.
2. Flow Dynamics Calibration em "On" em carretel ou marca nova ("Auto" pula se calibrou há pouco). Nivelamento da mesa em "On" depois de tirar ou lavar a placa: "Auto" pula se a superfície parece boa (SelectMachine.cpp:784).
3. Filamento seco: estalo, vapor ou fio com bolha no bico = úmido. Seque a 50 °C por 8 h. Ar-condicionado ligado não molha o filamento; o problema é quando desliga.
4. Impressão longa (>6 h) numa placa só: se falhar, perde tudo.
5. Timelapse desligado na tela de envio: ligado, o cabeçote sai da peça a cada camada e puxa fio.
6. Arquivo em modo "por objeto": não clicar em "Organizar" e olhar a troca de uma peça para a outra.

## Depois de imprimir

- **Durante e depois (skill `pp-bambu`):** `bambu-a1 printer status --agent` lê a A1 pela rede: camada, % feito, minutos restantes, temperaturas e erro. Compare o tempo real com o do fatiador e anote a diferença na nota da peça. O atalho `~/.local/bin/bambu-a1` já leva IP, serial e o código do Keychain. Só leitura: nunca manda imprimir.
- **Peça soltou da mesa: antes de dizer a causa (erros de 26/11):**
  - A camada do estado `FAILED` é onde a impressão parou, não onde soltou. Com `print_error 0` e `hms` vazio, a parada foi manual.
  - Baixe o arquivo que a A1 imprimiu (`bambu-a1 files list --agent --path /cache` e `files download --path '/cache/<job>.3mf' --output <local>`) e compare o `Metadata/plate_1.gcode` com o fatiado. Só então diga se há config errada.
  - Ache uma peça boa no mesmo material e na mesma mesa e compare a config inteira antes de culpar a placa. Em 26/11 culpei a Frostbite, e um vaso PETG de 175 mm já tinha saído perfeito nela. O que faltava era a 1ª camada da receita (seção "Adesão" do PETG).
  - Vídeo da câmera: `/ipcam/ipcam-record.<data_hora local>.<n>.avi` no cartão (`files list --path /ipcam --limit 1000`). Em 01/12 o CLI recusou `--max-bytes` acima de 134217728 (128 MiB), e o trecho cheio tem ~135 MB; com a A1 imprimindo, o download deu timeout. Antes de contar com ele, veja se a imagem não está borrada (lente suja ou tapada).
- **Trinca numa camada só, contornando a peça (01/12, reservatório do desumidificador):** antes de mexer na config, veja se as outras peças do mesmo arquivo têm a linha na mesma altura.
  - Só uma peça com a trinca: foi um evento daquela impressão (filamento enganchou no rolo ou no AMS lite, ar frio), não config. No reservatório, o G-code era igual camada a camada de 2,2 a 17 mm (parede, 220 °C, ventoinha, velocidade), as outras 3 peças saíram boas e a reimpressão com a mesma receita ficou perfeita. Confira o rolo (fio cruzado ou frouxo) e o slot, e reimprima só a peça.
  - Todas na mesma altura: aí é o arquivo (procure no G-code mudança naquela camada) ou o eixo Z prendendo.
  - Úmido não explica linha única: o defeito viria na altura toda.
- O maior ganho de superfície é filamento fosco ou mármore. Branco brilhante é a pior combinação para esconder linhas.
- Fuzzy skin esconde linha, mas deixa aspecto áspero: só pra textura proposital (pelo, pedra), nunca rosto ou peça articulada.
- **Bico 0,2 (upgrade de hardware):** o 3D Printed Mom diz que é o maior ganho em detalhe fino (letra, rosto pequeno), mais do que qualquer ajuste. O Bambu já traz perfis da A1 para 0,2 (`0.08mm High Quality @BBL A1 0.2 nozzle`). Custa tempo (linha mais fina) e entope mais fácil. A A1 do autor tem só o 0,4: indique o 0,2 quando a peça tiver letra ou rosto abaixo de ~1 mm de traço.
- Não vale: polir com lixa até 5000 (3 dias e ficou com cara de plástico arranhado), vapor de acetona (não alisa PLA), PETG-CF sem bico de aço endurecido (a fibra de carbono gasta o bico de aço inox).
- Pintura de figura (primer → pré-sombra → pele no aerógrafo → olho → verniz fosco e depois brilhante só no olho e na boca): `references/pintura-e-dicas.md`.
- **Figura em várias peças:**
  - Corte no vinco natural (pescoço, cinto, sob um detalhe saliente), nunca no rosto ou num domo liso.
  - **Cortar no Blender, padrão:** modo Sculpt, pincel Draw Face Sets pinta a peça (Ctrl continua a mesma cor, Shift alisa a borda), H → Mask → Fill Mask → Shift H → **Mask → Mask Slice to New Object** (fecha os buracos). Pino: cubo com a ponta estreita, Booleana Diferença Exato com uma cópia engordada 0,2 mm (Alt S), e União na peça do pino. Passo a passo: `references/corte-face-sets-blender-2025-08.md`.
  - **Corte em luva** (emenda que segue o corpo, braço entrando na manga) no Blender: Envelopar + extrusão + Solidificar + Booleana Diferença, solucionador Exato. Na tela do tutorial a espessura é 0,01 mm, sem folga; use 0,2 de folga, como o pino do Tripo. Passo a passo: `references/corte-organico-blender-2026-09.md`.
  - **Figura de IA já em partes (Tripo):** peça a imagem com cortes retos entre as peças e sola lisa. Depois Smart Segment, Merge, Save e Fill Parts antes de exportar o 3MF. O pino do plugin do tutorial usa folga 0,20. Notas: `references/tripo-mascote-em-partes-2026-11.md`.
  - Use conector Dowel do corte do Bambu, com folga de 0,2 por lado (a faixa citada é 0,15–0,30; 0,2 é a do pino do Tripo).
  - Lixe as faces e cole com CA em gel (o ativador em spray cura na hora, bom pra capa e peça suspensa), limpando o excesso antes de curar. Epóxi líquido falha em PLA liso. Emenda que precisa sumir (perna, base): Durepox (massa epóxi) pra unir e preencher, e lixa depois (AngelMaker).
- **Detalhe que faltou no arquivo** (dente, vinco): marque antes no modelo (Meshmixer); se só viu depois, risque com Dremel. Furo e emenda: massa de EVA (William Lins).
- **Fiapo (stringing):** passe rápido a chama de um isqueiro e raspe o resto com a unha. Na placa de Pix os fios saíram na unha com dificuldade e sobraram os pequenos; prevenir rende mais (item 7 do portão).
- **Tinta metálica:** primer preto embaixo (o metal ganha contraste) e verniz fosco nunca por cima, porque apaga o brilho (AngelMaker).
- **Alternativa ao primer:** resina UV passada com pincel em camada fina e curada na luz UV esconde linha melhor que o spray, mas é tóxica (luva, máscara, ventilação) e não se limpa com papel (gruda e estraga). Use spray em rosto e áreas grandes, e resina no corpo (KostaWorks).
- **Pra pintar:** primer de enchimento automotivo (o spray de miniatura não preenche a linha de camada), depois lixa 320–400 até 600. Silk é a pior base pra pintura. Ateliê Júpiter (YouTube `FuTS0siPwZA`, só fala): micro retífica na marca de suporte, depois lixa d'água 120 → 150 → 220 → 600 → 1000. Ele passa um primer fino antes de lixar para enxergar o defeito.
- **Logo ou estampa em figura (decalque):** papel decalque branco 170 g A4 de jato de tinta, 2 demãos de verniz acrílico fosco, recortar, 30–40 s na água, aplicar com pinça e 1 demão de verniz por cima (Giftz 3D, `De0EEa8MPsN`).
- **Verniz turvo:** vem de umidade, demão grossa ou frio. Conserta com uma demão fina de verniz brilhante e depois refosca.
- Os 23 vídeos do grupo de impressão 3D (01–07/11, nota por vídeo e o que repete a skill): `references/videos-grupo-2026-11-07.md`. De 08/11 a 03/12 (49 vídeos): `references/videos-grupo-2026-12-04.md`.
- Pesquisa verificada sobre acabamento (o que vale e o que não vale): `references/acabamento-pesquisa.md` (gecko, 02/11) e `references/pesquisa-2026-11-verificada.md` (04/11).

## Formato da resposta

Primeira linha com o resultado (arquivo, tempo, peso) e o tipo de peça identificado com o sinal que decidiu, no máximo 5 itens e uma pergunta no fim. Números sempre do fatiador, nunca estimados de cabeça.
