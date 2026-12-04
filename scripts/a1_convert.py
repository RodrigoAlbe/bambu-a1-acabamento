"""Converte um 3MF de qualquer impressora Bambu para A1 0.4 com perfil de acabamento.

uso: python3 a1_convert.py <camada> <origem.3mf> <saida.3mf> [cor1,cor2,...] [tipo=figura|plana|relevo|base] [chave=valor ...]
ex.: python3 a1_convert.py 0.08 dl/modelo.3mf modelo_a1.3mf '#00AE42' tipo=figura support_on_build_plate_only=1
     python3 a1_convert.py '0.20mm Standard' pote.3mf pote_a1.3mf '#FFFFFF' tipo=base enable_support=0
<camada>: só o número usa o perfil High Quality (0.08, 0.12, 0.16); nome inteiro para os outros ('0.20mm Standard').
tipo= escolhe a receita da forma da peça (scripts/tipo.py sugere; tabela no SKILL.md). Sem tipo= vale figura.
tipo=base não tem receita de forma: mantém as chaves de processo que o autor mudou e aceita o resto por chave=valor.

O que faz: base = project_settings de um projeto A1 salvo pela GUI (assets/), por cima o
processo "<camada>mm High Quality @BBL A1" resolvido pela cadeia `inherits` dos presets do
sistema, todos os slots = Generic PLA @BBL A1, o que vale sempre (SEMPRE) e a receita do tipo (TIPOS).
Geometria, pintura, placas e perfil de camada do 3MF de origem ficam intactos.
Por que não `--load-settings` do CLI: o merge sai quebrado (camada 0.2, start gcode G28 de outra impressora).
"""
import json, os, re, sys, zipfile

SYS = os.path.expanduser('~/Library/Application Support/BambuStudio/system/BBL/')
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'a1_base_project_settings.json')
SKIP = {'name', 'inherits', 'from', 'instantiation', 'setting_id', 'compatible_printers',
        'compatible_printers_condition', 'description', 'type', 'filament_id'}
FIL_PREFIX = ('filament_', 'nozzle_temperature', 'hot_plate', 'textured_plate', 'cool_plate', 'eng_plate',
              'supertack', 'fan_', 'slow_down', 'overhang_fan', 'close_fan', 'additional_cooling', 'reduce_fan',
              'full_fan', 'temperature_vitrification', 'required_nozzle_HRC', 'pressure_advance',
              'enable_pressure_advance', 'activate_air', 'during_print_exhaust', 'complete_print_exhaust',
              'chamber_temp', 'default_filament_colour', 'nozzle_temperature_range')
# Vale em qualquer peça: é da máquina e do padrão de qualidade (10/11/2026), não da forma.
# Viagem <= 400 mm/s e acelerações <= 3000: guia da Bambu p/ A1, a mesa que se move derruba peça alta/estreita (08/11/2026).
# Parede externa a 2000, como nos perfis High Quality da A1: o 0.20 Standard deixava 5000, a maior aceleração da peça na face à vista (29/11).
# Sobrescreve o valor do autor no tipo=base.
SEMPRE = {'seam_position': 'back', 'reduce_crossing_wall': '1', 'resolution': '0.002',
          'travel_speed': '400', 'travel_acceleration': '3000', 'default_acceleration': '3000', 'outer_wall_acceleration': '2000',
          'slice_closing_radius': '0.002'}  # com resolution 0,002 aparecem argola, dente e fio de cabelo (KostaWorks, A1+Frostbite); mesmo tempo no Bulbasaur
