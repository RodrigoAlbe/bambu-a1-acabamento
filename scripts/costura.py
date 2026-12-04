"""Onde cai a costura de cada peça, lida no G-code: a volta de parede externa maior de cada camada.
uso: python3 costura.py <plate_N.gcode>
Ângulo a partir do centro da peça, visto de cima: 90 = fundo da mesa (+y, onde o 'back' põe), 0 = direita (+x),
180 = esquerda, 270 = frente. "canto" = a parede vira mais de 30° na costura (fica escondida no canto);
"rampa" = scarf seam ativo (Z sobe dentro da volta). "saliência" = ponto mais longe do centro (bico, aba).
Só a volta que cerca a maior área conta: furos e rasgos também são "Outer wall" e sempre começam em canto."""
import re, sys, math
from collections import defaultdict

NUM = re.compile(r'([XYZE])(-?[\d.]+)')
voltas = []                                    # (objeto, z, pontos, rampa)
x = y = z = 0.0; obj = 'único'; feat = ''; cur = None; cam = 0.0   # o G-code só rotula objeto quando a placa tem mais de um
for ln in open(sys.argv[1]):
    if ln.startswith('; start printing object'): obj = ln.rsplit(':', 1)[1].strip()
    if ln.startswith('; Z_HEIGHT:'): cam = float(ln.split(':')[1])   # a rampa mexe no Z; a camada vem do marcador
    if ln.startswith('; FEATURE:'):
        feat = ln[10:].strip()
        if cur: voltas.append(cur); cur = None
        continue
    if not ln.startswith(('G1 ', 'G0 ', 'G2 ', 'G3 ')): continue
    v = dict(NUM.findall(ln.split(';')[0]))
    nx, ny, nz = float(v.get('X', x)), float(v.get('Y', y)), float(v.get('Z', z))
    ext = float(v.get('E', 0)) > 0 and ('X' in v or 'Y' in v)
    if feat == 'Outer wall' and ext:
        if cur is None: cur = [obj, cam, [(x, y)], False, nz]
        cur[2].append((nx, ny)); cur[3] |= nz != cur[4]
    elif cur and ('X' in v or 'Y' in v or float(v.get('E', 0)) < 0):
        voltas.append(cur); cur = None
    elif cur and 'Z' in v: cur[3] = True
    x, y, z = nx, ny, nz
if cur: voltas.append(cur)

def area(p): return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2
maior = {}
for o, zz, p, r, _ in voltas:
    k = (o, round(zz, 2))
    if k not in maior or area(p) > area(maior[k][0]): maior[k] = (p, r)   # a que cerca as outras; por comprimento, nervura ganhava
porobj = defaultdict(list)
for (o, zz), (p, r) in sorted(maior.items()): porobj[o].append((zz, p, r))

def giro(p):                                   # quanto a parede vira na costura, olhando 1,5 mm para cada lado
    s = p[0]; f = next((q for q in p[1:] if math.dist(q, s) >= 1.5), None)
    k = min(range(len(p) // 2, len(p)), key=lambda i: math.dist(p[i], s))
    b = next((p[i] for i in range(k, 0, -1) if math.dist(p[i], s) >= 1.5), None)
    if not f or not b: return 0.0
    a1, a2 = math.atan2(s[1] - b[1], s[0] - b[0]), math.atan2(f[1] - s[1], f[0] - s[0])
    return abs((math.degrees(a2 - a1) + 180) % 360 - 180)

for o, cam in porobj.items():
    xs = [q[0] for _, p, _ in cam for q in p]; ys = [q[1] for _, p, _ in cam for q in p]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    ang = [math.degrees(math.atan2(p[0][1] - cy, p[0][0] - cx)) % 360 for _, p, _ in cam]
    canto = sum(giro(p) > 30 for _, p, _ in cam); rampa = sum(r for _, _, r in cam)
    zm, pm, _ = cam[len(cam) // 2]
    sal = max(pm, key=lambda q: math.dist(q, (cx, cy)))
    rs = sorted(math.dist(q, (cx, cy)) for q in pm)
    onde = f'saliência a {math.degrees(math.atan2(sal[1] - cy, sal[0] - cx)) % 360:.0f}°' if rs[-1] - rs[len(rs) // 2] > 1 else 'sem saliência'
    hist = defaultdict(int)
    for a in ang: hist[int(a // 15) * 15] += 1
    top = ', '.join(f'{a}–{a + 15}°: {n}' for a, n in sorted(hist.items(), key=lambda t: -t[1])[:3])
    print(f'objeto {o}: {len(cam)} camadas (z {cam[0][0]}–{cam[-1][0]}), costura em {top}; '
          f'{canto} em canto, {rampa} com rampa; {onde}')
