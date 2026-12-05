# Amostra da marca (simbolo + nome) para aprovacao. Rodar da raiz do projeto. Nao altera as artes oficiais.
import io, os, re, sys, base64, subprocess, pathlib, tempfile
from PIL import Image

ROOT = os.getcwd()
SAIDA = os.path.join(ROOT, 'marketing', 'Instagram', 'amostras', 'marca')
sys.path.insert(0, os.path.join(ROOT, 'marketing', 'explosion'))
src = io.open(os.path.join(ROOT, 'marketing', 'explosion', 'gerar_programacao.py'), encoding='utf-8').read().split('\nmain()')[0]
P = {'__file__': os.path.join(ROOT, 'marketing', 'explosion', 'gerar_programacao.py'), '__name__': 'marca'}
exec(src, P)


def svg(nome, cor):
    s = io.open(os.path.join(ROOT, 'imgs', 'marca', nome), encoding='utf-8').read()
    s = re.sub(r'(fill|stroke)="(?!none)[^"]*"', lambda m: '%s="%s"' % (m.group(1), cor), s)
    return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode('utf-8')).decode()


def marca(cor, h=76):
    return ('<span style="display:inline-flex;align-items:center;gap:18px"><img src="%s" style="height:%dpx"><img src="%s" style="height:%dpx"></span>'
            % (svg('icone.svg', cor), h, svg('logo-texto.svg', cor), int(h * .94)))


def com_marca(arte, cor):
    alvo = '<span class="dot"></span>Saúde intestinal'
    assert alvo in arte
    return arte.replace(alvo, marca(cor))


G = P['G1']
titulo, laminas = G['CARROS']['C2']
corpo = '<div class="kick">Carrossel</div>%s<div class="sub">%s</div><div class="go">Arraste →</div>' % (P['tit'](titulo, 108), laminas[0])
pecas = []
for tema, cor in (('laranja', '#ffffff'), ('verde', '#17432f')):
    pecas.append(('carrossel-%s.jpg' % tema, 1440, com_marca(P['peca'](tema, 1440, 'Saúde intestinal', '1/7', corpo), cor)))
for tema, fundo, cor in (('laranja', '#ffffff', '#c4441b'), ('verde', '#2f7d57', '#ffffff')):
    capa = P['capa_foto'](1, tema)
    ini = capa.index('<div style="position:absolute;top:280px')
    fim = capa.index('<div style="position:absolute;left:80px;right:80px;bottom:270px')
    selo = '<div style="position:absolute;top:276px;left:70px;display:flex;background:%s;border-radius:99px;padding:18px 36px 18px 28px">%s</div>' % (fundo, marca(cor, 66))
    pecas.append(('reels-%s.jpg' % tema, 1920, capa[:ini] + selo + capa[fim:]))
P['ARTES'] = SAIDA
P['render'](pecas)

tmp = tempfile.mkdtemp()


def foto(pagina, nome, w, h):
    p = os.path.join(tmp, nome + '.html')
    io.open(p, 'w', encoding='utf-8').write(pagina)
    png = os.path.join(tmp, nome + '.png')
    subprocess.run([P['CHROME'], '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--user-data-dir=' + os.path.join(tmp, 'p'),
                    '--window-size=%d,%d' % (w, h + 160), '--virtual-time-budget=9000', '--screenshot=' + png, pathlib.Path(p).as_uri()], check=True, capture_output=True, timeout=120)
    return Image.open(png).crop((0, 0, w, h)).convert('RGB')


# foto de perfil do novo Instagram
foto('<body style="margin:0;width:1080px;height:1080px;display:grid;place-items:center;background:linear-gradient(160deg,#f08a62,#e0603a 55%%,#c4441b)"><img src="%s" style="width:600px"></body>'
     % svg('icone.svg', '#ffffff'), 'perfil', 1080, 1080).save(os.path.join(SAIDA, 'foto-perfil.jpg'), quality=92)

# cabecalho do documento do Luis
doc = io.open(os.path.join(ROOT, 'calendario', 'roteiros-luis.html'), encoding='utf-8').read()
faixa = '<div style="display:flex;background:linear-gradient(120deg,#f08a62,#e0603a 55%%,#c4441b);border-radius:20px;padding:20px 26px;margin-bottom:22px">%s</div>' % marca('#ffffff', 54)
doc = re.sub(r'(<main[^>]*>)', lambda m: m.group(1) + faixa, doc, count=1)
assert faixa in doc
foto(doc, 'doc', 900, 520).save(os.path.join(SAIDA, 'documento.jpg'), quality=92)

# folha de aprovacao
folha = Image.new('RGB', (2020, 1330), (75, 75, 75))
def poe(nome, x, y, w, h):
    folha.paste(Image.open(os.path.join(SAIDA, nome)).resize((w, h)), (x, y))
poe('reels-laranja.jpg', 10, 10, 405, 720); poe('reels-verde.jpg', 425, 10, 405, 720)
poe('carrossel-laranja.jpg', 840, 10, 540, 720); poe('carrossel-verde.jpg', 1390, 10, 540, 720)
poe('documento.jpg', 10, 750, 970, 560)
avatar = Image.open(os.path.join(SAIDA, 'foto-perfil.jpg')).resize((460, 460))
from PIL import ImageDraw
m = Image.new('L', (460, 460), 0); ImageDraw.Draw(m).ellipse((0, 0, 459, 459), fill=255)
folha.paste(avatar, (1150, 800), m)
folha = folha.crop((0, 0, 1940, 1320))
folha.save(os.path.join(SAIDA, 'folha.jpg'), quality=90)
print('ok')
