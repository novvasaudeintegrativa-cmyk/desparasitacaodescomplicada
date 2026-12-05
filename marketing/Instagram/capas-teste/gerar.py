# Capas de teste (1080x1920) com a foto recortada do Luis. Rodar da raiz do projeto.
import io, os, subprocess, pathlib, tempfile
from PIL import Image

ROOT = os.getcwd()
SAIDA = os.path.join(ROOT, 'marketing', 'Instagram', 'capas-teste')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
FOTO = pathlib.Path(ROOT, 'imgs', 'luis-manoel', 'LuisManoel_2.png').as_uri()

TEMAS = {
    'laranja': dict(fundo='radial-gradient(900px 800px at 80% 38%,#ffb894 0%,rgba(255,184,148,0) 65%),linear-gradient(170deg,#f08a62 0%,#e0603a 50%,#c4441b 100%)',
                    texto='#fff', destaque='#ffe08a', pill_bg='#fff', pill='#c4441b', base='196,68,27', aro='rgba(255,255,255,.28)'),
    'verde': dict(fundo='radial-gradient(900px 800px at 80% 38%,#f4fbf2 0%,rgba(244,251,242,0) 65%),linear-gradient(170deg,#e2f3e3 0%,#cfe9d4 50%,#b4dabf 100%)',
                  texto='#17432f', destaque='#2f7d57', pill_bg='#2f7d57', pill='#fff', base='191,224,200', aro='rgba(47,125,87,.22)'),
}

HTML = '''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap"><style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:Outfit,system-ui,sans-serif;color:%(texto)s;background:%(fundo)s;position:relative;-webkit-font-smoothing:antialiased}
.aro{position:absolute;border:2px solid %(aro)s;border-radius:50%%}
.pill{position:absolute;top:272px;left:80px;display:flex;align-items:center;gap:14px;background:%(pill_bg)s;color:%(pill)s;border-radius:99px;padding:16px 30px;font-weight:700;font-size:30px}
.pill i{width:15px;height:15px;border-radius:50%%;background:currentColor}
h1{position:absolute;top:376px;left:80px;right:60px;font-weight:700;font-size:108px;line-height:1.04;letter-spacing:-.025em}
h1 span{color:%(destaque)s}
.foto{position:absolute;left:0;top:625px;width:1080px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.22))}
.base{position:absolute;left:0;right:0;top:1300px;bottom:0;background:linear-gradient(180deg,rgba(%(base)s,0) 0,rgba(%(base)s,.94) 36%%,rgba(%(base)s,1) 52%%)}
.nome{position:absolute;left:80px;right:80px;top:1500px;border-top:2px solid %(aro)s;padding-top:28px}
.nome b{display:block;font-size:44px}
.nome p{font-weight:400;font-size:32px;margin-top:2px}
.nome small{display:block;font-weight:300;font-size:23px;margin-top:14px}
</style></head><body>
<div class="aro" style="width:900px;height:900px;right:-330px;top:520px"></div>
<div class="aro" style="width:560px;height:560px;left:-250px;top:900px"></div>
<img class="foto" src="%(img)s">
<div class="base"></div>
<div class="pill"><i></i>Saúde intestinal</div>
<h1>Quem fala<br><span>com você aqui</span></h1>
<div class="nome"><b>Luís Manoel</b><p>Terapeuta naturopata integrativo</p><small>Conteúdo educativo. Não substitui avaliação profissional.</small></div>
</body></html>'''

tmp = tempfile.mkdtemp()
for nome, t in TEMAS.items():
    pagina = os.path.join(tmp, nome + '.html')
    png = os.path.join(tmp, nome + '.png')
    io.open(pagina, 'w', encoding='utf-8').write(HTML % dict(t, img=FOTO))
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--user-data-dir=' + os.path.join(tmp, 'perfil'), '--window-size=1080,2080',
                    '--virtual-time-budget=8000', '--screenshot=' + png, pathlib.Path(pagina).as_uri()],
                   check=True, capture_output=True, timeout=90)
    Image.open(png).crop((0, 0, 1080, 1920)).convert('RGB').save(os.path.join(SAIDA, 'dia-001_%s.jpg' % nome), quality=90)

folha = Image.new('RGB', (1110, 980), (70, 70, 70))
for i, nome in enumerate(TEMAS):
    folha.paste(Image.open(os.path.join(SAIDA, 'dia-001_%s.jpg' % nome)).resize((540, 960)), (i * 555 + 7, 10))
folha.save(os.path.join(SAIDA, 'comparacao.jpg'), quality=90)
print('ok')
