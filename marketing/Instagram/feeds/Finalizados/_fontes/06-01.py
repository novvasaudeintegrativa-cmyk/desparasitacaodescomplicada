# -*- coding: utf-8 -*-
"""Monta o feed de 06/01 (1080x1440): foto + texto + logo. Saida em ../06-01-feed.jpg"""
import io, os, sys, subprocess, pathlib, tempfile, shutil
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'marketing', 'explosion'))
import marca as MK

foto = pathlib.Path(AQUI, '06-01-foto-intestino.jpg').as_uri()
ic = lambda d: '<svg viewBox="0 0 24 24" fill="none" stroke="#e0603a" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % d
itens = [(ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'), 'Note os<br>horários'),
         (ic('<path d="M6 3v7a2 2 0 0 0 4 0V3M8 12v9M17 3c-2 1-3 4-3 8h3v10"/>'), 'Anote as<br>refeições'),
         (ic('<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.500 6-11 6-11z"/>'), 'Beba água<br>no dia')]
html = '''<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1440px;overflow:hidden;font-family:Outfit,sans-serif;color:#2b1d17;position:relative}
.f{position:absolute;left:0;top:0;width:1080px;height:1440px;object-fit:cover;transform:scaleX(-1)}
.feixe{position:absolute;left:0;top:0;filter:blur(1px)}.zoom{position:absolute;left:634px;top:420px;width:410px;height:410px;border-radius:50%%;border:10px solid #fff;background:#6e2417 url(__PAR__) no-repeat;background-size:940px 701px;background-position:-425px -88px;box-shadow:0 0 0 6px #ffb27a,0 0 46px 12px rgba(240,120,50,.75),0 24px 50px rgba(0,0,0,.28)}
.logo{position:absolute;left:0;right:0;top:46px;text-align:center}
h1{position:absolute;left:50px;right:50px;top:150px;text-align:center;font-weight:300;font-size:82px;line-height:1.04;letter-spacing:-1px}h1 b{display:block;font-weight:800;color:#e0603a;font-size:96px}
.ap{position:absolute;right:40px;top:1032px;width:410px;font-size:36px;font-weight:600;line-height:1.3;background:linear-gradient(135deg,#f08a62,#e0603a 60%%,#c4441b);color:#fff;padding:28px 32px;border-radius:26px;box-shadow:0 18px 40px rgba(120,40,10,.3)}
.cta{position:absolute;left:64px;top:1146px;background:#e0603a;color:#fff;font-weight:600;font-size:32px;padding:20px 36px;border-radius:60px}
.pe{position:absolute;left:0;right:0;bottom:0;height:150px;background:#fff9f5}
.its{display:flex;justify-content:center;height:104px}
.it{display:flex;align-items:center;gap:18px;padding:0 42px;font-size:27px;line-height:1.15;font-weight:600}.it+.it{border-left:2px solid #f2d9ca}.it svg{width:54px;height:54px}
.av{text-align:center;font-size:21px;color:#8a736a;border-top:1px solid #f2d9ca;padding-top:8px}</style>
<img class="f" src="%s"><svg class="feixe" width="1080" height="1440"><defs><linearGradient id="g" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd9a8" stop-opacity=".85"/><stop offset="1" stop-color="#ff9a4d" stop-opacity=".15"/></linearGradient></defs><polygon points="668,540 430,1085 800,815" fill="url(#g)"/><circle cx="430" cy="1085" r="12" fill="#fff" stroke="#e0603a" stroke-width="6"/></svg><div class="zoom"></div><div class="logo">%s</div>
<h1>Você cuida de todo mundo.<b>E de você?</b></h1>
<div class="ap">Reserve um minuto para notar como está o seu intestino.</div>
<div class="pe"><div class="its">%s</div><div class="av">Conteúdo educativo. Não substitui avaliação profissional.</div></div>''' % (
    foto, MK.lockup('#e0603a', 62), ''.join('<div class="it">%s<span>%s</span></div>' % x for x in itens))
html = html.replace('__PAR__', pathlib.Path(ROOT, 'imgs', 'Parasitas.png').as_uri())
tmp = tempfile.mkdtemp()
h = os.path.join(tmp, 'p.html'); png = os.path.join(tmp, 'p.png')
io.open(h, 'w', encoding='utf-8').write(html)
subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                '--user-data-dir=' + os.path.join(tmp, 'u'), '--window-size=1080,1440', '--virtual-time-budget=8000', '--screenshot=' + png, pathlib.Path(h).as_uri()], check=True, capture_output=True)
Image.open(png).convert('RGB').save(os.path.join(AQUI, '..', '06-01-feed.jpg'), quality=93)
shutil.rmtree(tmp, ignore_errors=True)
print('ok')
