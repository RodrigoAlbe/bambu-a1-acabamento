"""Monta um projeto Bambu de várias placas a partir de STLs do nosso CAD, com o arrumar do próprio Studio.

uso: python3 monta_placas.py saida.3mf <margem_mm> peca1.stl peca2.stl ...
Depois: a1_convert.py (perfil) e slice_report.sh SEM --arrange (as posições já ficam gravadas no 3MF).

Usa a skill bambu-3mf-export (m-esm): cada peça entra numa placa, o CLI do Studio arruma (só gira em Z,
nunca inclina) e o projeto é regravado. <margem_mm> reserva vão: o arrumar puro deixa ~2 mm entre peças,
e 2,4 mm já deu fiapo e peça arrastando a outra (17/11). Margem 8 -> ~18 mm de vão (medido).
shortcut: peça com lado > 256 - 2*margem não cabe com a margem e o script para; baixe a margem para ela.
Precisa de shapely no user site (pip install --user --break-system-packages shapely).
"""
import itertools, os, sys
import numpy as np, trimesh, manifold3d as M

sys.path.insert(0, os.path.expanduser('~/.claude/skills/bambu-3mf-export/scripts'))
from bambu3mf import write_bambu_3mf
from bambu_autopack import packed_plates

out, margem, stls = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
nomes = [os.path.splitext(os.path.basename(f))[0] for f in stls]
write_bambu_3mf(out, [{"name": n, "parts": [{"name": n, "mesh": trimesh.load(f), "pos": (0, 0), "obj_settings": {}}]}
                      for n, f in zip(nomes, stls)], {})
r = packed_plates(out, brim=margem, deliberate=("*",))  # deliberate *: para se o Studio inclinar alguma peça
placas = [{"name": " + ".join(p["name"] for p in ps), "parts": [{**p, "obj_settings": {}} for p in ps]} for ps in r["plates"]]
write_bambu_3mf(out, placas, {})

def pegada(m):
    return M.Manifold(M.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32))).project()

def vao(a, b):  # menor distância entre as silhuetas, por busca binária no offset
    pa, pb, lo, hi = pegada(a), pegada(b), 0.0, 100.0
    for _ in range(20):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if (pa.offset(mid) ^ pb).area() > 1e-3 else (mid, hi)
    return lo

for i, ps in enumerate(r["plates"], 1):
    vs = [vao(a["mesh"], b["mesh"]) for a, b in itertools.combinations(ps, 2)]
    print(f"placa {i}: {', '.join(p['name'] for p in ps)}" + (f" | menor vão {min(vs):.1f} mm" if vs else ""))
assert sum(len(ps) for ps in r["plates"]) == len(stls), "peça sumiu na arrumação"
print(f"{out}: {len(stls)} peças em {len(placas)} placas")