# Torre só nas camadas com troca (Pix: 1,69 -> 0,66 cm3, 18/11). Fora do SEMPRE desde 20/11: o fatiador recusou a posição da torre no gecko e no cupom.
TORRE_CURTA = {'wipe_tower_no_sparse_layers': '1'}
LENTO = {'top_surface_speed': '20', 'top_surface_acceleration': '800'}  # topo à vista; em face escondida custa tempo à toa (+1 h numa moldura, 11/11)
OCO = {'sparse_infill_pattern': 'gyroid', 'sparse_infill_density': '10%'}  # peça de enfeite; em casca de luz ou peça de carga não vale
RAPIDO = {'travel_speed': '700', 'travel_acceleration': '10000'}  # peça baixa e larga não tomba, e viagem lenta puxa fio (12/11)
# Muda com a forma da peça. Por que cada valor: tabela "Tipo de peça" e "Ajuste pela característica da peça" no SKILL.md.
# Figura (20/11): o esquema impresso no grupo do Pequeno Príncipe em 10/11 ("ficou perfeito"): híbrida, interface maciça
# de 8, XY 1,5. Z 0,16 (lá foi 0,12): A/B do Charizard na A1. A orgânica não põe interface em curva e o tronco dela quebrou (rosa, 13/11).
SUPORTE_FIGURA = {'enable_support': '1', 'support_type': 'tree(auto)', 'support_style': 'tree_hybrid',
                  'support_object_xy_distance': '1.5',
                  'support_threshold_angle': '30', 'support_top_z_distance': '0.16', 'support_bottom_z_distance': '0.16',
                  'support_interface_top_layers': '8', 'support_interface_spacing': '0',
                  'tree_support_branch_diameter_angle': '2', 'raft_first_layer_expansion': '5'}
# tipo=base com suporte ligado: interface do reel Df9sAypho7a (teto plano sai inteiro e liso); chave do autor ou chave=valor ganha
SUPORTE_RETO = {'support_interface_top_layers': '3', 'support_interface_spacing': '0.1',
                'support_interface_pattern': 'rectilinear', 'support_object_xy_distance': '0.5'}
# Costura escondida (regra de 28/11, todo projeto). Com canto, 'aligned' põe a costura no canto côncavo: no pote com bico,
# 160 de 160 camadas na junção do bico, contra 0 com 'back'. Sem canto (cilindro), a rampa só em contorno liso disfarça
# (seam_slope_conditional do perfil). Figura fica no 'back' do SEMPRE: rosto pra frente, costura na nuca.
# Rampa de 20 mm, início em 0 e folga 2: MakerWorld 211686 (140+ testes) e 2163871 (Bambu Studio); o padrão da A1 é 10 mm e 10%.
COSTURA = {'seam_position': 'aligned', 'seam_slope_type': 'external', 'override_filament_scarf_seam_setting': '1',
           'seam_slope_min_length': '20', 'seam_slope_start_height': '0', 'seam_slope_gap': '2'}
TIPOS = {
    'figura': {**SUPORTE_FIGURA, **OCO, **LENTO},
    # chaveiro, placa lisa, base: topo plano passado a ferro; frente (virada pra mesa) com 1ª camada lenta e parede externa primeiro (A/B em dado, 3D Max Builds)
    'plana': {'enable_support': '0', 'ironing_type': 'top', 'wall_sequence': 'outer wall/inner wall',
              'initial_layer_speed': '25', 'initial_layer_infill_speed': '30', **OCO, **RAPIDO},
    'relevo': {'enable_support': '0', **OCO, **LENTO, **RAPIDO, **TORRE_CURTA},  # chapada com cores lado a lado na mesma camada (placa de Pix)
    'base': {**COSTURA},  # sem receita de forma: valem as chaves de processo que o autor mudou de propósito (abaixo) e o que vier por chave=valor
}


def preset(kind, name):
    chain = []
    while name:
        d = json.load(open(f'{SYS}{kind}/{name}.json')); chain.append(d); name = d.get('inherits')
    out = {}
    for d in reversed(chain): out.update(d)
    return out


layer, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
cores = sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] else ['#FFFFFF']
extra = dict(a.split('=', 1) for a in sys.argv[5:])
assumido = '' if 'tipo' in extra else ' (ASSUMIDO: faltou tipo=)'
tipo = extra.pop('tipo', 'figura')
if tipo not in TIPOS: sys.exit(f'tipo={tipo} não existe; use um de: {", ".join(TIPOS)}')
perfil = layer if 'mm' in layer else f'{layer}mm High Quality'
if not os.path.exists(f'{SYS}process/{perfil} @BBL A1.json'):
    sys.exit(f'perfil "{perfil} @BBL A1" não existe; use um de: ' + ', '.join(
        sorted(f[:-len(' @BBL A1.json')] for f in os.listdir(SYS + 'process') if f.endswith(' @BBL A1.json'))))

