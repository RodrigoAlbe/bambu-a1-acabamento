# Peça de uma cor só virando kit por cor: insertos com encaixe (Hugo Lopes 3D)

Fonte: https://www.youtube.com/watch?v=mBXtaelxfzM (21:08, publicado em 07/03/2026; Fusion 360 + Blender + Bambu Studio). Fala lida inteira e tela lida em 1080p nos comandos (2:18, 2:42, 9:05, 16:28, 19:10, 20:15) em 20/11/2026.

## Quando usar
Modelo baixado inteiro de uma cor e você quer um detalhe de outra cor (olho, pupila, focinho) sem AMS ou sem purga: o detalhe vira um inserto que entra num rebaixo da peça e é colado. Se o modelo já tem versão multipart, use a versão pronta.

## Passo a passo dele
1. **Escala primeiro.** Mude o tamanho da peça antes de criar os encaixes (ele ampliou 250%). Escalar depois escala a folga junto.
2. **Separar a área de cada cor (Fusion, aba Malha):** Gerar grupos de faces, tipo Fast. Com 25° pegou só as orelhas; com **6°** separou íris e pupila. Comece em 25 e desça até a área sair. Depois Modificar → Separar as faces de cada cor e exporte cada uma como STL (Salvar como malha).
3. **Dar volume (Blender):** importe a superfície, Tab, **C** (seleção em círculo) em todos os vértices, dos dois lados (Esc + Shift e rodinha para mover a vista). **E** e logo **Y**: a extrusão sai reta, no eixo em que o inserto vai entrar, todos paralelos. Exagere a profundidade. Se a superfície ficou aberta atrás, importe de novo a superfície original no mesmo lugar e exporte as duas juntas.
4. **Profundidade igual:** um cubo atravessando os insertos na profundidade que você quer. Booleana com o cubo para cortar a sobra (no Fusion: Reparar → Wrap antes).
5. **Rebaixo na peça:** Booleana Diferença da peça com os insertos, **mantendo os insertos** (são as peças a imprimir). No Fusion (Combinar, Cortar, Manter ferramentas) levou **duas horas**; no Blender a Booleana é rápida. Faça no Blender.
6. **Imprimir:** sem AMS, uma placa por cor. No Bambu Studio, em **Processar → Objetos**, selecione o inserto → Qualidade → Precisão → **Compensação de contorno XY** (`xy_contour_compensation`).

## Folga impressa (o mais útil)
- Na tela ele digitou −0,03 e imprimiu: o olho entrou, mas na pressão; não sobrou espaço para a cola.
- Corrigiu no vídeo para **−0,3** (diz que 0,2 às vezes basta) e imprimiu de novo: entra fácil e cabe uma gota de cola.

## Regra da skill (decidido em 20/11)
- **Inserto colado** (com CA em gel): `xy_contour_compensation=-0.3` só no inserto (Processar → Objetos), com o rebaixo do mesmo tamanho do inserto (folga zero no desenho). Vem da impressão do vídeo.
- **Inserto de pressão, sem cola:** folga lateral de 0,10–0,15 por face, fundo encostado, como nos kits do MakerWorld medidos em 11/11 (memória `kit-por-cor-medir-kits-reais`). Plugue maior (pescoço): 0,20–0,30.
- A folga é da impressora, não do tamanho da peça: não escala com o boneco.
- Extrusão sempre num eixo só (o de encaixe). Extrusão livre, pela normal, abre em leque e o inserto não entra.
