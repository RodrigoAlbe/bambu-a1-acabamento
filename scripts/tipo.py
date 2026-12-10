"""Mede a forma de cada objeto de um 3MF e sugere o tipo= do a1_convert.py.

uso: python3 tipo.py arquivo.3mf
A sugestão é um palpite por limiar: confira com o Metadata/plate_1.png e com a tabela "Tipo de peça" do SKILL.md.
Mede a peça na orientação em que está no arquivo; se for girar, gire antes.
"""
import re, sys, zipfile
import numpy as np

z = zipfile.ZipFile(sys.argv[1])
root = z.read('3D/3dmodel.model').decode()
cfg = z.read('Metadata/model_settings.config').decode() if 'Metadata/model_settings.config' in z.namelist() else ''
attr = lambda tag, k: (re.search(rf'[\s<]{k}="([^"]*)"', tag) or [None, None])[1]
T = lambda s: np.array((s or '1 0 0 0 1 0 0 0 1 0 0 0').split(), float).reshape(4, 3)  # 3MF: v' = v·M + t
OBJ = r'<object id="(\d+)"[^>]*>(.*?)</object>'
MM = {'micron': .001, 'centimeter': 10, 'inch': 25.4, 'foot': 304.8, 'meter': 1000}.get(attr(root[:2000], 'unit'), 1)  # 3MF de outro programa


def malha(body):
    v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', body), float)
    f = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', body), int)
    return v[f] * MM


arquivos, corpo = {}, dict(re.findall(OBJ, root, re.S))
for item in re.findall(r'<item [^>]*>', root):
    oid, M = attr(item, 'objectid'), T(attr(item, 'transform')); M[3] *= MM
    comps = re.findall(r'<component [^>]*>', corpo[oid])
    oc = re.search(rf'<object id="{oid}">(.*?)</object>', cfg, re.S)
    nome = attr(oc[1], 'value') if oc else oid
    # no model_settings, <part id> é o objectid do componente; parte sem extrusor herda o do objeto
    cab = re.search(r'key="extruder" value="(\d+)"', oc[1].split('<part')[0]) if oc else None
    info = {i: (sub, (re.search(r'key="extruder" value="(\d+)"', b) or cab or [0, '1'])[1])
            for i, sub, b in re.findall(r'<part id="(\d+)" subtype="(\w+)"[^>]*>(.*?)</part>', oc[1] if oc else '', re.S)}
    partes, ext, pintado = [], [], False  # uma malha por parte que imprime, já na posição da mesa
    for c in comps:
        p, cid = (attr(c, 'p:path') or '').lstrip('/'), attr(c, 'objectid')
        if p not in arquivos: arquivos[p] = dict(re.findall(OBJ, z.read(p).decode(), re.S)) if p else corpo  # sem caminho: malha no próprio 3dmodel.model
        sub, e = info.get(cid, ('normal_part', '1'))
        if sub != 'normal_part': continue  # modificador, parte negativa e bloqueador de suporte não são peça
        m = T(attr(c, 'transform'))
        partes.append((malha(arquivos[p][cid]) @ m[:3] + m[3]) @ M[:3] + M[3]); ext.append(e)
        pintado |= 'paint_color' in arquivos[p][cid]
    if not comps: partes, ext = [malha(corpo[oid]) @ M[:3] + M[3]], ['1']  # 3MF de outro programa: malha direto no objeto

    t = np.concatenate(partes)
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); a = np.linalg.norm(n, axis=1) / 2
    nz = n[:, 2] / np.maximum(2 * a, 1e-12); A = a.sum()
    lo = t.reshape(-1, 3).min(0); dx, dy, dz = t.reshape(-1, 3).max(0) - lo
    zc = t[:, :, 2].mean(1) - lo[2]
    contato = a[(nz < -0.99) & (zc < 0.05)].sum()            # face pousada na mesa
    vol = abs(np.einsum('ij,ij->i', t[:, 0], np.cross(t[:, 1], t[:, 2])).sum()) / 6
    raso = a[(nz > 0.5) & (nz < 0.99)].sum() / A              # topo curvo quase horizontal: onde a linha de camada aparece
    reta = a[(abs(nz) < 0.1) | (abs(nz) >= 0.99)].sum() / A   # parede vertical ou face plana
    ar = a[(nz < -0.866) & (zc > 0.3)].sum() / A              # face a menos de 30° da horizontal, fora da mesa: pede suporte
    esp = 2 * vol / A                                         # espessura média: casca fina dá poucos mm
    esbelta = dz / np.sqrt(contato) if contato > 1 else float('inf')
    # cores na mesma camada: partes de extrusores diferentes que dividem a mesma faixa de altura
    faixa = [(e, p[:, :, 2].min(), p[:, :, 2].max()) for e, p in zip(ext, partes)]
    lado = pintado or any(e1 != e2 and min(b1, b2) - max(a1, a2) > 0.3 for e1, a1, b1 in faixa for e2, a2, b2 in faixa)

    # limiares ajustados em 13/11/2026 em 31 objetos de projetos anteriores (figura 26–30% de topo curvo + no ar, placa 0%, casca de 1,2–1,8 mm)
    if dz < 0.15 * max(dx, dy) and reta > 0.85: tipo = 'relevo' if lado else 'plana'
    elif esp < 2.2 and reta <= 0.85 and max(dx, dy, dz) > 100: tipo = 'base  (casca fina: se a luz atravessa, seção Luminária)'  # peça fina de figura (asa, casco) dá 2,7–2,9
    elif raso + ar > 0.15: tipo = 'figura'
    elif reta > 0.85: tipo = 'base  (parede reta: 0,20 e sem suporte)'
    else: tipo = 'base  (sem receita testada: avise)'
    avisos = [s for s, c in (('alta e estreita: brim outer_only 8 mm, gap 0.12 (PETG: 0)', esbelta > 1.5),
                             # shortcut: limiar dos 2 casos que levantaram (144 e 215 mm, PLA); baixar se uma placa menor levantar
                             ('placa grande e chata: as pontas levantam sem aba; brim outer_only 8 mm, gap 0.12', dz < 0.15 * max(dx, dy) and max(dx, dy) >= 140),
                             (f'{len(set(ext))} cores' + (' lado a lado na mesma camada: torre de limpeza' if lado else ''), len(set(ext)) > 1),
                             ('pintada por triângulo (paint_color): conta como cores na mesma camada', pintado)) if c]
    print(f'{nome}: {dx:.0f} × {dy:.0f} × {dz:.0f} mm | contato {contato:.0f} mm², altura/√contato {esbelta:.1f} | '
          f'topo curvo {raso:.0%}, no ar {ar:.0%}, reto/plano {reta:.0%}, espessura média {esp:.1f} mm')
    print(f'  sugestão: tipo={tipo}' + ''.join(f'\n  atenção: {s}' for s in avisos))
