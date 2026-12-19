# -*- coding: utf-8 -*-
"""Programacao dos 3 meses: artes (JPG), planilhas por mes, pagina dia a dia e roteiros dos meses 2 e 3.
Uso na raiz do projeto:
  python marketing/explosion/gerar_programacao.py            (tudo)
  python marketing/explosion/gerar_programacao.py --sem-artes (so paginas e planilhas)"""
import io, os, re, sys, csv, json, html, datetime, tempfile, subprocess, pathlib

AQUI = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(AQUI))
ARTES = os.path.join(ROOT, 'calendario', 'artes')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
sys.path.insert(0, AQUI)
import conteudo_meses as M
import tecnicas as T
import feeds_novos as FN
import marca as MK
import reels_mes1 as RM
import legendas_carrosseis as LG

# reaproveita os dados do mes 1 sem rodar o outro gerador
_src = io.open(os.path.join(AQUI, 'gerar_conteudo.py'), encoding='utf-8').read().split('\nmain()\n')[0]
G1 = {'__file__': os.path.join(AQUI, 'gerar_conteudo.py'), '__name__': 'mes1'}
exec(compile(_src, 'gerar_conteudo.py', 'exec'), G1)

# as legendas nao levam aviso (decisao de 18/12/2026); este padrao limpa o que ainda vem das fontes
AVISO = re.compile(r'[ \t]*\bConteúdo educativo(, sem promessa (de cura|milagrosa)|[.,] [Nn]ão substitui avaliação profissional)?\.')


def sem_aviso(texto):
    return re.sub(r'\n{3,}', '\n\n', AVISO.sub('', texto)).strip()
TAGS = '#saudeintestinal #intestino #educacaoemsaude #habitossaudaveis #terapeutaluismanoel'
T50 = ['0–5s', '5–20s', '20–38s', '38–50s']
T30 = ['0–7s', '7–20s', '20–30s']
SEM = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom']
SEML = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
MESES = {'2026-12': 'Dezembro 2026', '2027-01': 'Janeiro 2027', '2027-02': 'Fevereiro 2027', '2027-03': 'Março 2027'}
FASES = {1: 'Descobrir', 2: 'Mudar a consciência', 3: 'Convidar'}


def leg(*partes):
    return '\n\n'.join([p.strip() for p in partes if p.strip()] + [TAGS])


def video(titulo, falas, legenda, redes, curto):
    ig = 'IG Stories' if curto else 'IG Reels'
    return {'tipo': 'curto' if curto else 'reels', 'nome': 'Story' if curto else 'Reels', 'formato': '1080×1920',
            'hora': '19:00' if curto else '18:00', 'redes': [ig] + redes, 'titulo': titulo,
            'falas': [list(x) for x in zip(T30 if curto else T50, falas)], 'legenda': legenda}


def carrossel(titulo, laminas, legenda):
    return {'tipo': 'carrossel', 'nome': 'Carrossel', 'formato': '1080×1440', 'hora': '12:00', 'redes': ['IG Feed', 'TikTok (fotos)'],
            'titulo': titulo, 'laminas': laminas, 'legenda': legenda}


def feed(titulo, apoio, legenda):
    return {'tipo': 'feed', 'nome': 'Feed', 'formato': '1080×1440', 'hora': '12:00', 'redes': ['IG Feed'],
            'titulo': titulo, 'apoio': apoio, 'legenda': legenda}


def mes1():
    r = [G1['ABERTURA']] + G1['roteiros']()
    por = {x['id']: x for x in r}
    dias = []
    for n, (data, dia, sem, fmt, ref, obs) in enumerate(G1['DIAS'], 1):
        d, m = data.split('/')
        iso = '%s-%s-%s' % ('2027' if m == '01' else '2026', m, d)
        itens = []
        if fmt == G1['R']:
            x = por[ref]
            if ref == 'Abertura':
                falas, legenda = x['falas'], x['legenda']
            else:
                fala, extra = G1['CTA'][x['tipo']]
                base = re.sub(r'\s*(Link na bio\.|Live Desparasitação[^.]*\.)', '', x['legenda']).strip()
                falas = x['falas'][:-1] + [['', fala]]
                legenda = base + ' ' + extra
            legenda = sem_aviso(legenda)
            v = video(x['titulo'], [f[1] for f in falas], leg(legenda), ['TikTok', 'YouTube Shorts'], False)
            v['falas'] = [[f[0].split('·')[0].strip() or T50[-1], g[1]] for f, g in zip(x['falas'], falas)]
            itens.append(v)
        elif fmt == G1['C']:
            # dia de carrossel ou de feed nao tem video
            ct, lam = G1['CARROS'][ref]
            itens.append(carrossel(ct, lam, leg(ct + '. Salve e envie para quem precisa ver.')))
        elif data not in M.FEEDS1:
            titulo, f, tela = G1['STORIES'][data]
            itens.append(video(titulo, f, leg(titulo + '.'), ['TikTok', 'YouTube Shorts'], True))
        if data in M.FEEDS1:
            t, a, l = M.FEEDS1[data]
            itens.append(feed(t, a, leg(l)))
        dias.append({'iso': iso, 'fase': 1, 'itens': itens})
    return dias


def meses23():
    """carrossel terca, quinta e sabado; video segunda, quarta e sexta; feed domingo. A ordem do conteudo e mantida."""
    dias = []
    quando = lambda k: datetime.datetime.strptime(k + '/2027', '%d/%m/%Y')
    for fase, ini, fim, reels, car, sun in M.PERIODOS:
        videos = [k for k in sorted(reels, key=quando) if k not in M.VIRA_CARROSSEL and k not in M.VIRA_FEED]
        cars = {k: v[:2] for k, v in car.items()}
        cars.update({k: v for k, v in M.VIRA_CARROSSEL.items() if k in reels})
        feeds = dict(sun)
        feeds.update({k: v for k, v in M.VIRA_FEED.items() if k in reels})
        filas = {'video': videos, 'carrossel': sorted(cars, key=quando), 'feed': sorted(feeds, key=quando)}
        d, ultimo = datetime.date.fromisoformat(ini), datetime.date.fromisoformat(fim)
        while d <= ultimo:
            w = d.weekday()
            tipo = 'video' if w in (0, 2, 4) else 'feed' if w == 6 else 'carrossel'
            k = filas[tipo].pop(0)
            if tipo == 'video':
                titulo, falas, legenda = reels[k]
                it = video(titulo, falas + [M.CHAMADA[fase]], leg(legenda, M.CHAMADA[fase]), ['TikTok', 'YouTube Shorts'], False)
            elif tipo == 'carrossel':
                titulo, lam = cars[k]
                lam = lam + [('Comente GUIA para receber o diário de 7 dias.' if fase == 2 else 'Link na bio para conhecer o método.')]
                it = carrossel(titulo, lam, leg(titulo + '. Salve para consultar depois.', M.CHAMADA[fase]))
            else:
                titulo, apoio = feeds[k][:2]
                it = feed(titulo, apoio, leg(titulo + '. ' + apoio, M.CHAMADA[fase]))
            it['chave'] = k
            dias.append({'iso': d.isoformat(), 'fase': fase, 'itens': [it]})
            d += datetime.timedelta(days=1)
        assert not any(filas.values()), (fase, filas)
    return dias


