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
import marca as MK

# reaproveita os dados do mes 1 sem rodar o outro gerador
_src = io.open(os.path.join(AQUI, 'gerar_conteudo.py'), encoding='utf-8').read().split('\nmain()\n')[0]
G1 = {'__file__': os.path.join(AQUI, 'gerar_conteudo.py'), '__name__': 'mes1'}
exec(compile(_src, 'gerar_conteudo.py', 'exec'), G1)

AVISO = 'Conteúdo educativo. Não substitui avaliação profissional.'
TAGS = '#saudeintestinal #intestino #educacaoemsaude #habitossaudaveis #terapeutaluismanoel'
T50 = ['0–5s', '5–20s', '20–38s', '38–50s']
T30 = ['0–7s', '7–20s', '20–30s']
SEM = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom']
SEML = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
MESES = {'2026-12': 'Dezembro 2026', '2027-01': 'Janeiro 2027', '2027-02': 'Fevereiro 2027', '2027-03': 'Março 2027'}
FASES = {1: 'Descobrir', 2: 'Mudar a consciência', 3: 'Convidar'}


def leg(*partes):
    return '\n\n'.join([p.strip() for p in partes if p.strip()] + [AVISO, TAGS])


def video(titulo, falas, legenda, redes, curto):
    ig = 'IG Stories' if curto else 'IG Reels'
    return {'tipo': 'curto' if curto else 'reels', 'nome': 'Story' if curto else 'Reels', 'formato': '1080×1920',
            'hora': '19:00' if curto else '18:00', 'redes': [ig] + redes, 'titulo': titulo,
            'falas': [list(x) for x in zip(T30 if curto else T50, falas)], 'legenda': legenda}


