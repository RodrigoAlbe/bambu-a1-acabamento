# Peça mecânica por script: suporte de celular (MakerWorld 1052740), 17–18/11/2026

Código em uma pasta local do autor. Tudo em manifold3d + trimesh, rodando com `/opt/homebrew/bin/python3.14`.

## Linha do tempo do que falhou

| Versão | Ideia | Resultado |
|---|---|---|
| Original | `Arm_Bolt` rosqueia 5 mm na orelha, com ~0,45 mm de engate | espana; braço cai |
| Juntas v1 | parafuso passante + porca, rosca 2,5 × 1,0 a 45° | rosca boa, mas o braço ainda escorrega liso com força: o dente de 0,5 mm não engata, então segura só por atrito |
| Borboleta | asa r 19 (1,8× o braço de alavanca do botão) | impresso e "deu certo" (17/11) |
| Rótula v1 | bola 20 mm em pinça de 6 dedos, anel cônico | solta: o anel desce só 3 mm, fecha 0,55 mm e os dedos flexionam |
| Rótula v2 | bola 26 mm, tampa rosqueada aperta contra o copo | só no CAD; o autor pediu garantia em vez de atrito |
| Cabeça v3 | dois eixos com dente Hirth (giro 360° + inclinação ±120°, passos de 15°) | 1º desenho: a tampa não entrava (furo r 6,5 menor que a aba e o flange do giro). Refeito com furo r 12 e flange r 14 |

## Dente Hirth que funcionou no CAD (`cabeca.py: dentes()`)

- Altura do dente = r · sin(π/N); cristas em +h/2 e vales em −h/2. Os flancos ficam em planos pelo eixo, então a face par é a mesma peça virada 180° em x e girada meio dente.
- Crista aparada 15% (plana em ±0,15 do meio dente): o encosto fica no flanco, não na ponta.
- Malha polar única: anel de ângulos crescentes (crista−, vale, crista+), 4 vértices por ângulo (topo e fundo em r_in e r_out), quads em topo, parede de fora, parede de dentro e fundo.
- Checagens: encaixe sem colisão (+0,03 mm); meio dente girado colide (trava); levantado pelo engate (1 − 2·0,15)·h_max + 0,05 gira livre.
- N = 24, r 6–13,7 no giro: engate de 1,25 mm. Inclinação r 5,6–9,6: 0,88 mm.

## Folgas e números que passaram no CAD

- Rosca externa/interna: passo 2,5, filete 1,0, folga radial 0,25. A tampa precisa de ≥1,5 mm de reserva entre encostar e bater no fim.
- Furo de pivô: r 5,35 sobre a parte lisa r 4,8. Quem centra é o dente; com 0,2 de folga o dente não assenta.
- Parafusos da Back: os furos ficam em r 21,7 do centro e a cabeça começa em r ≥ 18,9. Peça mais larga que isso tem de ficar ≥ 4 mm acima da placa, inclusive no fim do aperto.

## Ainda sem prova impressa

A cabeça v3 inteira, a rótula v2 e a resistência das peças. Não foi feito FEA. O giro imprime em pé, com 36 mm de altura sobre uma gota pequena, com brim de 8 mm.

## Giro tombou na placa 2 (18/11)

- `cabeca_giro` impresso girado 180° (dentes pra cima), apoiado na beirada da argola: contato de 55,9 mm² (6,5 × 8,6 mm), altura de 36,1 mm, altura/√área 4,83. A área por altura: 100 mm² a z 5, 72 a z 10, 129 a z 25, 409 a z 30 e 531 a z 35. Ou seja, o peso fica todo em cima.
- Com brim de 8 mm, em modo por camada, junto com outras 5 peças: soltou, virou espaguete, e o plástico queimado no bico caiu sobre a Base.
- Reimpressão (`giro_a1.3mf`): 0,20, 100%, árvore híbrida só a partir da mesa, ângulo 50. Fatiador: 59 min, 11,9 g, suporte de z 0 a 31,4, base do suporte com 40 × 30 mm. Sem impressão ainda.
- Diagnóstico errado no primeiro olhar: culpei o parafuso (alto e fino) sem medir as outras peças da placa.