def classificar(dias):
    """marca em cada peca a tecnica de copy, o nome das etapas e a posicao no funil"""
    por = {x['id']: x for x in G1['roteiros']()}
    ref = {x[0]: (x[3], x[4]) for x in G1['DIAS']}
    for d in dias:
        k = datetime.date.fromisoformat(d['iso']).strftime('%d/%m')
        fmt, r = ref.get(k, ('', '')) if d['fase'] == 1 else ('', '')
        for it in d['itens']:
            it['funil'] = T.FUNIL[d['fase']]
            # chave das tabelas de tecnica: data original do conteudo (o Story de 06/01 usa a de 05/01)
            k = it.pop('chave', None) or ('05/01' if d['fase'] == 1 and k == '06/01' else k)
            if it['tipo'] == 'reels' and d['fase'] == 1:
                if r == 'Abertura':
                    tec, et = T.IH, T.V4[T.IH]
                else:
                    tec = por[r]['tec']
                    et = [f[0].split('·')[-1].strip() for f in por[r]['falas']]
            elif it['tipo'] == 'reels':
                tec = T.REELS[k]
                et = T.V4[tec]
            elif it['tipo'] == 'carrossel':
                tec = T.CARROSSEIS[r if d['fase'] == 1 else k]
                et = T.etapas_carrossel(tec, len(it['laminas']))
            elif it['tipo'] == 'feed':
                tec = T.FEEDS.get(k) or T.DOMINGOS[k]
                et = []
            else:
                tem_carrossel = any(x['tipo'] == 'carrossel' for x in d['itens'])
                tec = T.HS if tem_carrossel else T.DOMINGOS.get(k) or T.SEM_FEED[k]
                et = T.V3[tec]
            it['tecnica'], it['etapas'] = tec, et
            if it['tipo'] == 'reels' and d['fase'] == 1 and r != 'Abertura':
                x = por[r]
                it['origem'], it['ref'], it['frase'] = x['tipo'].replace('Modelos', 'Dor'), x['id'], x['tema']
            else:
                tem_car = any(y['tipo'] == 'carrossel' for y in d['itens'])
                chave = r if d['fase'] == 1 and (r == 'Abertura' or (tem_car and it['tipo'] != 'feed')) else k
                it['origem'], it['ref'], it['frase'] = T.ORIGEM[chave], '', ''
            n = len(it.get('falas') or it.get('laminas') or [])
            assert len(et) == n, (d['iso'], it['tipo'], tec, et, n)


# ------------------------------------------------------------------ artes
# as artes alternam entre laranja e verde pastel: (3 tons do fundo, destaque, texto sobre o destaque)
CORES = {'laranja': ('#f08a62', '#e0603a', '#c4441b', '#e6f7b8', '#6a2306'),
         'verde': ('#e2f3e3', '#cfe9d4', '#bfe0c8', '#2f7d57', '#ffffff')}


def temas(dias):
    """alterna a cor a cada peca do feed (Reels, carrossel, feed); o video curto segue a peca do mesmo dia"""
    n = 0
    for d in dias:
        for it in d['itens']:
            if it['tipo'] != 'curto':
                it['tema'] = ('laranja', 'verde')[n % 2]
                n += 1
        for k, it in enumerate(d['itens']):
            if it['tipo'] == 'curto':
                it['tema'] = next((x['tema'] for x in d['itens'] if 'tema' in x and x['tipo'] != 'curto'), None)
                if not it['tema']:
                    it['tema'] = ('laranja', 'verde')[n % 2]
                    n += 1


CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;font-family:"Outfit",system-ui,Arial,sans-serif;-webkit-font-smoothing:antialiased}
.art{width:1080px;position:relative;overflow:hidden;color:#fff}
.ring{position:absolute;border:2px solid rgba(255,255,255,.22);border-radius:50%}
.wrap{position:absolute;inset:0;padding:110px 90px 100px;display:flex;flex-direction:column}
.tall .wrap{padding:300px 100px 330px}
.top{display:flex;align-items:center;gap:16px;font-weight:600;font-size:30px}
.dot{width:16px;height:16px;border-radius:50%;background:var(--a)}.num{margin-left:auto;font-weight:300}
.mid{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:42px;overflow:hidden}
.kick{font-size:30px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--a)}
.t{font-weight:700;line-height:1.1;letter-spacing:-.02em;overflow-wrap:break-word}
.sub{font-weight:300;font-size:44px;line-height:1.35}
.card{background:rgba(255,255,255,.14);border-radius:40px;padding:62px 54px}
.go{align-self:flex-start;background:var(--a);color:var(--k);font-weight:700;font-size:36px;border-radius:99px;padding:20px 40px}
.foot{border-top:2px solid rgba(255,255,255,.22);padding-top:24px;display:flex;flex-direction:column;gap:8px}
.who{font-weight:600;font-size:32px}.who span{font-weight:300;margin-left:8px}.aviso{font-weight:300;font-size:24px;opacity:.9}
.art.verde{color:#17432f}.verde .ring{border-color:rgba(47,125,87,.22)}
.verde .dot{background:#2f7d57}.verde .kick{color:#2f7d57}
.verde .card{background:rgba(255,255,255,.62)}.verde .foot{border-top-color:rgba(23,67,47,.22)}'''


def peca(tema, h, topo, num, corpo):
    a, b, c, ac, esc = CORES[tema]
    return ('<div class="art %s%s" style="height:%dpx;--a:%s;--k:%s;background:radial-gradient(900px 700px at 100%% 0,rgba(255,255,255,.28),transparent 60%%),linear-gradient(165deg,%s,%s 55%%,%s)">'
            '<div class="ring" style="width:820px;height:820px;right:-300px;top:-260px"></div><div class="ring" style="width:520px;height:520px;left:-220px;bottom:120px"></div>'
            '<div class="wrap"><div class="top">%s<span class="num">%s</span></div><div class="mid">%s</div>'
            '<div class="foot"><div class="who">Luís Manoel<span>Terapeuta naturopata integrativo</span></div></div></div></div>'
            % (tema, ' tall' if h > 1500 else '', h, ac, esc, a, b, c, MK.lockup('#17432f' if tema == 'verde' else '#ffffff'), num, corpo))


def tit(t, base):
    n = len(t)
    tam = base if n <= 28 else base - 14 if n <= 48 else base - 28 if n <= 70 else base - 40
    return '<div class="t" style="font-size:%dpx">%s</div>' % (tam, html.escape(t, quote=False))


# capas dos videos: todas com foto do Luis, alternando recortadas (fundo na cor do tema) e do consultorio.
# 5.jpeg, 8.jpeg ficam de fora (frascos de produto aparecem ao fundo) e 7.jpeg tambem (o rosto fica sob o selo).
RODIZIO = [('recorte', 'LuisManoel_2.png', ''), ('fundo', 'LuisManoel_4.jpeg', '50% 0'),
           ('recorte', 'LuisManoel_3.webp', ''), ('fundo', 'LuisManoel_11.jpeg', '62% 0'),
           ('recorte', 'LuisManoel_6.png', ''), ('fundo', 'LuisManoel_10.jpeg', '50% 0'),
           ('recorte', 'LuisManoel_5.png', ''), ('fundo', 'LuisManoel_9.jpeg', '50% 0')]
# dias com foto e quebra de titulo escolhidas
# capas de video do mes 1: Luis de jaleco GRANDE, foto do consultorio em tela cheia
# cabeca em cada original: (centro x, topo, largura), em pixels da foto
CABECA = {10: (1508, 645, 785), 4: (1475, 590, 650), 5: (1282, 1337, 720), 9: (1410, 714, 810), 11: (2360, 375, 725)}
CAPAS_GRANDES = dict(zip((2, 4, 7, 9, 11, 14, 16, 18, 21, 23, 25, 28, 30), (10, 5, 4, 11, 9, 5, 10, 11, 4, 5, 9, 11, 10)))
CAPAS_FIXAS = {
    2: (('fundo', 'LuisManoel_10.jpeg', '50% 0'), 'Quem fala', 'com você aqui'),
    4: (('fundo', 'LuisManoel_9.jpeg', '50% 0'), 'Barriga estufada', 'virou rotina?'),
}
# videos em que o Luis fala de si: sempre a foto de jaleco sem fundo
JALECO = ('recorte', 'LuisManoel_3.webp', '')
PRIMEIRA_PESSOA = ('Por que organizei o método', 'Como eu organizo o assunto')
_PRONTAS = {}


def preparar(tipo, arquivo):
    """reduz a foto (e apara a recortada na figura) numa pasta temporaria; devolve (uri, largura, altura)"""
    if arquivo not in _PRONTAS:
        from PIL import Image
        origem = os.path.join(ROOT, 'imgs', 'luis-manoel', arquivo)
        assert os.path.exists(origem), origem
        im = Image.open(origem)
        if tipo == 'recorte':
            im = im.convert('RGBA')
            # apaga o veu quase transparente que sobrou do recorte (aparecia como um retangulo claro)
            im.putalpha(im.getchannel('A').point(lambda v: 0 if v < 70 else v))
            im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 200 else 0).getbbox())
            k = 960.0 / im.width
            nome = os.path.splitext(os.path.basename(arquivo))[0] + '_r.png'
        else:
            im = im.convert('RGB')
            k = min(1.0, 1920.0 / im.height)
            nome = os.path.splitext(arquivo)[0] + '_f.jpg'
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        destino = os.path.join(tempfile.mkdtemp(), nome)
        im.save(destino, quality=92)
        _PRONTAS[arquivo] = (pathlib.Path(destino).as_uri(), im.width, im.height)
    return _PRONTAS[arquivo]


def foto_grande(n):
    """enquadra o original em 1080x1920 com a cabeca grande no alto; nunca amplia a foto"""
    chave = 'grande%d' % n
    if chave not in _PRONTAS:
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, 'imgs', 'luis-manoel', 'LuisManoel_%d.jpeg' % n))).convert('RGB')
        cx, topo, largura = CABECA[n]
        k = max(470.0 / largura, 1080.0 / im.width, 1920.0 / im.height)
        assert k <= 1, (n, k)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        x = min(max(round(cx * k - 540), 0), im.width - 1080)
        y = min(max(round(topo * k - 400), 0), im.height - 1920)
        destino = os.path.join(tempfile.mkdtemp(), chave + '.jpg')
        im.crop((x, y, x + 1080, y + 1920)).save(destino, quality=93)
        _PRONTAS[chave] = (pathlib.Path(destino).as_uri(), 1080, 1920)
    return _PRONTAS[chave]


def partir(titulo):
    """divide o titulo em duas partes de tamanho parecido; a segunda ganha a cor de destaque"""
    p = titulo.split()
    if len(p) < 2:
        return titulo, ''
    c = min(range(1, len(p)), key=lambda i: abs(len(' '.join(p[:i])) - len(' '.join(p[i:]))))
    return ' '.join(p[:c]), ' '.join(p[c:])


def corpo_titulo(titulo):
    n = len(titulo)
    return 112 if n <= 30 else 98 if n <= 38 else 86 if n <= 50 else 74


FOTO_TEMA = {
    'laranja': dict(texto='#fff', destaque='#ffe08a', pill_bg='#fff', pill='#c4441b', linha='rgba(255,255,255,.35)', sombra='0 4px 24px rgba(0,0,0,.35)',
                    veu='rgba(40,18,8,.45) 0,rgba(40,18,8,0) 22%,rgba(40,18,8,0) 46%,rgba(150,48,16,.82) 66%,rgba(120,36,10,.97) 80%,#6a1f07 100%'),
    'verde': dict(texto='#17432f', destaque='#2f7d57', pill_bg='#2f7d57', pill='#fff', linha='rgba(23,67,47,.25)', sombra='0 0 22px rgba(240,250,240,.9)',
                  veu='rgba(232,246,233,.45) 0,rgba(232,246,233,0) 22%,rgba(207,233,212,0) 46%,rgba(207,233,212,.9) 66%,rgba(207,233,212,.98) 80%,#bfe0c8 100%'),
}


RECORTE_TEMA = {
    'laranja': dict(fundo='radial-gradient(900px 800px at 80% 42%,#ffb894 0,rgba(255,184,148,0) 65%),linear-gradient(170deg,#f08a62 0%,#e0603a 50%,#c4441b 100%)',
                    aro='rgba(255,255,255,.28)', base='196,68,27'),
    'verde': dict(fundo='radial-gradient(900px 800px at 80% 42%,#f4fbf2 0,rgba(244,251,242,0) 65%),linear-gradient(170deg,#e2f3e3 0%,#cfe9d4 50%,#bfe0c8 100%)',
                  aro='rgba(47,125,87,.22)', base='191,224,200'),
}


# capas com foto de fundo: o mesmo tom claro e forte dos carrosseis
MASCARA_CAPA = 'linear-gradient(180deg,#000 0,rgba(0,0,0,.6) 9%,transparent 20%,transparent 47%,rgba(0,0,0,.8) 61%,#000 70%)'


def capa(foto, tema, antes, destaque):
    tipo, arquivo, pos = foto
    uri, w, h = foto_grande(arquivo) if tipo == 'grande' else preparar(tipo, arquivo)
    t = FOTO_TEMA[tema]
    titulo = antes + ' ' + destaque
    selo = ('<div style="position:absolute;top:276px;left:70px;display:flex;background:%s;border-radius:99px;padding:18px 36px 18px 28px">%s</div>'
            % (t['pill_bg'], MK.lockup(t['pill'], 66)))
    texto = ('<div class="t" style="font-size:%dpx;line-height:1.04;letter-spacing:-.025em;text-shadow:%s">%s<br><span style="color:%s">%s</span></div>'
             % (corpo_titulo(titulo), t['sombra'], html.escape(antes, quote=False), t['destaque'], html.escape(destaque, quote=False)))
    nome = ('<div style="border-top:3px solid %s;padding-top:24px"><div style="font-weight:700;font-size:40px">Luís Manoel</div>'
            '<div style="font-weight:400;font-size:30px">Terapeuta naturopata integrativo</div>'
            '</div>' % t['linha'])
    # texto dentro da area central 1080x1440, que e o recorte mostrado na grade do perfil
    if tipo in ('fundo', 'grande'):
        return ('<div class="art" style="height:1920px;background:%s;color:%s">'
                '<div style="position:absolute;inset:0;background:url(%s) %s/cover no-repeat"></div>'
                '<div style="position:absolute;inset:0;background:%s;-webkit-mask-image:%s"></div>%s'
                '<div style="position:absolute;left:80px;right:80px;bottom:270px;display:flex;flex-direction:column;gap:28px">%s%s</div></div>'
                % (fundo_tema(tema), t['texto'], uri, pos, fundo_tema(tema), MASCARA_CAPA, selo, texto, nome))
    r = RECORTE_TEMA[tema]
    img = ('<img src="%s" style="position:absolute;left:%dpx;top:720px;width:%dpx;-webkit-mask-image:linear-gradient(180deg,#000 0,#000 330px,rgba(0,0,0,.7) 480px,rgba(0,0,0,.25) 630px,transparent 750px)">'
           % (uri, (1080 - w) // 2, w))
    return ('<div class="art" style="height:1920px;background:%s;color:%s">'
            '<div class="ring" style="width:900px;height:900px;right:-330px;top:560px;border-color:%s"></div>'
            '<div class="ring" style="width:560px;height:560px;left:-250px;top:940px;border-color:%s"></div>'
            '%s%s'
            '<div class="mid" style="position:absolute;left:80px;right:70px;top:414px;height:292px;justify-content:flex-start">%s</div>'
            '<div style="position:absolute;left:80px;right:80px;top:1450px">%s</div></div>'
            % (r['fundo'], t['texto'], r['aro'], r['aro'], img, selo, texto, nome))


# ---------------- artes com imagem (aprovadas uma a uma): imagem inteira, sombra em cima e embaixo
# carrossel: slides alternam com e sem imagem.
# {dia: {slide: (foto do Luis de jaleco sem fundo, topo da cabeca, onde a sombra de baixo comeca e fecha)}}
# o corpo aparece inteiro ate a borda de baixo, com a sombra do tema por cima
RECORTES_CARROSSEL = {1: {1: ('recortes/LuisManoel_10.png', 175, 600, 850),    # em pe
                          3: ('recortes/LuisManoel_7.png', 200, 930, 1110),   # sentado
                          5: ('recortes/LuisManoel_4.png', 175, 880, 1080)}}   # em pe, corpo inteiro
# slides de carrossel com ilustracao: {dia: slides}; arquivos imgs/ilustracoes/diaNNN-S.jpg
ILUSTRA_CARROSSEL = {3: (1, 3, 5, 7), 5: (1, 3, 5, 7), 8: (1, 3, 5), 10: (1, 3, 5, 7), 12: (1, 3, 5),
                    15: (1, 3, 5, 7), 17: (1, 3, 5), 19: (1, 3, 5), 22: (1, 3, 5, 7), 24: (1, 3, 5, 7), 26: (1, 3, 5, 7)}
# topo da imagem: o primeiro slide tem mais texto, entao sobe um pouco; os demais descem para o rosto ficar abaixo da logo
MASCARA_CAPA_SLIDE = 'linear-gradient(180deg,#000 0,#000 4%,rgba(0,0,0,.6) 9%,transparent 16%,transparent 52%,rgba(0,0,0,.8) 63%,#000 74%)'
MASCARA_SLIDE = 'linear-gradient(180deg,#000 0,#000 10%,rgba(0,0,0,.5) 13.5%,transparent 19%,transparent 55%,rgba(0,0,0,.8) 65%,#000 76%)'
# fotos realistas: {(dia, slide): topo em px}; negativo sobe a foto para o objeto principal nao ficar sob o texto
FOTO_TOPO = {(3, 1): 120, (3, 3): 20, (3, 5): 100, (3, 7): -9, (5, 1): 40,
            (5, 3): -60, (5, 5): 40, (5, 7): -110, (8, 1): 120, (8, 3): -3,
            (8, 5): 130, (10, 1): 40, (10, 3): -3, (10, 5): 70, (10, 7): 40,
            (12, 1): 40, (12, 3): 120, (12, 5): 70, (15, 1): 120, (15, 3): 100,
            (15, 5): 100, (15, 7): 100, (17, 1): 120, (17, 3): 100, (17, 5): 100,
            (19, 1): 120, (19, 3): 100, (19, 5): 100, (22, 1): 120, (22, 3): 100,
            (22, 5): 100, (22, 7): 100, (24, 1): 120, (24, 3): 100, (24, 5): 100,
            (24, 7): 100, (26, 1): 120, (26, 3): 100, (26, 5): 100, (26, 7): 100}
_SOMBRA_TOPO = 'linear-gradient(180deg,#000 0,#000 144px,rgba(0,0,0,.5) 190px,transparent 260px,'
MASCARA_FOTO_CAPA = _SOMBRA_TOPO + 'transparent 52%,rgba(0,0,0,.8) 63%,#000 74%)'
MASCARA_FOTO = _SOMBRA_TOPO + 'transparent 55%,rgba(0,0,0,.8) 65%,#000 76%)'
# post de feed com ilustracao: {dia: (arquivo em imgs/ilustracoes, titulo com a quebra escolhida)}
ILUSTRACOES = {20: ('saiu-da-rotina.jpg', 'Saiu da rotina?<br>Volte com calma')}
# a sombra e o proprio fundo do slide de texto (mesmo tom, claro e forte), revelado em cima e embaixo
MASCARA_ILUSTRA = 'linear-gradient(180deg,#000 0,#000 10%,rgba(0,0,0,.45) 14%,transparent 19%,transparent 56%,rgba(0,0,0,.8) 67%,#000 77%)'
RODAPE = ('<div class="foot"><div class="who">Luís Manoel<span>Terapeuta naturopata integrativo</span></div></div>')


def fundo_tema(tema):
    a, b, c = CORES[tema][:3]
    return ('radial-gradient(900px 700px at 100%% 0,rgba(255,255,255,.28),transparent 60%%),'
            'linear-gradient(165deg,%s,%s 55%%,%s)' % (a, b, c))


def com_imagem(tema, img, mascara, topo, corpo):
    ac, esc = CORES[tema][3:]
    return ('<div class="art %s" style="height:1440px;--a:%s;--k:%s;background:%s">%s'
            '<div style="position:absolute;inset:0;background:%s;-webkit-mask-image:%s"></div>'
            '<div class="ring" style="width:520px;height:520px;left:-220px;bottom:120px"></div>'
            '<div class="top" style="position:absolute;left:90px;right:90px;top:70px">%s</div>'
            '<div style="position:absolute;left:90px;right:90px;bottom:100px;display:flex;flex-direction:column;gap:30px">%s%s</div></div>'
            % (tema, ac, esc, fundo_tema(tema), img, fundo_tema(tema), mascara, topo, corpo, RODAPE))


def logo_tema(tema):
    return MK.lockup('#17432f' if tema == 'verde' else '#ffffff')


# capas de video no layout dos feeds: textura, headline em Anton, Luis grande, faixa com o nome.
# Fotos variadas em rodizio: ('r', numero, x do rosto, topo da cabeca, largura) = recorte sobre a textura
# (2 e 12 de paleto azul); ('f', arquivo, topo, largura) = foto no consultorio, esmaecendo no topo.
# Ficam de fora as fotos com frascos ou garrafas ao fundo (5.jpeg e 8).
CAPA_LUIS = [('r', 2, .50, .027, 1070), ('f', '10.jpeg', 520, 1080), ('r', 3, .565, .022, 915), ('f', '4.jpeg', 520, 1080),
             ('r', 12, .50, .033, 1070), ('r', 7, .51, .115, 1130), ('f', '9.jpeg', 470, 1080), ('r', 6, .577, .093, 1070),
             ('f', '7.jpeg', 540, 1150), ('r', 10, .545, .144, 1180), ('r', 9, .51, .167, 1060)]
_capas_feitas = []


def capa_feed(titulo):
    from PIL import Image
    k = len(_capas_feitas)
    _capas_feitas.append(titulo)
    escuro = k % 2 == 0
    v = CAPA_LUIS[k % len(CAPA_LUIS)]
    pasta = os.path.join(ROOT, 'imgs', 'luis-manoel')
    if v[0] == 'r':
        _, n, cx, ty, larg = v
        arq = os.path.join(pasta, 'recortes', 'LuisManoel_%d.png' % n)
        if n in (3, 6):  # ja vem sem fundo
            arq = os.path.join(pasta, 'LuisManoel_%d.%s' % (n, 'webp' if n == 3 else 'png'))
        w, h = Image.open(arq).size
        estilo = 'left:%dpx;top:%dpx;width:%dpx;filter:drop-shadow(0 14px 34px rgba(40,8,0,.6))' % (540 - cx * larg, 790 - ty * larg * h / w, larg)
    else:
        _, nome, topo, larg = v
        arq = os.path.join(pasta, 'LuisManoel_' + nome)
        estilo = ('left:%dpx;top:%dpx;width:%dpx;-webkit-mask-image:linear-gradient(transparent 0,#000 260px)' % ((1080 - larg) / 2, topo, larg))
    fontes = os.path.join(ROOT, 'marketing', 'Instagram', 'feeds', 'Finalizados', '_fontes')
    textura = pathlib.Path(fontes, 'textura-ambar.png' if escuro else 'textura-laranja.png').as_uri()
    antes, destaque = partir(titulo)
    cor1 = '#fff' if escuro else '#2e0e03'
    cor2 = ('background:linear-gradient(#fff3d6 10%,#ffb45e 45%,#ff6a1f);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 8px 14px rgba(0,0,0,.6))'
            if escuro else 'color:#fff;text-shadow:0 9px 0 #6a2204,0 16px 30px rgba(90,30,0,.55)')
    faixa = 'linear-gradient(120deg,#ff8a3d,#e0603a 55%,#c4441b)' if escuro else '#3a1204'
    luz = 'rgba(255,150,60,.65)' if escuro else 'rgba(255,230,180,.85)'
    return ('<div class="art" style="height:1920px;padding:0;position:relative;overflow:hidden;color:#fff;background:url(%s) center/cover">' % textura
            + '<div style="position:absolute;left:140px;top:720px;width:800px;height:800px;border-radius:50%%;background:radial-gradient(circle,%s,transparent 68%%)"></div>' % luz
            + '<img src="%s" style="position:absolute;max-width:none;%s">' % (pathlib.Path(arq).as_uri(), estilo)
            + '<div class="cf-t" style="position:absolute;left:50px;width:980px;top:270px;height:490px;display:flex;flex-direction:column;justify-content:center;'
              'text-align:center;font-family:Anton,sans-serif;text-transform:uppercase;line-height:1.12">'
            + '<div data-s="108" style="color:%s;text-shadow:%s">%s</div>' % (cor1, '0 6px 18px rgba(0,0,0,.7)' if escuro else '0 0 18px rgba(255,205,140,.95)', html.escape(antes, quote=False))
            + '<div data-s="150" style="%s">%s</div></div>' % (cor2, html.escape(destaque, quote=False))
            + '<div style="position:absolute;left:30px;right:30px;top:1470px;transform:rotate(-1.4deg);border-radius:14px;text-align:center;padding:24px;'
              'background:%s;box-shadow:0 14px 34px rgba(0,0,0,.5);font-family:Outfit,sans-serif"><div style="font-size:52px;font-weight:900">Luís Manoel</div>'
              '<div style="font-size:32px;font-weight:600;color:#ffe3c2">Terapeuta naturopata integrativo</div></div></div>' % faixa)


def sem_logo(arte):
    """nenhuma arte (feed, carrossel ou capa de video) leva o logo (decisao de 18/12/2026)"""
    arte = re.sub(r'<div style="position:absolute;top:276px;left:70px;display:flex;[^>]*>.*?</span></div>', '', arte)
    return re.sub(r'<span style="display:inline-flex;align-items:center;gap:18px"><img[^>]*><img[^>]*></span>', '', arte)


def sem_marca(arte):
    """feed e carrossel nao levam o logo no topo (o nome do Luis fica embaixo) (decisao de 18/12/2026)"""
    for trecho in (MK.lockup('#17432f'), MK.lockup('#ffffff')):
        arte = arte.replace(trecho, '')
    return arte


def slide_recorte(tema, i, total, arquivo, topo, ini, fim, corpo):
    """Luis recortado, por inteiro, sobre o fundo do slide de texto, com a sombra do tema embaixo"""
    uri, w, h = preparar('recorte', arquivo)
    largura = min(1080, round((1440 - topo) * w / h))
    mascara = 'linear-gradient(180deg,transparent %dpx,rgba(0,0,0,.8) %dpx,rgba(0,0,0,.93) 100%%)' % (ini, fim)
    ac, esc = CORES[tema][3:]
    return ('<div class="art %s" style="height:1440px;--a:%s;--k:%s;background:%s">'
            '<div class="ring" style="width:820px;height:820px;right:-300px;top:-260px"></div>'
            '<img src="%s" style="position:absolute;left:%dpx;top:%dpx;width:%dpx">'
            '<div style="position:absolute;inset:0;background:%s;-webkit-mask-image:%s"></div>'
            '<div class="ring" style="width:520px;height:520px;left:-220px;bottom:120px"></div>'
            '<div class="top" style="position:absolute;left:90px;right:90px;top:70px">%s<span class="num">%d/%d</span></div>'
            '<div style="position:absolute;left:90px;right:90px;bottom:100px;display:flex;flex-direction:column;gap:30px">%s%s</div></div>'
            % (tema, ac, esc, fundo_tema(tema), uri, (1080 - largura) // 2, topo, largura, fundo_tema(tema), mascara,
               logo_tema(tema), i, total, corpo, RODAPE))


def slide_ilustrado(tema, dia, i, total, corpo):
    uri = pathlib.Path(ROOT, 'imgs', 'ilustracoes', 'dia%03d-%d.jpg' % (dia, i)).as_uri()
    if (dia, i) in FOTO_TOPO:
        topo, mascara, altura = FOTO_TOPO[(dia, i)], MASCARA_FOTO_CAPA if i == 1 else MASCARA_FOTO, 1433
    else:
        topo, mascara = (50, MASCARA_CAPA_SLIDE) if i == 1 else (140, MASCARA_SLIDE)
        altura = 1440 - topo
    img = ('<img src="%s" style="position:absolute;left:0;top:%dpx;width:100%%;height:%dpx;object-fit:cover;object-position:50%% 0">'
           % (uri, topo, altura))
    return com_imagem(tema, img, mascara, '%s<span class="num">%d/%d</span>' % (logo_tema(tema), i, total), corpo)


def feed_ilustrado(tema, arquivo, titulo, apoio):
    uri = pathlib.Path(ROOT, 'imgs', 'ilustracoes', arquivo).as_uri()
    img = ('<img src="%s" style="position:absolute;left:0;top:140px;width:100%%;height:1300px;object-fit:cover;object-position:28%% 50%%">' % uri)
    corpo = '<div class="t" style="font-size:86px">%s</div><div class="sub" style="font-size:40px">%s</div>' % (titulo, html.escape(apoio, quote=False))
    return com_imagem(tema, img, MASCARA_ILUSTRA, logo_tema(tema), corpo)


# post de feed com foto reduzida: {dia: (arquivo, titulo, largura, topo)}
FEED_FOTO = {6: ('dia006-feed.jpg', 'Qual é a sua maior dúvida<br>sobre saúde intestinal?', 0, 60),
             13: ('dia013-feed.jpg', 'Observar vem antes<br>de concluir', 0, 100),
             20: ('dia020-feed.jpg', 'Saiu da rotina?<br>Volte com calma', 0, 130),
             27: ('dia027-feed.jpg', 'Um hábito pequeno<br>de cada vez', 0, 60)}


def feed_foto(tema, arquivo, titulo, apoio, w, topo):
    uri = pathlib.Path(ROOT, 'imgs', 'ilustracoes', arquivo).as_uri()
    img = ('<img src="%s" style="position:absolute;left:0;top:%dpx;width:1080px;height:1433px;object-fit:cover;object-position:50%% 0">' % (uri, topo))
    corpo = '<div class="t" style="font-size:68px">%s</div><div class="sub" style="font-size:36px">%s</div>' % (titulo, html.escape(apoio, quote=False))
    return com_imagem(tema, img, MASCARA_FOTO, logo_tema(tema), corpo)


def artes_do_dia(d):
    """preenche item['artes'] e devolve a lista (caminho, altura, html)"""
    out = []
    # mes-N/semana-1 a 4; cada mes tem 30 dias, os dias 29 e 30 ficam na semana 4
    pasta, iso = 'mes-%d/semana-%d' % (d['fase'], min((d['n'] - 1) % 30 // 7 + 1, 4)), 'dia-%03d' % d['n']
    for it in d['itens']:
        e = lambda t: html.escape(t, quote=False)
        if it['tipo'] == 'carrossel':
            total = len(it['laminas'])
            it['artes'] = []
            for i, texto in enumerate(it['laminas'], 1):
                if i == 1:
                    corpo = '<div class="kick">%s</div>%s<div class="sub">%s</div><div class="go">Arraste →</div>' % ('Carrossel', tit(it['titulo'], 112), e(texto))
                elif i == total:
                    corpo = '<div class="card">%s</div><div class="go">Salve e envie</div>' % tit(texto, 90)
                else:
                    corpo = '<div class="kick">%s</div><div class="card">%s</div>' % (e(it['titulo']), tit(texto, 90))
                nome = '%s/%s_carrossel_%02d.jpg' % (pasta, iso, i)
                it['artes'].append(nome)
                arte = peca(it['tema'], 1440, 'Saúde intestinal', '%d/%d' % (i, total), corpo)
                if i in RECORTES_CARROSSEL.get(d['n'], {}):
                    if i == 1:
                        corpo = ('<div class="kick">Carrossel</div><div class="t" style="font-size:80px">%s</div>'
                                 '<div class="sub" style="font-size:40px">%s</div><div class="go">Arraste →</div>' % (e(it['titulo']), e(texto)))
                    else:
                        corpo = '<div class="kick">%s</div><div class="t" style="font-size:70px">%s</div>' % (e(it['titulo']), e(texto))
                    arte = slide_recorte(it['tema'], i, total, *RECORTES_CARROSSEL[d['n']][i], corpo)
                if i in ILUSTRA_CARROSSEL.get(d['n'], ()):
                    if i == 1:
                        corpo = ('<div class="kick">Carrossel</div><div class="t" style="font-size:68px">%s</div>'
                                 '<div class="sub" style="font-size:38px">%s</div><div class="go">Arraste →</div>' % (e(it['titulo']), e(texto)))
                    elif i == total:
                        corpo = '<div class="t" style="font-size:74px">%s</div><div class="go">Salve e envie</div>' % e(texto)
                    else:
                        corpo = '<div class="kick">%s</div><div class="t" style="font-size:%dpx">%s</div>' % (e(it['titulo']), 62 if len(texto) <= 60 else 54, e(texto))
                    arte = slide_ilustrado(it['tema'], d['n'], i, total, corpo)
                out.append((nome, 1440, sem_marca(arte)))
        elif it['tipo'] == 'feed':
            nome = '%s/%s_feed.jpg' % (pasta, iso)
            it['artes'] = [nome]
            if d['n'] in FEED_FOTO:
                arquivo, titulo, w, topo = FEED_FOTO[d['n']]
                arte = feed_foto(it['tema'], arquivo, titulo, it['apoio'], w, topo)
            elif d['n'] in ILUSTRACOES:
                arquivo, titulo = ILUSTRACOES[d['n']]
                arte = feed_ilustrado(it['tema'], arquivo, titulo, it['apoio'])
            else:
                arte = peca(it['tema'], 1440, 'Saúde intestinal', '', '%s<div class="sub">%s</div>' % (tit(it['titulo'], 112), e(it['apoio'])))
            out.append((nome, 1440, sem_marca(arte)))
        else:
            nome = '%s/%s_capa_%s.jpg' % (pasta, iso, it['tipo'])
            it['artes'] = [nome]
            limpo = it['titulo'].replace('Chamada: ', '')
            if it['tipo'] == 'reels' and d['n'] in CAPAS_FIXAS:
                foto, antes, destaque = CAPAS_FIXAS[d['n']]
            else:
                foto, (antes, destaque) = it['foto'], partir(limpo)
            if it['tipo'] in ('reels', 'curto') and d['n'] in CAPAS_GRANDES:
                foto = ('grande', CAPAS_GRANDES[d['n']], '50% 0')
            out.append((nome, 1920, capa_feed(limpo)))
    return out


def render(pecas):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    for h, lote in ((1440, 8), (1920, 6)):
        grupo = [p for p in pecas if p[1] == h]
        for i in range(0, len(grupo), lote):
            parte = grupo[i:i + lote]
            with tempfile.TemporaryDirectory() as tmp:
                pagina = os.path.join(tmp, 'p.html')
                io.open(pagina, 'w', encoding='utf-8').write(
                    '<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Outfit:wght@300;400;600;700;900&display=block"><style>'
                    + CSS + '</style><body>' + ''.join(sem_logo(p[2]) for p in parte) +
                    '<script>document.fonts.ready.then(function(){document.querySelectorAll(".cf-t").forEach(function(b){var f=1,l=b.children,a=function(){for(var i=0;i<l.length;i++)l[i].style.fontSize=(l[i].dataset.s*f)+"px"};a();while((b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1)&&f>.35){f-=.03;a()}});document.querySelectorAll(".mid").forEach(function(m){var n=0;while(m.scrollHeight>m.clientHeight+1&&n++<40){m.querySelectorAll(".t,.sub").forEach(function(t){t.style.fontSize=(parseFloat(getComputedStyle(t).fontSize)*.95)+"px"})}})})</script>')
                png = os.path.join(tmp, 's.png')
                subprocess.run([CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                                '--user-data-dir=' + os.path.join(tmp, 'perfil'), '--window-size=1080,%d' % (h * len(parte)),
                                '--virtual-time-budget=15000', '--screenshot=' + png, pathlib.Path(pagina).as_uri()],
                               check=True, capture_output=True, timeout=180)
                folha = Image.open(png).convert('RGB')
                assert folha.size == (1080, h * len(parte)), folha.size
                for j, p in enumerate(parte):
                    destino = os.path.join(ARTES, p[0])
                    os.makedirs(os.path.dirname(destino), exist_ok=True)
                    folha.crop((0, j * h, 1080, (j + 1) * h)).save(destino, 'JPEG', quality=87, optimize=True)
                folha.close()
            print('artes', h, min(i + lote, len(grupo)), '/', len(grupo), flush=True)


# ------------------------------------------------------------------ planilhas, roteiros e pagina
CANAL = {'IG Reels': 'Reels', 'IG Stories': 'Story', 'IG Feed': 'Feed', 'TikTok': 'TikTok', 'TikTok (fotos)': 'TikTok', 'YouTube Shorts': 'Shorts'}


# Reagendado em 15/12/2026: a grade comeca na terca 05/01/2027 (antes 08/12/2026), 28 dias depois.
# d['iso'] continua sendo a data original (chave das tabelas de conteudo); so os rotulos e a pagina usam a nova.
DESLOC = datetime.timedelta(days=28)


def nova_data(d):
    return datetime.date.fromisoformat(d['iso']) + DESLOC


def rotulo(d):
    """'Ter 05/01': so nos materiais da equipe (os do Luis nao levam data)"""
    x = nova_data(d)
    return '%s %s' % (SEM[x.weekday()], x.strftime('%d/%m'))


def feeds_novos(dias):
    """acrescenta o feed de imagem nos dias de Reels e Story; ainda sem arte, so para revisao"""
    falta = dict(FN.FEEDS)
    for d in dias:
        x = falta.pop(nova_data(d).strftime('%d/%m'), None)
        if not x:
            continue
        tema, tec, titulo, apoio, legenda, ideia, frase = x
        arte = 'feed-novo-%s.jpg' % nova_data(d).strftime('%d-%m')
        d['itens'].append({'tipo': 'feed', 'novo': True, 'nome': 'Feed novo', 'formato': '1080×1440', 'hora': '12:00', 'redes': ['IG Feed'],
                           'titulo': titulo, 'apoio': apoio, 'legenda': sem_aviso(legenda), 'ideia': ideia, 'prompt': FN.ESTILO + ' ' + ideia,
                           'funil': T.FUNIL[d['fase']], 'tecnica': tec, 'etapas': [], 'origem': tema.split()[0], 'ref': tema, 'frase': frase, 'artes': [arte] if os.path.exists(os.path.join(ARTES, arte)) else []})
    assert not falta, sorted(falta)


def dados_feeds(dias):
    """textos de todos os feeds, para abrir no calendario de videos"""
    obj = {}
    for d in dias:
        data = nova_data(d).strftime('%d/%m')
        for it in d['itens']:
            if it['tipo'] not in ('feed', 'carrossel'):
                continue
            novo = bool(it.get('novo'))
            x = {k: it[k] for k in ('titulo', 'apoio', 'laminas', 'legenda') if k in it}
            x.update({'novo': novo, 'ideia': it['ideia'] if novo else FN.IDEIAS[data], 'artes': it['artes'], 'estilo': FN.ESTILO})
            obj.setdefault(data, {})['novo' if novo else it['tipo']] = x
    js = 'var FEEDS=%s;\n' % json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')
    io.open(os.path.join(ROOT, 'calendario', 'dados-feeds.js'), 'w', encoding='utf-8', newline='\n').write(js)


def planilhas(dias):
    for mes in (1, 2, 3):
        with io.open(os.path.join(ARTES, 'programacao-mes-%d.csv' % mes), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f, delimiter=';')
            w.writerow(['Data', 'Dia', 'Hora sugerida', 'Fase', 'Tipo', 'Formato', 'Redes', 'Título', 'Arquivos de arte', 'Legenda', 'Vídeo', 'Lote de gravação', 'Funil', 'Técnica', 'Origem', 'Referência', 'Frase do público'])
            for d in [x for x in dias if x['fase'] == mes]:
                for it in d['itens']:
                    w.writerow([rotulo(d), d['n'], it['hora'], FASES[d['fase']], it['nome'], it['formato'].replace('×', 'x'),
                                ', '.join(CANAL[r] for r in it['redes']), it['titulo'], ' | '.join(it['artes']), it['legenda'],
                                'A gravar' if 'falas' in it else '', it.get('lote', ''), it['funil'], it['tecnica'], it['origem'], it['ref'] or 'sugerida', it['frase']])


def roteiros_luis(dias, fase):
    e = lambda t: html.escape(t, quote=False)
    blocos, n = [], 0
    total = sum('falas' in it for d in dias if d['fase'] == fase for it in d['itens'])
    for d in [x for x in dias if x['fase'] == fase]:
        for it in d['itens']:
            if 'falas' not in it:
                continue
            n += 1
            if (n - 1) % 7 == 0:
                blocos.append(G1['abre_lote']('Lote %d · vídeos %d a %d' % (it['lote'], n, min(n + 6, total)), n == 1))
            redes = ' · '.join(CANAL[r] for r in it['redes'])
            blocos.append('<div class="v"><div class="top"><span>Vídeo %d</span><span>%s</span></div><h3>%s</h3>%s<div class="x">Publica em: <b>%s</b></div></div>' % (
                n, 'Reels · até 50 s' if it['tipo'] == 'reels' else 'Story · até 30 s', e(it['titulo']),
                ''.join('<div class="f"><span>%s</span><div>%s</div></div>' % (t, e(x)) for t, x in it['falas']), redes))
    corpo = ('<h1>Luís, seus vídeos<br>do mês %d</h1><p>Os vídeos vão para Reels, Story, TikTok e Shorts, conforme indicado em cada um. '
             'São <b>2 lotes de gravação, até 7 vídeos por dia</b>. Nos dias de carrossel ou de Feed não há vídeo. Grave direto na câmera do celular, na vertical (1080×1920). Pode falar com as suas palavras, sem prometer resultado ou prazo. '
             '</p><button class="btn" onclick="window.print()">Gerar PDF</button><p style="font-size:14px">Na janela de impressão, escolha <b>Salvar como PDF</b>. O PDF sai completo.</p><p class="acoes dica">Toque no lote para abrir os roteiros e toque de novo para fechar.</p>%s</details>%s'
             % (fase, ''.join(blocos), G1['LOTE_JS']))
    pagina = ('<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">'
              '<title>Desparasitação Descomplicada · Roteiros do mês %d</title><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap" rel="stylesheet"><style>'
              % fase + G1['DOC_CSS'] + G1['LOTE_CSS'] + '</style>' + MK.FAVICON + '</head><body><main>' + MK.FAIXA + G1['menu_meses'](fase) + corpo + '</main></body></html>\n')
    io.open(os.path.join(ROOT, 'calendario', 'roteiros-luis-mes%d.html' % fase), 'w', encoding='utf-8', newline='\n').write(pagina)
    return n


def dados_meses(dias):
    """arquivos de dados usados pelos botoes de mes da central (equipe) e do calendario do Luis"""
    def grava(nome, var, obj):
        js = 'var %s=%s;\n' % (var, json.dumps(obj, ensure_ascii=False).replace('</', '<\\/'))
        io.open(os.path.join(ROOT, 'calendario', nome), 'w', encoding='utf-8', newline='\n').write(js)
    campos = ('tipo', 'nome', 'titulo', 'redes', 'tecnica', 'origem', 'ref', 'falas', 'laminas', 'apoio', 'legenda')
    grava('dados-meses.js', 'MESES', {str(m): [{'n': d['n'], 'data': rotulo(d), 'itens': [{k: it[k] for k in campos if k in it} for it in d['itens']]}
                                              for d in dias if d['fase'] == m] for m in (2, 3)})
    # para o Luis: so os videos, sem tecnica, funil ou origem
    sigla = {'IG Reels': 'IG', 'IG Stories': 'IG', 'TikTok': 'TT', 'YouTube Shorts': 'YT'}
    luis = {}
    for m in (2, 3):
        lista = []
        n = 0
        for d in [x for x in dias if x['fase'] == m]:
            v = next((it for it in d['itens'] if 'falas' in it), None)
            car = next((it['titulo'] for it in d['itens'] if it['tipo'] == 'carrossel'), '')
            fd = next((it['titulo'] for it in d['itens'] if it['tipo'] == 'feed'), '')
            dia = {'n': d['n'], 'data': rotulo(d), 'carrossel': car, 'feed': fd}
            if v:
                n += 1
                dia.update({'v': n, 'principal': v['tipo'] == 'reels', 'titulo': v['titulo'], 'tela': v['titulo'],
                            'falas': v['falas'], 'redes': [sigla[r] for r in v['redes']], 'quando': 'Lote %d' % v['lote']})
            lista.append(dia)
        luis[str(m)] = lista
    grava('dados-luis.js', 'MESES_LUIS', luis)


def pagina(dias):
    modelo = io.open(os.path.join(AQUI, 'programacao_modelo.html'), encoding='utf-8').read()
    publico = [dict({k: v for k, v in d.items() if k != 'iso'}, data=rotulo(d), iso=nova_data(d).isoformat()) for d in dias]
    js = json.dumps({'dias': publico, 'fases': {str(k): v for k, v in FASES.items()},
                     'funil': {str(k): [T.FUNIL[k], T.OBJETIVO[k]] for k in FASES}}, ensure_ascii=False).replace('</', '<\\/')
    io.open(os.path.join(ROOT, 'calendario', 'programacao.html'), 'w', encoding='utf-8', newline='\n').write(modelo.replace('__DATA__', js))


def reels_do_documento(dias):
    """troca headline, roteiro e legenda dos Reels do mes 1 pelos do documento do Luis (reels_mes1.py)"""
    falta = dict(RM.REELS)
    for d in [x for x in dias if x['fase'] == 1]:
        for it in d['itens']:
            x = falta.pop(nova_data(d).strftime('%d/%m'), None) if it['tipo'] == 'reels' else None
            if not x:
                continue
            titulo, falas = x
            etapas = ['Gancho'] + ['Conteúdo'] * (len(falas) - 2) + ['Convite']
            it.update({'titulo': titulo, 'falas': [['Fala %d' % n, f] for n, f in enumerate(falas, 1)], 'etapas': etapas,
                       'legenda': leg(titulo, falas[-1]), 'formato': '1080×1920 · 1m30', 'tecnica': 'Pergunta-Resposta', 'ref': '', 'frase': ''})
    assert not falta, sorted(falta)


def legendas_feeds(dias):
    """feeds levam a legenda desenvolvida (legendas_carrosseis.F); devolve as datas atendidas"""
    usadas = []
    for d in dias:
        for it in d['itens']:
            if it['tipo'] == 'feed':
                k = nova_data(d).strftime('%d/%m')
                it['legenda'] = LG.F[k]
                usadas.append(k)
    return usadas


def main():
    dias = mes1() + meses23()
    datas = [datetime.date.fromisoformat(d['iso']) for d in dias]
    assert len(dias) == 90 and all((b - a).days == 1 for a, b in zip(datas, datas[1:])), len(dias)
    ruim = re.compile(r'\bcura\b(?! prometida)|Live Desparasitação|Imersão', re.I)
    for d in dias:
        for it in d['itens']:
            texto = json.dumps(it, ensure_ascii=False)
            for m in ruim.finditer(texto):
                print('  revisar', d['iso'], texto[max(0, m.start() - 50):m.end() + 20])
    for n, d in enumerate(dias, 1):
        d['n'] = n
    cont = {}
    for d in dias:
        for it in d['itens']:
            if 'falas' in it:
                cont[d['fase']] = cont.get(d['fase'], 0) + 1
                it['lote'] = (cont[d['fase']] - 1) // 7 + 1
    assert cont == {1: 13, 2: 13, 3: 12}, cont
    classificar(dias)
    temas(dias)
    videos = [it for d in dias for it in d['itens'] if 'falas' in it]
    for k, it in enumerate(videos[2:]):
        it['foto'] = RODIZIO[k % len(RODIZIO)]
    for it in videos[:2]:
        it['foto'] = RODIZIO[0]
    achados = [it for it in videos if it['titulo'] in PRIMEIRA_PESSOA]
    assert len(achados) == len(PRIMEIRA_PESSOA), [it['titulo'] for it in achados]
    for it in achados:
        it['foto'] = JALECO
    reels_do_documento(dias)
    for d in dias:
        for it in d['itens']:
            if 'legenda' in it:
                it['legenda'] = sem_aviso(it['legenda'])
    # carrosseis: texto curto + hashtags do tema (ultima linha de legendas_carrosseis.L)
    usadas = [nova_data(d).strftime('%d/%m') for d in dias for it in d['itens'] if it['tipo'] == 'carrossel']
    assert sorted(usadas) == sorted(LG.L), sorted(set(usadas) ^ set(LG.L))
    for d in dias:
        for it in d['itens']:
            if it['tipo'] == 'carrossel':
                it['legenda'] += ' ' + LG.L[nova_data(d).strftime('%d/%m')].split(LG.BASE)[-1].strip()
    legendas_feeds(dias)
    pecas = [p for d in dias for p in artes_do_dia(d)]
    # capa nova no padrao dos feeds: calendario/artes/feed-novo-dd-mm.jpg substitui a lamina 1 do carrossel do dia
    for d in dias:
        capa_nova = 'feed-novo-%s.jpg' % nova_data(d).strftime('%d-%m')
        for it in d['itens']:
            if it['tipo'] == 'carrossel' and os.path.exists(os.path.join(ARTES, capa_nova)):
                it['artes'] = [capa_nova] + it['artes'][1:]
            if it['tipo'] == 'feed' and os.path.exists(os.path.join(ARTES, capa_nova)):     # feed de imagem unica (domingo)
                it['artes'] = [capa_nova]
            # carrossel refeito inteiro: calendario/artes/carrossel-dd-mm-N.jpg substitui todas as laminas
            if it['tipo'] == 'carrossel':
                base = 'carrossel-%s-' % nova_data(d).strftime('%d-%m')
                novas = [base + '%d.jpg' % n for n in range(1, len(it['laminas']) + 1)]
                if all(os.path.exists(os.path.join(ARTES, x)) for x in novas):
                    it['artes'] = novas
    conta = {}
    for d in dias:
        for it in d['itens']:
            conta[it['tipo']] = conta.get(it['tipo'], 0) + 1
    print('dias', len(dias), conta, 'artes', len(pecas))
    os.makedirs(ARTES, exist_ok=True)
    if '--sem-artes' not in sys.argv:
        so = [a for a in sys.argv if a.startswith('--so=')]
        if so:
            alvo = so[0][5:].split(',')
            render([p for p in pecas if any(x in p[0] for x in alvo)])
        else:
            render(pecas)
    dados_meses(dias)
    feeds_novos(dias)
    usadas = legendas_feeds(dias)
    assert sorted(usadas) == sorted(LG.F), sorted(set(usadas) ^ set(LG.F))
    planilhas(dias)
    dados_feeds(dias)
    for fase in (2, 3):
        print('roteiros mes', fase, roteiros_luis(dias, fase), 'videos')
    pagina(dias)
    faltando = [p[0] for p in pecas if not os.path.exists(os.path.join(ARTES, p[0]))]
    assert not faltando, faltando[:5]
    print('ok')


main()
