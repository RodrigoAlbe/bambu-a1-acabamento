# Ajuste contra fio entre ilhas pequenas (QR, letras), provado nos cupons de 12/11: deslocamento de fábrica da A1
# (700 mm/s e 10.000 em vez dos 400/3.000 do a1_convert, que são para peça alta), o filamento das ilhas mais frio
# e o bico subindo em espiral (em "Auto Lift" ele subia em rampa em 174 de 181 saltos).
# Rodar depois do a1_convert.py e antes de fatiar. Exemplo de uso: um fatia.sh local que chama o ANTIFIO.
# uso: python3 antifio.py arquivo.3mf <nº do filamento das ilhas> <temperatura> [tipo de subida]
import sys, zipfile, json, shutil
f, n, temp = sys.argv[1], int(sys.argv[2]), sys.argv[3]; subida = sys.argv[4] if len(sys.argv) > 4 else None
assert n > 1, 'o filamento 1 dita a temperatura do G-code inicial: com ele mais frio, o primeiro rolo carregado imprime frio (medido em 12/11)'
zi = zipfile.ZipFile(f)
with zipfile.ZipFile(f + '.tmp', 'w', zipfile.ZIP_DEFLATED) as zo:
    for i in zi.infolist():
        b = zi.read(i.filename)
        if i.filename == 'Metadata/project_settings.config':
            c = json.loads(b); d = c['different_settings_to_system']
            # o app só mantém do projeto o que está nesta lista: [0] processo, [1..n] filamentos, [-1] impressora
            soma = lambda j, ks: d.__setitem__(j, ';'.join(sorted(set(filter(None, d[j].split(';'))) | set(ks))))
            c['travel_speed'], c['travel_acceleration'] = ['700'], ['10000']
            soma(0, ('travel_speed', 'travel_acceleration'))  # tipo=plana/relevo já gravam 700/10.000 e não listam a chave; listar de novo não muda nada
            for k in ('nozzle_temperature', 'nozzle_temperature_initial_layer'): c[k][n - 1] = temp
            soma(n, ('nozzle_temperature', 'nozzle_temperature_initial_layer'))
            if subida: assert c['z_hop_types'] == ['Auto Lift']; c['z_hop_types'] = [subida]; soma(len(d) - 1, ('z_hop_types',))
            b = json.dumps(c, indent=4, ensure_ascii=False).encode()
        zo.writestr(i, b)
shutil.move(f + '.tmp', f); print(f, 'antifio: deslocamento 700/10.000, filamento', n, 'a', temp, '°C,', subida or 'subida sem mudar')
