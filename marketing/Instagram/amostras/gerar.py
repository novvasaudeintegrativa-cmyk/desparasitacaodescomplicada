# Amostras para aprovacao: carrossel verde com ilustracoes e carrossel laranja com foto. Rodar da raiz do projeto.
import io, os, sys, html, subprocess, pathlib, tempfile
from PIL import Image

ROOT = os.getcwd()
SAIDA = os.path.join(ROOT, 'marketing', 'Instagram', 'amostras')
sys.path.insert(0, os.path.join(ROOT, 'marketing', 'explosion'))
src = io.open(os.path.join(ROOT, 'marketing', 'explosion', 'gerar_programacao.py'), encoding='utf-8').read().split('\nmain()')[0]
P = {'__file__': os.path.join(ROOT, 'marketing', 'explosion', 'gerar_programacao.py'), '__name__': 'amostra'}
exec(src, P)
CARROS = P['G1']['CARROS']
e = lambda t: html.escape(t, quote=False)

ICONES = {
    'prancheta': '<rect x="26" y="20" width="68" height="86" rx="10"/><path d="M45 20v-6h30v6M42 50l7 7 12-13M68 52h14M42 78l7 7 12-13M68 80h14"/>',
    'calendario': '<rect x="18" y="26" width="84" height="76" rx="12"/><path d="M18 48h84M40 15v22M80 15v22M38 66h8M56 66h8M74 66h8M38 84h8M56 84h8"/>',
    'intestino': '<path d="M40 20v16c0 10-18 10-18 24v18c0 22 20 24 30 14M52 36h28c18 0 18 22 0 22H48c-14 0-14 20 0 20h32c16 0 18 24-4 24H66v6"/>',
    'prato': '<circle cx="64" cy="62" r="34"/><circle cx="64" cy="62" r="19"/><path d="M14 24v24c0 8 12 8 12 0V24M20 24v78M110 24c-10 6-10 34 0 40v38"/>',
    'frasco': '<rect x="38" y="38" width="44" height="66" rx="10"/><path d="M45 38V20h30v18M38 62h44M38 84h44M60 66v14M53 73h14"/>',
    'alerta': '<path d="M60 18L106 100H14z"/><path d="M60 46v26M60 86v1"/>',
    'marcador': '<path d="M34 18h52v86L60 84l-26 20z"/>',
}


def icone(nome, tam):
    return ('<svg width="%d" height="%d" viewBox="0 0 120 120" fill="none" stroke="#2f7d57" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
            % (tam, tam, ICONES[nome]))


def disco(nome, d, tam):
    return ('<div style="align-self:center;flex:none;width:%dpx;height:%dpx;border-radius:50%%;background:rgba(255,255,255,.75);display:grid;place-items:center;box-shadow:0 18px 40px rgba(23,67,47,.10)">%s</div>'
            % (d, d, icone(nome, tam)))


def verde():
    titulo, laminas = CARROS['C2']
    nomes = ['prancheta', 'calendario', 'intestino', 'prato', 'frasco', 'alerta', 'marcador']
    out, n = [], len(laminas)
    for i, texto in enumerate(laminas):
        if i == 0:
            corpo = disco(nomes[0], 390, 260) + '<div class="kick">Carrossel</div>' + P['tit'](titulo, 108) + '<div class="sub">%s</div><div class="go">Arraste →</div>' % e(texto)
        elif i == n - 1:
            corpo = disco(nomes[i], 330, 200) + '<div class="card">%s</div><div class="go">Salve e envie</div>' % P['tit'](texto, 90)
        else:
            corpo = disco(nomes[i], 390, 260) + '<div class="kick">%s</div><div class="card">%s</div>' % (e(titulo), P['tit'](texto, 86))
        out.append(P['peca']('verde', 1440, 'Saúde intestinal', '%d/%d' % (i + 1, n), corpo))
    return out


def laranja():
    titulo, laminas = CARROS['C4']
    foto = pathlib.Path(ROOT, 'imgs', 'instagram', 'carrossel-exemplo', 's5.jpg').as_uri()
    n = len(laminas)

    def com_foto(num, corpo):
        return ('<div class="art" style="height:1440px;background:#d9532c">'
                '<div style="position:absolute;left:0;right:0;top:0;height:1100px;background:url(%s) center/cover"></div>'
                '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(120,40,10,.55) 0,rgba(120,40,10,0) 18%%,rgba(224,96,58,0) 34%%,rgba(224,96,58,.9) 56%%,#d9532c 72%%)"></div>'
                '<div class="wrap" style="--a:#e6f7b8;--k:#6a2306"><div class="top"><span class="dot"></span>Saúde intestinal<span class="num">%d/%d</span></div>'
                '<div class="mid" style="justify-content:flex-end;gap:28px;padding-bottom:44px">%s</div>'
                '<div class="foot"><div class="who">Luís Manoel<span>Terapeuta naturopata integrativo</span></div><div class="aviso">%s</div></div></div></div>'
                % (foto, num, n, corpo, P['AVISO']))

    out = []
    for i, texto in enumerate(laminas):
        if i == 0:
            out.append(com_foto(1, '<div class="kick">Carrossel</div>' + P['tit'](titulo, 108) + '<div class="sub">%s</div><div class="go">Arraste →</div>' % e(texto)))
        elif i == 3:
            out.append(com_foto(4, '<div class="kick">%s</div>%s' % (e(titulo), P['tit'](texto, 90))))
        elif i == n - 1:
            out.append(P['peca']('laranja', 1440, 'Saúde intestinal', '%d/%d' % (n, n), '<div class="card">%s</div><div class="go">Salve e envie</div>' % P['tit'](texto, 90)))
        else:
            out.append(P['peca']('laranja', 1440, 'Saúde intestinal', '%d/%d' % (i + 1, n), '<div class="kick">%s</div><div class="card">%s</div>' % (e(titulo), P['tit'](texto, 90))))
    return out


P['ARTES'] = SAIDA
for nome, artes in (('verde-ilustracao', verde()), ('laranja-foto', laranja())):
    P['render']([('%s/%02d.jpg' % (nome, i + 1), 1440, a) for i, a in enumerate(artes)])
    ims = [Image.open(os.path.join(SAIDA, nome, '%02d.jpg' % (i + 1))).resize((360, 480)) for i in range(len(artes))]
    folha = Image.new('RGB', (4 * 370 + 10, ((len(ims) + 3) // 4) * 490 + 10), (70, 70, 70))
    for i, im in enumerate(ims):
        folha.paste(im, (i % 4 * 370 + 10, i // 4 * 490 + 10))
    folha.save(os.path.join(SAIDA, nome + '.jpg'), quality=90)
print('ok')
