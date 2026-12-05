# -*- coding: utf-8 -*-
"""Marca Desparasitacao Descomplicada (simbolo + nome) usada nas artes e nos documentos."""
import io, os, re, base64

_PASTA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'imgs', 'marca')


def _svg(nome, cor):
    s = io.open(os.path.join(_PASTA, nome), encoding='utf-8').read()
    s = re.sub(r'(fill|stroke)="(?!none)[^"]*"', lambda m: '%s="%s"' % (m.group(1), cor), s)
    return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode('utf-8')).decode()


def lockup(cor, h=76):
    return ('<span style="display:inline-flex;align-items:center;gap:18px"><img src="%s" style="height:%dpx"><img src="%s" style="height:%dpx"></span>'
            % (_svg('icone.svg', cor), h, _svg('logo-texto.svg', cor), int(h * .94)))


# faixa do topo das paginas em calendario/ (caminho relativo: funciona no site, no arquivo local e no PDF)
FAIXA = ('<div class="marca" style="display:flex;align-items:center;gap:14px;background:linear-gradient(120deg,#f08a62,#e0603a 55%,#c4441b);'
         'border-radius:18px;padding:15px 22px;margin-bottom:20px;-webkit-print-color-adjust:exact;print-color-adjust:exact">'
         '<img src="../imgs/marca/icone.svg" alt="" style="height:46px"><img src="../imgs/marca/logo-texto.svg" alt="Desparasitação Descomplicada" style="height:43px"></div>')
FAVICON = '<link rel="icon" type="image/svg+xml" href="../imgs/marca/favicon.svg">'