proc = preset('process', f'{perfil} @BBL A1')
d = json.load(open(BASE))
d.update({k: v for k, v in proc.items() if k not in SKIP})
n = len(d['filament_settings_id'])
for k, v in list(d.items()):
    if k.startswith(FIL_PREFIX) and isinstance(v, list) and len(v) == n:
        d[k] = [v[0]] * n  # slot 0 da base = Generic PLA @BBL A1
d['filament_colour'] = (cores * n)[:n]
# Mesa BIQU CryoGrip Pro Frostbite: BIQU diz PLA 30 °C / PETG 50 °C e mapeia a placa como a
# "Low Temperature/Cool Plate" da Bambu. Cool Plate também tira o G29.1 Z-0.02 que a A1 só usa na Textured PEI.
d['curr_bed_type'] = 'Cool Plate'
# 45 °C (padrão de 10/11/2026): 30 é o mínimo da BIQU e figura pequena soltou (08/11); donos relatam soltar a ~33 °C.
# Em todo tipo de mesa: quem escolhe a mesa é o app, não o curr_bed_type, e a lua saiu a 65 °C (08/11).
mesa = [k for k in d if re.fullmatch(r'\w+_plate_temp(_initial_layer)?', k)]
for k in mesa: d[k] = ['45'] * n
# Sem a musiquinha de início e fim.
for k in ('machine_start_gcode', 'machine_end_gcode'): d[k] = re.sub(r'M1006 S1\n(?:M1006[^\n]*\n)*?M1006 W\n', '', d[k])
assert mesa and 'M1006' not in json.dumps(d), 'mesa ou som: o project_settings base mudou de formato'
d['print_settings_id'] = f'{perfil} @BBL A1'
# Purga do autor: a da base é de outro projeto (no boneco de neve, preto->branco caía de 650 para 128 e mancharia o branco).
# shortcut: a matriz é a das cores do autor; troca de cor muito mais clara (laranja->amarelo) pede ajuste à mão.
srcd = json.loads(zipfile.ZipFile(src).read('Metadata/project_settings.config'))
if len(srcd.get('flush_volumes_matrix', [])) == n * n:
    d['flush_volumes_matrix'] = srcd['flush_volumes_matrix']
    d['flush_multiplier'] = srcd.get('flush_multiplier', d.get('flush_multiplier'))
solto = lambda v: v[0] if isinstance(v, list) else v
# tipo=base: sem receita nossa, quem sabe da peça é o autor (paredes, preenchimento, gerador de parede). A camada segue o <camada> pedido.
autor = {k: str(solto(srcd[k])) for k in (srcd.get('different_settings_to_system') or [''])[0].split(';')
         if tipo == 'base' and k in proc and k in srcd and k != 'layer_height'}
over = {**autor, **SEMPRE, **TIPOS[tipo], **extra}
if tipo == 'base' and over.get('enable_support') == '1': over = {**SUPORTE_RETO, **over}
for k, v in over.items(): d[k] = [v] * len(d[k]) if isinstance(d.get(k), list) else v  # velocidade e aceleração são listas no perfil
# chave de filamento (ex.: slow_down_layer_time) só fica no app se estiver na lista do filamento, não na do processo
fil = sorted(set(mesa) | {k for k in extra if k.startswith(FIL_PREFIX)})
diff = [k for k in sorted(over) if str(solto(proc.get(k))) != over[k] and k not in fil]
# O app só mantém do projeto o que está nesta lista: [processo, filamento 1..n, máquina]
d['different_settings_to_system'] = [';'.join(diff)] + [';'.join(fil)] * n + ['machine_end_gcode;machine_start_gcode']

zin = zipfile.ZipFile(src)
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
    for it in zin.infolist():
        if it.filename.endswith(('.gcode', '.gcode.md5')):
            continue  # G-code antigo é da outra impressora
        if tipo == 'figura' and it.filename == 'Metadata/layer_heights_profile.txt':
            print('camada variável do autor descartada: figura sai em camada uniforme (gere outra com adaptive.py se a peça pedir)')
            continue  # a orgânica recusava e avisava; a híbrida aceita calada, e na gecko a do autor deixou anéis no topo
        data = zin.read(it.filename)
        if it.filename == 'Metadata/project_settings.config':
            data = json.dumps(d, indent=4, ensure_ascii=False).encode()
        z.writestr(it, data)
print(dst, f'tipo={tipo}{assumido}, {perfil}, overrides fora do preset:', diff)
if autor: print('chaves do autor mantidas:', autor)
