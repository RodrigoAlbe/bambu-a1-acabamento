# Mede o que vira teia: deslocamentos sem extrusão que passam sobre o vazio (fora da peça), por camada.
# "Dentro da peça" = dentro dos contornos de parede externa da camada (regra par-ímpar, então furo e miolo de bandeja contam como vazio).
# Salto sobre o preenchimento não conta: o fio fica escondido. Suporte conta como vazio: fio entre suporte e peça aparece.
# O bloco de timelapse (ida do cabeçote até a lateral a cada camada) só roda se o timelapse estiver ligado no envio: fica fora
# da conta e sai numa linha à parte. O G-code final também fica fora.
# uso: python3 teia.py <plate_N.gcode> [mínimo de mm no vazio por salto, padrão 5]
# shortcut: arco (G2/G3) vira reta até o ponto final e a grade é de 0,25 mm; trocar por polígono exato se o número decidir por menos de 10%.
import re, sys, math, collections
import numpy as np
from PIL import Image, ImageDraw, ImageChops

MINIMO = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
PX = 4  # pixels por mm
num = re.compile(r'([XYZEF])(-?\d*\.?\d+)')
x = y = 0.0; f = 0.0; feat = ''; camada = 0; recolheu = False
lacos, laco, saltos = [], [], []   # da camada atual
total = collections.Counter(); por_camada = []; vel = collections.Counter(); pulando = None; lapso = 0

def corta(l):
    # a costura em rampa fecha a volta passando de novo sobre o começo; sem cortar, a regra par-ímpar esvazia o trecho da rampa
    s = 0.0
    for k in range(1, len(l)):
        s += math.dist(l[k - 1], l[k])
        if s > 5 and math.dist(l[k], l[0]) < 0.6: return l[:k + 1]
    return l

def fecha_camada():
    if not saltos or not lacos: return
    lacos[:] = [corta(l) for l in lacos]
    pts = np.array([p for l in lacos for p in l]); lo = pts.min(0) - 2
    tam = tuple(int(v) for v in ((pts.max(0) + 2 - lo) * PX + 1))
    img = Image.new('1', tam, 0)
    for l in lacos:
        if len(l) < 3: continue
        t = Image.new('1', tam, 0); q = [((px - lo[0]) * PX, (py - lo[1]) * PX) for px, py in l]
        ImageDraw.Draw(t).polygon(q, fill=1); img = ImageChops.logical_xor(img, t)
    d = ImageDraw.Draw(img)
    for l in lacos: d.line([((px - lo[0]) * PX, (py - lo[1]) * PX) for px, py in l], fill=1, width=3)  # a parede em si é peça
    g = np.array(img); n = m = 0.0
    for x0, y0, x1, y1, r, v in saltos:
        k = max(2, int(math.hypot(x1 - x0, y1 - y0) * PX))
        i = np.clip(((np.linspace(y0, y1, k) - lo[1]) * PX).astype(int), -1, tam[1]); j = np.clip(((np.linspace(x0, x1, k) - lo[0]) * PX).astype(int), -1, tam[0])
        fora = (i < 0) | (j < 0) | (i >= tam[1]) | (j >= tam[0]); dentro = np.zeros(k, bool); dentro[~fora] = g[i[~fora], j[~fora]]
        ar = (~dentro).sum() / PX
        if ar >= MINIMO:
            n += 1; m += ar; total['saltos'] += 1; total['mm'] += ar; total['com_recolhimento'] += r; vel[v] += 1
    por_camada.append((n, m, camada))

for ln in open(sys.argv[1], errors='ignore'):
    if ln.startswith('; CHANGE_LAYER'):
        if laco: lacos.append(laco)
        fecha_camada(); camada += 1; lacos, laco, saltos = [], [], []
    elif ln.startswith('; FEATURE:'): feat = ln[10:].strip()
    elif ln.startswith('; SKIPTYPE: timelapse'): pulando = (x, y, f); lapso += 1
    elif ln.startswith('; SKIPPABLE_END') and pulando: x, y, f = pulando; pulando = None
    elif ln.startswith('; MACHINE_END_GCODE_START'): break
    if pulando: continue
    if not ln.startswith(('G1 ', 'G0 ', 'G2 ', 'G3 ')): continue
    d = dict(num.findall(ln.split(';')[0]))
    if 'F' in d: f = float(d['F'])
    e = float(d.get('E', 0)); nx = float(d.get('X', x)); ny = float(d.get('Y', y))
    if e < 0: recolheu = True
    if 'X' in d or 'Y' in d:
        if e > 0:
            recolheu = False
            if feat in ('Outer wall', 'Overhang wall'):
                if not laco: laco = [(x, y)]
                laco.append((nx, ny))
            elif laco: lacos.append(laco); laco = []
        else:
            if laco: lacos.append(laco); laco = []
            if camada > 1 and math.hypot(nx - x, ny - y) >= MINIMO: saltos.append((x, y, nx, ny, recolheu, round(f / 60)))
    x, y = nx, ny
if laco: lacos.append(laco)
fecha_camada()

n = total['saltos']
print(f"{sys.argv[1]}: {camada} camadas | saltos com ≥ {MINIMO:g} mm sobre o vazio: {n} ({n / max(camada, 1):.2f} por camada) | "
      f"{total['mm'] / 1000:.1f} m no vazio | com recolhimento antes: {total['com_recolhimento']} | velocidade mm/s: {vel.most_common(3)}")
if lapso: print(f'timelapse: se ligado no envio, o cabeçote vai até a lateral e volta em {lapso} camadas (2 saltos a mais por camada); desligue')
print('camadas com mais saltos (saltos, mm, camada):', [(int(a), round(b), c) for a, b, c in sorted(por_camada, reverse=True)[:3]])