def carrossel(titulo, laminas, legenda):
    return {'tipo': 'carrossel', 'nome': 'Feed · carrossel', 'formato': '1080×1440', 'hora': '12:00', 'redes': ['IG Feed', 'TikTok (fotos)'],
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
            legenda = legenda.replace(AVISO, '').replace('Conteúdo educativo.', '')
            v = video(x['titulo'], [f[1] for f in falas], leg(legenda), ['TikTok', 'YouTube Shorts'], False)
            v['falas'] = [[f[0].split('·')[0].strip() or T50[-1], g[1]] for f, g in zip(x['falas'], falas)]
            itens.append(v)
        else:
            titulo, f, tela = G1['STORIES'][data]
            eh_car = fmt == G1['C']
            itens.append(video(titulo, f, leg(titulo + '.'), ['TikTok'] + ([] if eh_car else ['YouTube Shorts']), True))
            if eh_car:
                ct, lam = G1['CARROS'][ref]
                itens.append(carrossel(ct, lam, leg(ct + '. Salve e envie para quem precisa ver.')))
        if data in M.FEEDS1:
            t, a, l = M.FEEDS1[data]
            itens.append(feed(t, a, leg(l)))
        dias.append({'iso': iso, 'fase': 1, 'itens': itens})
    return dias


def meses23():
    dias = []
    for fase, ini, fim, reels, car, sun in M.PERIODOS:
        d, ultimo = datetime.date.fromisoformat(ini), datetime.date.fromisoformat(fim)
        usados = set()
        while d <= ultimo:
            k, w = d.strftime('%d/%m'), d.weekday()
            itens = []
            if w in (0, 1, 3, 5):
                titulo, falas, legenda = reels[k]
                itens.append(video(titulo, falas + [M.CHAMADA[fase]], leg(legenda, M.CHAMADA[fase]), ['TikTok', 'YouTube Shorts'], False))
            elif w in (2, 4):
                titulo, lam, falas = car[k]
                lam = lam + [('Comente GUIA para receber o diário de 7 dias.' if fase == 2 else 'Link na bio para conhecer o método.')]
                itens.append(video('Chamada: ' + titulo, falas, leg(titulo + '.', M.CHAMADA[fase]), ['TikTok'], True))
                itens.append(carrossel(titulo, lam, leg(titulo + '. Salve para consultar depois.', M.CHAMADA[fase])))
            else:
                titulo, apoio, falas = sun[k]
                itens.append(video(titulo, falas, leg(titulo + '.'), ['TikTok', 'YouTube Shorts'], True))
                itens.append(feed(titulo, apoio, leg(titulo + '. ' + apoio, M.CHAMADA[fase])))
            usados.add(k)
            dias.append({'iso': d.isoformat(), 'fase': fase, 'itens': itens})
            d += datetime.timedelta(days=1)
        sobra = (set(reels) | set(car) | set(sun)) - usados
        faltam = len(reels) + len(car) + len(sun) - len(usados)
        assert not sobra and not faltam, (fase, sobra, faltam)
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
            '<div class="foot"><div class="who">Luís Manoel<span>Terapeuta naturopata integrativo</span></div><div class="aviso">%s</div></div></div></div>'
            % (tema, ' tall' if h > 1500 else '', h, ac, esc, a, b, c, MK.lockup('#17432f' if tema == 'verde' else '#ffffff'), num, corpo, AVISO))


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
CAPAS_FIXAS = {
    1: (('fundo', 'LuisManoel_10.jpeg', '50% 0'), 'Quem fala', 'com você aqui'),
    2: (('fundo', 'LuisManoel_9.jpeg', '50% 0'), 'Barriga estufada', 'virou rotina?'),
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
            nome = os.path.splitext(arquivo)[0] + '_r.png'
        else:
            im = im.convert('RGB')
            k = min(1.0, 1920.0 / im.height)
            nome = os.path.splitext(arquivo)[0] + '_f.jpg'
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        destino = os.path.join(tempfile.mkdtemp(), nome)
        im.save(destino, quality=92)
        _PRONTAS[arquivo] = (pathlib.Path(destino).as_uri(), im.width, im.height)
    return _PRONTAS[arquivo]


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


def capa(foto, tema, antes, destaque):
    tipo, arquivo, pos = foto
    uri, w, h = preparar(tipo, arquivo)
    t = FOTO_TEMA[tema]
    titulo = antes + ' ' + destaque
    selo = ('<div style="position:absolute;top:276px;left:70px;display:flex;background:%s;border-radius:99px;padding:18px 36px 18px 28px">%s</div>'
            % (t['pill_bg'], MK.lockup(t['pill'], 66)))
    texto = ('<div class="t" style="font-size:%dpx;line-height:1.04;letter-spacing:-.025em;text-shadow:%s">%s<br><span style="color:%s">%s</span></div>'
             % (corpo_titulo(titulo), t['sombra'], html.escape(antes, quote=False), t['destaque'], html.escape(destaque, quote=False)))
    nome = ('<div style="border-top:3px solid %s;padding-top:24px"><div style="font-weight:700;font-size:40px">Luís Manoel</div>'
            '<div style="font-weight:400;font-size:30px">Terapeuta naturopata integrativo</div>'
            '<div style="font-weight:400;font-size:23px;margin-top:8px">%s</div></div>' % (t['linha'], AVISO))
    # texto dentro da area central 1080x1440, que e o recorte mostrado na grade do perfil
    if tipo == 'fundo':
        return ('<div class="art" style="height:1920px;background:#1c0f09;color:%s">'
                '<div style="position:absolute;inset:0;background:url(%s) %s/cover no-repeat"></div>'
                '<div style="position:absolute;inset:0;background:linear-gradient(180deg,%s)"></div>%s'
                '<div style="position:absolute;left:80px;right:80px;bottom:270px;display:flex;flex-direction:column;gap:28px">%s%s</div></div>'
                % (t['texto'], uri, pos, t['veu'], selo, texto, nome))
    r = RECORTE_TEMA[tema]
    return ('<div class="art" style="height:1920px;background:%s;color:%s">'
            '<div class="ring" style="width:900px;height:900px;right:-330px;top:560px;border-color:%s"></div>'
            '<div class="ring" style="width:560px;height:560px;left:-250px;top:940px;border-color:%s"></div>'
            '<img src="%s" style="position:absolute;left:%dpx;top:720px;width:%dpx;-webkit-mask-image:linear-gradient(180deg,#000 0,#000 330px,rgba(0,0,0,.7) 480px,rgba(0,0,0,.25) 630px,transparent 750px)">%s'
            '<div class="mid" style="position:absolute;left:80px;right:70px;top:414px;height:292px;justify-content:flex-start">%s</div>'
            '<div style="position:absolute;left:80px;right:80px;top:1450px">%s</div></div>'
            % (r['fundo'], t['texto'], r['aro'], r['aro'], uri, (1080 - w) // 2, w, selo, texto, nome))


# ---------------- artes com imagem (aprovadas uma a uma): imagem inteira, sombra em cima e embaixo
# carrossel: slides alternam com e sem imagem. {dia: {slide: (foto do Luis, enquadramento)}}
FOTOS_CARROSSEL = {3: {1: ('LuisManoel_10.jpeg', '50% 0'), 3: ('LuisManoel_4.jpeg', '50% 0'), 5: ('LuisManoel_7.jpeg', '50% 0')}}
# post de feed com ilustracao: {dia: (arquivo em imgs/ilustracoes, titulo com a quebra escolhida)}
ILUSTRACOES = {21: ('dia-021.jpg', 'Saiu da rotina?<br>Volte com calma')}
SOMBRA_FOTO = ('linear-gradient(180deg,rgba(122,42,12,.92) 0,rgba(130,46,14,.6) 10%,rgba(150,55,20,0) 21%,'
               'rgba(143,47,16,0) 47%,rgba(143,47,16,.76) 61%,rgba(143,47,16,.96) 74%,#7a2609 100%)')
SOMBRA_ILUSTRA = ('linear-gradient(180deg,#7a2a0c 0,#7e2c0e 9.7%,rgba(150,55,20,.45) 13%,rgba(160,60,24,0) 18%,'
                  'rgba(143,47,16,0) 57%,rgba(143,47,16,.78) 68%,rgba(143,47,16,.96) 80%,#7a2609 100%)')
RODAPE = ('<div class="foot"><div class="who">Luís Manoel<span>Terapeuta naturopata integrativo</span></div>'
          '<div class="aviso">%s</div></div>' % AVISO)


def slide_foto(i, total, foto, pos, corpo):
    uri = pathlib.Path(ROOT, 'imgs', 'luis-manoel', foto).as_uri()
    return ('<div class="art" style="height:1440px;background:#7a2609;--a:#e6f7b8;--k:#6a2306">'
            '<img src="%s" style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:%s">'
            '<div style="position:absolute;inset:0;background:%s"></div>'
            '<div class="top" style="position:absolute;left:90px;right:90px;top:70px">%s<span class="num">%d/%d</span></div>'
            '<div style="position:absolute;left:90px;right:90px;bottom:70px;display:flex;flex-direction:column;gap:30px">%s%s</div></div>'
            % (uri, pos, SOMBRA_FOTO, MK.lockup('#ffffff'), i, total, corpo, RODAPE))


def feed_ilustrado(arquivo, titulo, apoio):
    uri = pathlib.Path(ROOT, 'imgs', 'ilustracoes', arquivo).as_uri()
    return ('<div class="art" style="height:1440px;background:#8f2f10">'
            '<img src="%s" style="position:absolute;left:0;top:140px;width:100%%;height:1300px;object-fit:cover;object-position:28%% 50%%">'
            '<div style="position:absolute;inset:0;background:%s"></div>'
            '<div style="position:absolute;left:90px;top:70px">%s</div>'
            '<div style="position:absolute;left:90px;right:90px;bottom:70px;display:flex;flex-direction:column;gap:24px;text-shadow:0 3px 18px rgba(60,16,0,.55)">'
            '<div class="t" style="font-size:86px">%s</div><div class="sub" style="font-size:40px">%s</div>%s</div></div>'
            % (uri, SOMBRA_ILUSTRA, MK.lockup('#ffffff'), titulo, html.escape(apoio, quote=False), RODAPE))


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
                if i in FOTOS_CARROSSEL.get(d['n'], {}):
                    foto, pos = FOTOS_CARROSSEL[d['n']][i]
                    if i == 1:
                        corpo = ('<div class="kick">Carrossel</div><div class="t" style="font-size:80px">%s</div>'
                                 '<div class="sub" style="font-size:40px">%s</div><div class="go">Arraste →</div>' % (e(it['titulo']), e(texto)))
                    else:
                        corpo = '<div class="kick">%s</div><div class="t" style="font-size:70px">%s</div>' % (e(it['titulo']), e(texto))
                    arte = slide_foto(i, total, foto, pos, corpo)
                out.append((nome, 1440, arte))
        elif it['tipo'] == 'feed':
            nome = '%s/%s_feed.jpg' % (pasta, iso)
            it['artes'] = [nome]
            if d['n'] in ILUSTRACOES:
                arquivo, titulo = ILUSTRACOES[d['n']]
                arte = feed_ilustrado(arquivo, titulo, it['apoio'])
            else:
                arte = peca(it['tema'], 1440, 'Saúde intestinal', '', '%s<div class="sub">%s</div>' % (tit(it['titulo'], 112), e(it['apoio'])))
            out.append((nome, 1440, arte))
        else:
            nome = '%s/%s_capa_%s.jpg' % (pasta, iso, it['tipo'])
            it['artes'] = [nome]
            limpo = it['titulo'].replace('Chamada: ', '')
            if it['tipo'] == 'reels' and d['n'] in CAPAS_FIXAS:
                foto, antes, destaque = CAPAS_FIXAS[d['n']]
            else:
                foto, (antes, destaque) = it['foto'], partir(limpo)
            out.append((nome, 1920, capa(foto, it['tema'], antes, destaque)))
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
                    '<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=block"><style>'
                    + CSS + '</style><body>' + ''.join(p[2] for p in parte) +
                    '<script>document.fonts.ready.then(function(){document.querySelectorAll(".mid").forEach(function(m){var n=0;while(m.scrollHeight>m.clientHeight+1&&n++<40){m.querySelectorAll(".t,.sub").forEach(function(t){t.style.fontSize=(parseFloat(getComputedStyle(t).fontSize)*.95)+"px"})}})})</script>')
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


def planilhas(dias):
    for mes in (1, 2, 3):
        with io.open(os.path.join(ARTES, 'programacao-mes-%d.csv' % mes), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f, delimiter=';')
            w.writerow(['Dia', 'Hora sugerida', 'Fase', 'Tipo', 'Formato', 'Redes', 'Título', 'Arquivos de arte', 'Legenda', 'Vídeo', 'Lote de gravação', 'Funil', 'Técnica', 'Origem', 'Referência', 'Frase do público'])
            for d in [x for x in dias if x['fase'] == mes]:
                for it in d['itens']:
                    w.writerow([d['n'], it['hora'], FASES[d['fase']], it['nome'], it['formato'].replace('×', 'x'),
                                ', '.join(CANAL[r] for r in it['redes']), it['titulo'], ' | '.join(it['artes']), it['legenda'],
                                'A gravar' if 'falas' in it else '', it.get('lote', ''), it['funil'], it['tecnica'], it['origem'], it['ref'] or 'sugerida', it['frase']])


def roteiros_luis(dias, fase):
    e = lambda t: html.escape(t, quote=False)
    blocos, n = [], 0
    for d in [x for x in dias if x['fase'] == fase]:
        for it in d['itens']:
            if 'falas' not in it:
                continue
            n += 1
            if (n - 1) % 10 == 0:
                blocos.append('<h2>Lote %d · vídeos %d a %d</h2>' % ((n - 1) // 10 + 1, n, n + 9))
            redes = ' · '.join(CANAL[r] for r in it['redes'])
            blocos.append('<div class="v"><div class="top"><span>Vídeo %d · dia %d</span><span>%s</span></div><h3>%s</h3>%s<div class="x">Publica em: <b>%s</b></div></div>' % (
                n, d['n'], 'Reels · até 50 s' if it['tipo'] == 'reels' else 'Story · até 30 s', e(it['titulo']),
                ''.join('<div class="f"><span>%s</span><div>%s</div></div>' % (t, e(x)) for t, x in it['falas']), redes))
    corpo = ('<h1>Luís, seus vídeos<br>do mês %d</h1><p>Fase: <b>%s</b>. Os vídeos vão para Reels, Story, TikTok e Shorts, conforme indicado em cada um. '
             'São <b>3 lotes de gravação, 10 vídeos por dia</b>. Grave direto na câmera do celular, na vertical (1080×1920). Pode falar com as suas palavras, sem prometer cura, resultado ou prazo. '
             'Aviso na tela: "%s"</p><button class="btn" onclick="window.print()">Gerar PDF</button><p style="font-size:14px">Na janela de impressão, escolha <b>Salvar como PDF</b>.</p>%s'
             % (fase, FASES[fase], AVISO, ''.join(blocos)))
    pagina = ('<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">'
              '<title>Desparasitação Descomplicada · Roteiros do mês %d</title><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap" rel="stylesheet"><style>'
              % fase + G1['DOC_CSS'] + '</style>' + MK.FAVICON + '</head><body><main>' + MK.FAIXA + corpo + '</main></body></html>\n')
    io.open(os.path.join(ROOT, 'calendario', 'roteiros-luis-mes%d.html' % fase), 'w', encoding='utf-8', newline='\n').write(pagina)
    return n


def dados_meses(dias):
    """arquivos de dados usados pelos botoes de mes da central (equipe) e do calendario do Luis"""
    def grava(nome, var, obj):
        js = 'var %s=%s;\n' % (var, json.dumps(obj, ensure_ascii=False).replace('</', '<\\/'))
        io.open(os.path.join(ROOT, 'calendario', nome), 'w', encoding='utf-8', newline='\n').write(js)
    campos = ('tipo', 'nome', 'titulo', 'redes', 'tecnica', 'origem', 'ref', 'falas', 'laminas', 'apoio', 'legenda')
    grava('dados-meses.js', 'MESES', {str(m): [{'n': d['n'], 'itens': [{k: it[k] for k in campos if k in it} for it in d['itens']]}
                                              for d in dias if d['fase'] == m] for m in (2, 3)})
    # para o Luis: so os videos, sem tecnica, funil ou origem
    sigla = {'IG Reels': 'IG', 'IG Stories': 'IG', 'TikTok': 'TT', 'YouTube Shorts': 'YT'}
    luis = {}
    for m in (2, 3):
        lista = []
        for i, d in enumerate([x for x in dias if x['fase'] == m], 1):
            v = next(it for it in d['itens'] if 'falas' in it)
            car = next((it['titulo'] for it in d['itens'] if it['tipo'] == 'carrossel'), '')
            lista.append({'n': d['n'], 'v': i, 'principal': v['tipo'] == 'reels', 'titulo': v['titulo'], 'tela': v['titulo'].replace('Chamada: ', ''),
                          'falas': v['falas'], 'redes': [sigla[r] for r in v['redes']], 'quando': 'Lote %d' % v['lote'], 'carrossel': car})
        luis[str(m)] = lista
    grava('dados-luis.js', 'MESES_LUIS', luis)


def pagina(dias):
    modelo = io.open(os.path.join(AQUI, 'programacao_modelo.html'), encoding='utf-8').read()
    publico = [{k: v for k, v in d.items() if k != 'iso'} for d in dias]
    js = json.dumps({'dias': publico, 'fases': {str(k): v for k, v in FASES.items()},
                     'funil': {str(k): [T.FUNIL[k], T.OBJETIVO[k]] for k in FASES}}, ensure_ascii=False).replace('</', '<\\/')
    io.open(os.path.join(ROOT, 'calendario', 'programacao.html'), 'w', encoding='utf-8', newline='\n').write(modelo.replace('__DATA__', js))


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
                it['lote'] = (cont[d['fase']] - 1) // 10 + 1
    assert all(v == 30 for v in cont.values()), cont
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
    pecas = [p for d in dias for p in artes_do_dia(d)]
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
    planilhas(dias)
    dados_meses(dias)
    for fase in (2, 3):
        print('roteiros mes', fase, roteiros_luis(dias, fase), 'videos')
    pagina(dias)
    faltando = [p[0] for p in pecas if not os.path.exists(os.path.join(ARTES, p[0]))]
    assert not faltando, faltando[:5]
    print('ok')


main()
