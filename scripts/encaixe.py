"""Checagem de encaixe entre duas peças manifold3d (tampa/corpo, lingueta, pino/furo).

Portado do mating.py de flowful-ai/cad-skill (MIT), que usa CadQuery.
A pré-visualização mostra cada peça sozinha e não diz se as duas colidem
ou chacoalham montadas. Monte a peça móvel na posição final e chame:

    from encaixe import checa_encaixe
    checa_encaixe(corpo, tampa_montada, folga=0.3, eixos=("x", "y"))

Passa só se (1) montadas não se cruzam e (2) deslocada folga + 0,1 mm em
cada eixo, nos dois sentidos, a peça bate na outra (ela trava, não fica solta).
Deixe fora o eixo que outra coisa segura (gravidade, parafuso, cola).
"""
from manifold3d import Manifold

_EIXOS = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}


class EncaixeErro(AssertionError):
    pass


def sobreposicao(a: Manifold, b: Manifold) -> float:
    """Volume em mm³ comum às duas peças (0 quando separadas)."""
    return (a ^ b).volume()


def checa_encaixe(fixa, movel, folga, eixos=("x", "y"), sonda=0.1, tol=1e-3, minimo=1.0):
    v = sobreposicao(fixa, movel)
    if v > tol:
        raise EncaixeErro(f"as peças colidem montadas ({v:.2f} mm³)")
    passo = folga + sonda
    for nome in eixos:
        ux, uy, uz = _EIXOS[nome]
        for s in (1, -1):
            if sobreposicao(fixa, movel.translate((s * passo * ux, s * passo * uy, s * passo * uz))) < minimo:
                raise EncaixeErro(f"sem trava em {'+' if s > 0 else '-'}{nome}: {passo:.2f} mm de folga não bate em nada, vai chacoalhar ou soltar")
    return v


if __name__ == "__main__":  # autoteste: furo Ø10, pino Ø9,4 (0,3 por lado) passa; Ø10,2 colide; Ø8 chacoalha
    from manifold3d import CrossSection
    bloco = Manifold.cube((20, 20, 10)).translate((-10, -10, 0)) - CrossSection.circle(5, 96).extrude(10)
    pino = lambda d: CrossSection.circle(d / 2, 96).extrude(10)
    checa_encaixe(bloco, pino(9.4), 0.3)
    for d in (10.2, 8.0):
        try:
            checa_encaixe(bloco, pino(d), 0.3); raise SystemExit(f"Ø{d} deveria falhar")
        except EncaixeErro as e:
            print(f"Ø{d}: {e}")
    print("autoteste ok")
