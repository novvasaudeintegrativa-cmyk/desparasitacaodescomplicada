# -*- coding: utf-8 -*-
"""Gera live/conteudo.html (central de conteudo) a partir dos roteiros .md.
Uso, na raiz do projeto:  python marketing/explosion/gerar_conteudo.py
Para mudar um roteiro, edite o .md e rode de novo."""
import io, os, re, glob, json, html, subprocess, pathlib, shutil, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REELS = os.path.join(ROOT, 'marketing', 'Instagram', 'Reels', 'Roteiros Videos')


def read(p):
    return io.open(p, encoding='utf-8').read()


def clean(t):
    t = t.strip().strip('*').strip()
    if len(t) > 1 and t[0] == t[-1] == '"' and t.count('"') == 2:
        t = t[1:-1]
    return t.strip()


def roteiros():
    out = []
    for f in sorted(glob.glob(os.path.join(REELS, '*', '*.md'))):
        s = read(f)
        tec = s.split('\n')[0].lstrip('# ').split('·')[0].strip()
        for b in re.split(r'(?m)^(?=## )', s)[1:]:
            h = b.split('\n')[0].lstrip('# ').strip()
            tit = re.search(r'\*\*Título:\*\*\s*(.+)', b)
            if not tit:
                continue
            tema = re.search(r'\*\*(Dor|Desejo|Objeção):\*\*\s*(.+)', b)
            falas = [[a.strip(), clean(c)] for a, c in re.findall(r'(?m)^- \*\*(\d[^*]*?):\*\*\s*(.+)$', b)]
            leg = re.search(r'\*\*Legenda:\*\*\s*(.+)', b)
            out.append({'id': h, 'tipo': h.split()[0], 'tec': tec, 'titulo': clean(tit.group(1)),
                        'tema': clean(tema.group(2)) if tema else '', 'falas': falas,
                        'legenda': clean(leg.group(1)) if leg else ''})
    # 10 modelos sobre a mesma dor (tema 5), em tabela
    s = read(os.path.join(REELS, '01-publico-dores-desejos-objecoes-e-10-roteiros.md'))
    for b in re.split(r'(?m)^(?=### Roteiro )', s)[1:]:
        b = re.split(r'(?m)^## ', b)[0]
        h = b.split('\n')[0]
        m = re.match(r'### Roteiro (\d+) · ([^(]+)', h)
        tit = re.search(r'\*\*Título do Reels:\*\*\s*(.+)', b)
        falas = []
        for line in b.split('\n'):
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if line.startswith('|') and len(c) >= 3 and re.match(r'\d', c[0]):
                falas.append([c[0] + ' · ' + clean(c[1]), clean(c[2])])
        leg = re.search(r'\*\*Legenda:\*\*\s*(.+)', b)
        out.append({'id': 'Modelo ' + m.group(1), 'tipo': 'Modelos', 'tec': m.group(2).strip(),
                    'titulo': clean(tit.group(1)) if tit else m.group(2).strip(),
                    'tema': 'Já tentei uma receita, depois outra, e fiquei com mais dúvida do que antes.',
                    'falas': falas, 'legenda': clean(leg.group(1)) if leg else ''})
    return out


# script de abertura (nao existe nos .md)
ABERTURA = {'id': 'Abertura', 'tipo': 'Abertura', 'tec': 'Apresentação', 'titulo': 'Quem fala com você aqui',
            'tema': 'Apresentar o Luís e o que o perfil entrega.',
            'falas': [['0–5s · Gancho', 'Se você já se perdeu em tanta informação sobre saúde intestinal, fica aqui.'],
                      ['5–22s · Quem sou', 'Meu nome é Luís Manoel, sou terapeuta naturopata integrativo.'],
                      ['22–40s · O que tem aqui', 'Neste perfil eu explico em linguagem simples o que observar, quais cuidados ter e quando procurar um profissional. Sem promessa e sem susto.'],
                      ['40–50s · Chamada', 'Segue o perfil e me conta nos comentários qual é a sua maior dúvida.']],
            'legenda': 'Prazer, eu sou o Luís. Qual é a sua dúvida? Conteúdo educativo. Não substitui avaliação profissional.'}

# final de crescimento por tipo de roteiro (substitui o convite da Live)
CTA = {'Dor': ('Se você se reconheceu, segue o perfil: vou explicar mais sobre isso.', 'Segue para acompanhar.'),
       'Desejo': ('Salva este vídeo para consultar depois e segue o perfil.', 'Salve e siga o perfil.'),
       'Objeção': ('Manda para quem tem essa dúvida e segue o perfil.', 'Envie para quem precisa ver.'),
       'Modelos': ('Salva, e segue o perfil para as próximas explicações.', 'Salve e siga o perfil.')}
# roteiros cujo corpo so faz sentido com a Live
SO_LIVE = ['Dor 2', 'Dor 3', 'Dor 11', 'Dor 13', 'Desejo 3', 'Desejo 10', 'Desejo 11', 'Desejo 13', 'Desejo 17', 'Desejo 18', 'Desejo 20',
           'Objeção 1', 'Objeção 3', 'Objeção 4', 'Objeção 5', 'Objeção 10', 'Objeção 11', 'Objeção 13', 'Objeção 18', 'Objeção 20']

SEMANAS = [
    ('Semana 1', '07 a 13/12', 'Arrumar a casa e gerar identificação', 'Perfil ajustado, 4 Reels e 2 carrosséis no ar. Anotar os números de partida.'),
    ('Semana 2', '14 a 20/12', 'Conteúdo que a pessoa salva', 'Ver qual Reels da semana 1 trouxe mais seguidores. Convidar 1 perfil para publicação em collab.'),
    ('Semana 3', '21 a 27/12', 'Confiança e segurança', 'Semana de Natal: deixar tudo programado. Segunda collab, se a primeira funcionar.'),
    ('Semana 4', '28/12 a 05/01', 'Constância e repetir o que funcionou', 'Regravar o melhor gancho. Opcional: impulsionar o melhor Reels com pouco valor.'),
]

# carrosseis: id -> (titulo, laminas)
CARROS = {
    'C1': ('Comece aqui: o que tem neste perfil', ['Perdida em tanta informação sobre saúde intestinal?', 'Quem fala: Luís Manoel, terapeuta naturopata integrativo.', 'Aqui tem: o que observar, em linguagem simples.', 'Aqui tem: cuidados e contraindicações.', 'Aqui não tem: promessa de cura nem receita milagrosa.', 'Siga e comente a sua dúvida.']),
    'C2': ('O que anotar antes de falar com um profissional', ['Vai a uma consulta? Anote isto antes.', 'O que sente e desde quando.', 'Como está o funcionamento do intestino na semana.', 'O que come, quanta água bebe e como dorme.', 'Remédios, chás e suplementos que usa.', 'Sangue nas fezes, febre, dor forte ou perda de peso sem explicação: procure atendimento logo.', 'Salve para a próxima consulta.']),
    'C3': ('FODMAPs em linguagem simples', ['Alguns alimentos parecem estufar mais?', 'FODMAPs são carboidratos que o intestino fermenta.', 'Estão em alimentos comuns, como trigo, cebola, alho, leite e algumas frutas.', 'A sensibilidade muda de pessoa para pessoa.', 'Cortar por conta própria e por muito tempo pode empobrecer a alimentação.', 'Retirada e reintrodução pedem orientação profissional.', 'Salve e envie para quem pergunta.']),
    'C4': ('Uma refeição com mais atenção', ['Como foi a sua última refeição?', 'Sentar e deixar o celular de lado.', 'Mastigar com calma.', 'Variar o prato: folhas, legumes, fontes de fibra.', 'Beber água ao longo do dia.', 'Notar como se sente depois e anotar.', 'Salve para testar hoje.']),
    'C5': ('Natural também tem contraindicação', ['Se é natural, pode à vontade?', 'Planta é ativa no corpo.', 'Existe quantidade e tempo de uso.', 'Pode interagir com remédios.', 'Gestantes, lactantes, crianças e quem tem condição de saúde: avaliação antes.', 'Salve e siga para mais cuidados.']),
    'C6': ('Ceia com atenção, sem culpa', ['Hoje tem ceia. Quatro lembretes.', 'Comer devagar e saborear.', 'Servir porções que fazem sentido para você.', 'Manter água por perto.', 'Amanhã é vida normal: sem castigo e sem dieta radical.', 'Envie para a família.']),
    'C7': ('5 perguntas antes de começar qualquer cuidado', ['Antes de começar algo novo, pergunte:', 'Quem está me orientando?', 'Há contraindicação para mim?', 'Preciso de avaliação antes?', 'O que devo observar?', 'Quando devo parar e procurar atendimento?', 'Salve as 5 perguntas.']),
    'C8': ('Uma rotina pequena para começar o ano', ['Ano novo sem promessa impossível.', 'Escolha um hábito só.', 'Água: deixe visível.', 'Refeição: um momento sem tela.', 'Sono: um horário para desacelerar.', 'Anote por 7 dias e ajuste.', 'Siga para acompanhar.']),
}

# videos curtos de stories (20 a 30 s) para os dias sem Reels: data -> (titulo, falas, texto na tela)
STORIES = {
    '09/12': ('Convite para o carrossel: comece aqui', ['Se você chegou agora, seja bem-vinda.', 'Fiz um post explicando o que você vai encontrar aqui no perfil.', 'Passa lá, e comenta a sua dúvida.'], 'Comece aqui'),
    '11/12': ('O que anotar antes da consulta', ['Você vai a uma consulta e na hora esquece o que queria falar?', 'Coloquei no post de hoje o que vale anotar antes.', 'Salva para a próxima.'], 'Anote antes da consulta'),
    '13/12': ('Bastidor e sua pergunta', ['Hoje quero te mostrar um pouco de onde eu preparo esses conteúdos.', 'E quero ouvir você: qual é a sua maior dúvida sobre saúde intestinal?', 'Escreve aqui nos comentários.'], 'Qual é a sua dúvida?'),
    '16/12': ('FODMAPs em linguagem simples', ['Já ouviu falar em FODMAPs?', 'Expliquei no post de hoje, sem complicação.', 'E um aviso: não saia cortando alimentos por conta própria.'], 'FODMAPs sem complicação'),
    '18/12': ('Uma refeição com mais atenção', ['Pensa na sua última refeição: você estava no celular?', 'No post de hoje tem um passo a passo simples de atenção.', 'Testa hoje e me conta.'], 'Refeição com atenção'),
    '20/12': ('Respondendo uma pergunta', ['Chegou esta pergunta aqui: [ler a pergunta escolhida].', '[Explicar de forma geral, em linguagem simples, sem avaliar o caso da pessoa.]', 'Para o seu caso, converse com um profissional. Pode mandar a próxima pergunta.'], 'Você perguntou'),
    '23/12': ('Natural também tem contraindicação', ['Se é natural, pode usar à vontade? Não.', 'No post de hoje explico por que planta também pede cuidado.', 'Envia para quem usa chá todo dia.'], 'Natural pede cuidado'),
    '25/12': ('Mensagem de Natal', ['Passando para te desejar um Natal de paz.', 'Aproveita a mesa com calma e sem culpa.', 'Um abraço meu para você e sua família.'], 'Feliz Natal'),
    '27/12': ('Como você está depois da festa?', ['Passou o Natal. Como você está hoje?', 'Nada de castigo ou dieta radical: volta para a sua rotina com calma.', 'Me responde nos comentários: leve ou pesada?'], 'Leve ou pesada?'),
    '30/12': ('5 perguntas antes de começar', ['Ano novo e muita gente querendo começar alguma coisa.', 'Antes, faça cinco perguntas. Estão no post de hoje.', 'Salva para consultar.'], '5 perguntas'),
    '01/01': ('Mensagem de ano novo', ['Feliz ano novo.', 'Sem promessa impossível: escolhe um hábito pequeno para começar.', 'Me conta nos comentários qual vai ser o seu.'], 'Um hábito só'),
    '03/01': ('O que você quer ver em janeiro', ['Quero montar os próximos conteúdos com você.', 'O que você quer que eu explique em janeiro?', 'Escreve nos comentários.'], 'O que você quer ver?'),
    '05/01': ('Agradecimento dos 30 dias', ['Faz um mês que estamos conversando mais por aqui, e eu quero agradecer.', 'Suas perguntas ajudam muita gente que tem a mesma dúvida.', 'Continua comigo, e envia o perfil para quem precisa dessa conversa.'], 'Obrigado'),
}
NO_DIA = ['20/12', '05/01']  # gravar no proprio dia
TEMPOS = ['0–7s', '7–20s', '20–30s']

# (data, dia, semana, formato, referencia, observacao)
R = 'Reels'; C = 'Carrossel'; S = 'Stories'
DIAS = [
    ('07/12', 'Seg', 1, R, 'Abertura', 'Fixar no perfil'), ('08/12', 'Ter', 1, R, 'Dor 1', ''), ('09/12', 'Qua', 1, C, 'C1', 'Fixar no perfil'),
    ('10/12', 'Qui', 1, R, 'Dor 5', ''), ('11/12', 'Sex', 1, C, 'C2', ''), ('12/12', 'Sáb', 1, R, 'Desejo 1', ''), ('13/12', 'Dom', 1, S, '', 'Bastidor e pergunta aos seguidores'),
    ('14/12', 'Seg', 2, R, 'Desejo 14', ''), ('15/12', 'Ter', 2, R, 'Dor 4', ''), ('16/12', 'Qua', 2, C, 'C3', ''),
    ('17/12', 'Qui', 2, R, 'Desejo 6', ''), ('18/12', 'Sex', 2, C, 'C4', ''), ('19/12', 'Sáb', 2, R, 'Desejo 15', 'Dia de gravar o 2º lote'), ('20/12', 'Dom', 2, S, '', 'Responder uma pergunta em vídeo'),
    ('21/12', 'Seg', 3, R, 'Objeção 16', ''), ('22/12', 'Ter', 3, R, 'Objeção 17', ''), ('23/12', 'Qua', 3, C, 'C5', ''),
    ('24/12', 'Qui', 3, R, 'Desejo 5', 'Programar antes'), ('25/12', 'Sex', 3, C, 'C6', 'Programar antes'), ('26/12', 'Sáb', 3, R, 'Dor 12', 'Programar antes'), ('27/12', 'Dom', 3, S, '', 'Enquete leve'),
    ('28/12', 'Seg', 4, R, 'Dor 7', ''), ('29/12', 'Ter', 4, R, 'Desejo 19', ''), ('30/12', 'Qua', 4, C, 'C7', ''),
    ('31/12', 'Qui', 4, R, 'Dor 19', 'Programar antes'), ('01/01', 'Sex', 4, C, 'C8', 'Programar antes'), ('02/01', 'Sáb', 4, R, 'Dor 9', ''), ('03/01', 'Dom', 4, S, '', 'Perguntar o que a pessoa quer ver em janeiro'),
    ('04/01', 'Seg', 4, R, 'Objeção 6', ''), ('05/01', 'Ter', 4, S, '', 'Balanço dos 30 dias e metas do próximo mês'),
]

PAGE = r'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>30 dias de Instagram | Luís Manoel</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Outfit,system-ui,sans-serif;background:#fffaf6;color:#2b1d17;line-height:1.55;font-size:16.5px}
.wrap{max-width:1160px;margin:0 auto;padding:0 20px}
nav{position:sticky;top:0;z-index:9;background:rgba(255,250,246,.95);border-bottom:1px solid #f6ddcc}
nav .wrap{display:flex;gap:18px;overflow-x:auto;padding-top:13px;padding-bottom:13px;white-space:nowrap}
nav a{color:#6d5a52;text-decoration:none;font-weight:500}nav a:hover{color:#c4441b}
header{padding:48px 0 8px}section{padding:38px 0;scroll-margin-top:60px}
.eye{color:#e0600a;font-weight:700;font-size:12.5px;letter-spacing:.18em;text-transform:uppercase}
h1,h2{font-weight:300;line-height:1.15;margin:8px 0 12px}h1{font-size:clamp(32px,5vw,48px)}h2{font-size:clamp(27px,4vw,38px)}
h1 b,h2 b{font-weight:800;color:#e0600a}h3{font-size:19px;line-height:1.3}
.lead{color:#6d5a52;max-width:720px;font-size:18px}
.grid{display:grid;gap:16px;margin-top:20px;grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}
.card{background:#fff;border:1px solid #f6ddcc;border-radius:22px;padding:22px;box-shadow:0 10px 28px rgba(196,68,27,.06);min-width:0}
.tag{display:inline-block;background:#fdeee3;color:#c4441b;border-radius:30px;padding:3px 12px;font-size:12.5px;font-weight:700}
.tag.hot{background:#c4441b;color:#fff}
.mu{color:#6d5a52;font-size:15px}
ul{list-style:none}li{margin-top:6px;padding-left:16px;position:relative}li:before{content:"•";position:absolute;left:0;color:#e0600a}
h4{font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;color:#a0877c;margin:16px 0 4px}
.alert{background:linear-gradient(160deg,#f4936b,#e0603a 55%,#c4441b);color:#fff;border-radius:22px;padding:24px;margin-top:22px}
.alert li:before{color:#fff}
button{font:inherit;cursor:pointer;border:1px solid #f0c9b0;background:#fff;color:#c4441b;border-radius:30px;padding:7px 15px;font-weight:600;font-size:14px}
button:hover,button.on{background:#c4441b;border-color:#c4441b;color:#fff}
.rbtn{display:block;width:100%;text-align:left;border-radius:14px;margin-top:8px;padding:10px 13px}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
input[type=search],select{font:inherit;padding:10px 14px;border:1px solid #f0c9b0;border-radius:14px;background:#fff;color:inherit;max-width:100%}
details{background:#fff;border:1px solid #f6ddcc;border-radius:18px;margin-top:10px}
summary{cursor:pointer;padding:14px 18px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
summary b{flex:1;min-width:180px}
.body{padding:0 18px 18px}
.fala{display:grid;grid-template-columns:150px 1fr;gap:12px;padding:10px 0;border-top:1px solid #f9e8dc}
.fala span{color:#c4441b;font-weight:600;font-size:14px}
.acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px;align-items:center}
.st{font-size:12.5px;font-weight:700;border-radius:30px;padding:3px 11px;background:#f1ece9;color:#6d5a52}
.st.s1{background:#fff1d6;color:#8a5a00}.st.s2{background:#e2f4e6;color:#1d6b35}
.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:15.5px}td,th{text-align:left;padding:10px 8px;border-bottom:1px solid #f9e8dc;vertical-align:top}
.steps{counter-reset:s}.num{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#c4441b;color:#fff;font-weight:700;margin-bottom:10px}
footer{padding:30px 0 50px;color:#a0877c;font-size:14px}
@media(max-width:600px){.fala{grid-template-columns:1fr;gap:2px}.grid{grid-template-columns:1fr}}
</style></head><body>
<nav><div class="wrap"><a href="/live/programacao">Programação 3 meses</a><a href="/live/funil">Funil de 90 dias</a><a href="#dias30">30 dias</a><a href="#base">Antes de começar</a><a href="#produzir">Como produzir</a><a href="#mlabs">mLabs</a><a href="#crescer">Crescimento</a><a href="#roteiros">Roteiros</a><a href="#cortes">Cortes da VSL</a><a href="/live/plano#instagram">Plano completo</a></div></nav>
<header><div class="wrap"><span class="eye">Central de conteúdo · @terapeutaluismanoel</span>
<h1>30 dias para <b>crescer o Instagram</b></h1>
<p class="lead">De 07/12 a 05/01. O objetivo agora é ganhar seguidores com conteúdo útil. Sem venda e sem convite para a Live neste período. O mesmo vídeo vertical vai para TikTok e Shorts.</p>
<p style="margin-top:16px"><a href="/live/roteiros-luis" style="display:inline-block;background:#c4441b;color:#fff;text-decoration:none;font-weight:700;border-radius:40px;padding:13px 24px">Documento para o Luís: os 30 roteiros →</a> <a href="/live/calendario" style="display:inline-block;margin-top:8px;color:#c4441b;border:1px solid #f0c9b0;background:#fff;text-decoration:none;font-weight:700;border-radius:40px;padding:12px 22px">Calendário visual →</a></p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr))"><div class="card"><span class="tag">Por semana</span><h3 style="margin-top:10px">4 Reels</h3><p class="mu">Segunda, terça, quinta e sábado. É o que alcança quem ainda não segue.</p></div>
<div class="card"><span class="tag">Por semana</span><h3 style="margin-top:10px">2 carrosséis</h3><p class="mu">Quarta e sexta. Feitos para salvar e enviar.</p></div>
<div class="card"><span class="tag">Todo dia</span><h3 style="margin-top:10px">3 a 5 stories</h3><p class="mu">Enquete, caixinha e bastidor. Mantêm quem chegou.</p></div>
<div class="card"><span class="tag">Todo dia</span><h3 style="margin-top:10px">30 a 45 min</h3><p class="mu">Responder tudo e comentar de verdade em 10 perfis do tema.</p></div></div>
</div></header>

<section id="base"><div class="wrap"><span class="eye">05 e 06 de dezembro</span><h2>Antes do <b>dia 1</b></h2><div class="grid">
<div class="card"><h3>Perfil</h3><ul><li>Nome: Luís Manoel · Terapeuta Naturopata.</li><li>Bio em 3 linhas: "Saúde intestinal em linguagem simples", "O que observar e quais cuidados ter", "Conteúdo educativo".</li><li>Um link só na bio.</li><li>Destaques: Comece aqui, Dúvidas, Bastidores, Cuidados.</li></ul></div>
<div class="card"><h3>Números de partida</h3><ul><li>Tirar print dos Insights dos últimos 30 dias.</li><li>Anotar seguidores, alcance e visitas ao perfil.</li><li>Sem isso não dá para saber quanto cresceu.</li></ul></div>
<div class="card"><h3>1º lote de gravação</h3><ul><li>Vídeos 1 a 13: Reels e stories das semanas 1 e 2.</li><li>Montar os carrosséis C1 e C2.</li><li>O Luís aprova os textos antes de gravar.</li></ul></div></div></div></section>

<section id="dias30"><div class="wrap"><span class="eye">Calendário</span><h2>A estrutura dos <b>30 dias</b></h2>
<p class="lead">Toque no conteúdo para abrir o roteiro ou as lâminas. Marque cada dia publicado.</p><p class="mu" id="prog" style="margin-top:8px"></p><div id="semanas"></div></div></section>

<section id="produzir"><div class="wrap"><span class="eye">Produção em lote</span><h2>Como produzir, <b>em 5 passos</b></h2>
<p class="lead">Dois lotes: até 06/12 os vídeos 1 a 13; em 19/12 os vídeos 15 a 29. Cerca de 2 horas cada. Os vídeos 14 e 30 são gravados no dia.</p>
<div class="grid">
<div class="card"><span class="num">1</span><h3>Preparar</h3><span class="tag">Marketing · 20 min</span><ul><li>Abrir os roteiros do lote e o Luís ler em voz alta uma vez.</li><li>Celular na vertical, lente limpa, apoiado na altura dos olhos.</li><li>Luz de janela de frente. Ambiente silencioso, consultório.</li></ul></div>
<div class="card"><span class="num">2</span><h3>Gravar</h3><span class="tag">Luís · 10 min por vídeo</span><ul><li>Enquadrar do peito para cima, olhando para a lente.</li><li>Um bloco de fala por vez; errou, repete só o bloco.</li><li>Microfone de lapela ou celular a menos de 1 metro.</li><li>Deixar 2 segundos de silêncio no começo e no fim.</li></ul></div>
<div class="card"><span class="num">3</span><h3>Editar</h3><span class="tag">Edição · 20 min por vídeo</span><ul><li>CapCut, 1080×1920, cortar pausas.</li><li>Legenda automática, corrigida à mão.</li><li>Título na tela nos 3 primeiros segundos.</li><li>Fixo: "Conteúdo educativo. Não substitui avaliação profissional."</li></ul></div>
<div class="card"><span class="num">4</span><h3>Revisar</h3><span class="tag">Marketing e Luís</span><ul><li>Sem promessa de cura, resultado ou prazo.</li><li>Nada dizendo que a pessoa "tem" uma condição, sem nome de doença.</li><li>Um convite só no final: seguir, salvar, enviar ou comentar.</li><li>Casos do consultório só com autorização.</li></ul></div>
<div class="card"><span class="num">5</span><h3>Publicar</h3><span class="tag">Marketing · 15 min por dia</span><ul><li>Agendar pela mLabs para Instagram, TikTok e Shorts, com a legenda do roteiro. Sem marca d'água de outro app. No TikTok, o carrossel vai no modo foto.</li><li>Sugestão de horário: entre 18h e 20h; ajustar pelos Insights.</li><li>Responder comentários e directs no mesmo dia.</li><li>Anotar envios, salvamentos e seguidores que o post trouxe.</li></ul></div>
</div></div></section>

<section id="mlabs"><div class="wrap"><span class="eye">Distribuição</span><h2>Publicação pela <b>mLabs</b></h2>
<p class="lead">Um só lugar para agendar Instagram, TikTok e YouTube Shorts. Assinatura a fazer.</p><div class="grid">
<div class="card"><h3>Assinar</h3><ul><li>Teste grátis de 7 dias, sem cartão.</li><li>R$ 29,90 por mês por marca: valor equivalente do plano anual (anúncio do site, consultado em 05/12/2026). Conferir o valor mensal e o total antes de pagar.</li><li>Caixa de entrada com automações é um adicional pago.</li></ul></div>
<div class="card"><h3>Conectar as contas</h3><ul><li>Instagram em conta profissional.</li><li>TikTok e canal do YouTube do Luís.</li><li>O Luís autoriza a conexão. Não enviar senha por mensagem.</li></ul></div>
<div class="card"><h3>Testar nos 7 dias</h3><ul><li>Um Reels, um carrossel e um story agendados.</li><li>O TikTok publicou sozinho, no horário?</li><li>O vídeo saiu como Short (vertical, até 60 s)?</li><li>Story com enquete ou caixinha: se não der para agendar, publicar pelo celular.</li></ul></div>
<div class="card"><h3>Rotina semanal</h3><ul><li>Sexta: editar e revisar os vídeos da semana seguinte.</li><li>Sábado: agendar tudo, com legenda para cada rede.</li><li>Segunda: conferir se saiu nas três redes.</li><li>Domingo: olhar os números. Comentários e directs continuam sendo respondidos todo dia.</li></ul></div>
</div></div></section>

<section id="crescer"><div class="wrap"><span class="eye">Todo domingo, 20 minutos</span><h2>O que medir para <b>crescer</b></h2>
<div class="card scroll" style="margin-top:18px"><table><tr><th>Número</th><th>O que mostra</th><th>Se estiver baixo</th></tr>
<tr><td>Retenção nos 3 primeiros segundos</td><td>Se o gancho segura</td><td>Trocar a primeira frase e o título na tela</td></tr>
<tr><td>Alcance de quem não segue</td><td>Se o Reels está saindo da bolha</td><td>Vídeo mais curto e tema mais comum</td></tr>
<tr><td>Envios e salvamentos</td><td>Se o conteúdo é útil</td><td>Mais listas e passo a passo</td></tr>
<tr><td>Visitas ao perfil que viram seguidor</td><td>Se o perfil convence</td><td>Rever bio, fixados e destaques</td></tr>
<tr><td>Seguidores por post</td><td>O que repetir</td><td>Regravar os 3 melhores com outro gancho</td></tr></table></div>
<p class="mu" style="margin-top:12px">A meta em número de seguidores sai depois do print de partida. No dia 05/01, comparar e definir a do mês seguinte.</p></div></section>

<section id="roteiros"><div class="wrap"><span class="eye">Biblioteca</span><h2>Todos os <b>roteiros de Reels</b></h2>
<p class="lead">O final de cada vídeo já aparece no modo crescimento. Os marcados "guardar para a Live" ficam fora destes 30 dias. O status fica salvo neste aparelho.</p>
<div class="filters"><button type="button" id="mg" class="on">Final: crescimento</button><button type="button" id="ml">Final: Live (guardado)</button></div>
<div class="filters" id="tipos"></div>
<div class="filters"><select id="tec"><option value="">Todas as técnicas</option></select><input type="search" id="q" placeholder="Buscar por palavra"></div>
<p class="mu" id="cont" style="margin-top:12px"></p><div id="lista"></div></div></section>

<section id="cortes"><div class="wrap"><span class="eye">Vídeo que já existe</span><h2>Cortes da <b>VSL</b></h2>
<p class="lead">Material extra, sem gravar de novo. Os arquivos ficam no computador da equipe.</p>
<div class="card scroll" style="margin-top:18px"><table><tr><th>Corte</th><th>Assunto</th><th>Situação</th></tr>
<tr><td>O1</td><td>Quem é o Luís</td><td>Cortado. Só publicar depois de confirmar o número de atendimentos falado no vídeo.</td></tr>
<tr><td>O2</td><td>Informação solta</td><td>Cortado, para aprovação. Pode entrar como Reels extra, com "siga o perfil" na legenda.</td></tr>
<tr><td>O3 a O7</td><td>Receita da internet, jornada, objeções</td><td>Falta cortar</td></tr>
<tr><td>A, B, C</td><td>Montagens para anúncio</td><td>Falta cortar e revisar antes de anunciar</td></tr></table></div></div></section>
<footer><div class="wrap">Uso interno da equipe. Conteúdo educativo. Não substitui avaliação profissional.</div></footer>
<script>
var D=__DATA__;
var $=function(i){return document.getElementById(i)};
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
var store={};try{store=JSON.parse(localStorage.getItem('central')||'{}')}catch(e){}
function save(){try{localStorage.setItem('central',JSON.stringify(store))}catch(e){}}
var NOMES=['A gravar','Gravado','Publicado'];
var byId={};D.r.forEach(function(r){byId[r.id]=r});
function copiar(t,b){var o=b.textContent;function ok(){b.textContent='Copiado';setTimeout(function(){b.textContent=o},1500)}
 navigator.clipboard.writeText(t).then(ok,function(){b.textContent='Não foi possível copiar'})}
var modo='g';
function versao(r){return modo==='g'&&r.g?r.g:r}
function item(r){
 var v=versao(r),d=el('details');d.id='r-'+r.id.replace(/\s/g,'-');
 var s=el('summary');s.appendChild(el('span','tag',r.id));s.appendChild(el('b',null,r.titulo));s.appendChild(el('span','mu',r.tec));
 if(r.live)s.appendChild(el('span','st','guardar para a Live'));var st=el('span');s.appendChild(st);d.appendChild(s);
 var b=el('div','body');if(r.tema)b.appendChild(el('p','mu','Tema: '+r.tema));
 v.falas.forEach(function(f){var l=el('div','fala');l.appendChild(el('span',null,f[0]));l.appendChild(el('div',null,f[1]));b.appendChild(l)});
 var lg=el('div','fala');lg.appendChild(el('span',null,'Legenda'));lg.appendChild(el('div',null,v.legenda));b.appendChild(lg);
 var a=el('div','acts');var c=el('button',null,'Copiar roteiro');c.type='button';
 c.onclick=function(){copiar(r.titulo+'\n\n'+v.falas.map(function(f){return f[0]+'\n'+f[1]}).join('\n\n')+'\n\nLegenda: '+v.legenda,c)};a.appendChild(c);
 var m=el('button',null,'Mudar status');m.type='button';a.appendChild(m);b.appendChild(a);d.appendChild(b);
 function paint(){var v=store[r.id]||0;st.className='st s'+v;st.textContent=NOMES[v]}
 m.onclick=function(){store[r.id]=((store[r.id]||0)+1)%3;save();paint()};paint();
 return d}
var tipo='',lista=$('lista');
function render(){var q=$('q').value.toLowerCase(),t=$('tec').value;lista.textContent='';
 var f=D.r.filter(function(r){return(!tipo||r.tipo===tipo)&&(!t||r.tec===t)&&(!q||JSON.stringify(r).toLowerCase().indexOf(q)>-1)});
 f.forEach(function(r){lista.appendChild(item(r))});$('cont').textContent=f.length+' roteiros'}
[['','Todos'],['Abertura','Abertura'],['Dor','Dores'],['Desejo','Desejos'],['Objeção','Objeções'],['Modelos','10 modelos'],['Stories','Stories']].forEach(function(x,i){var b=el('button',i?'':'on',x[1]);b.type='button';
 b.onclick=function(){tipo=x[0];[].forEach.call($('tipos').children,function(c){c.className=''});b.className='on';render()};$('tipos').appendChild(b)});
D.r.map(function(r){return r.tec}).filter(function(v,i,a){return a.indexOf(v)===i}).forEach(function(t){var o=el('option',null,t);o.value=t;$('tec').appendChild(o)});
$('q').oninput=render;$('tec').onchange=render;render();
function abrir(id){tipo='';$('q').value='';$('tec').value='';[].forEach.call($('tipos').children,function(c,i){c.className=i?'':'on'});render();
 var d=$('r-'+id.replace(/\s/g,'-'));d.open=true;d.scrollIntoView({behavior:'smooth',block:'center'})}
function botao(id){var r=byId[id],b=el('button','rbtn',id+' · '+r.titulo);b.type='button';b.onclick=function(){abrir(id)};return b}
function modoSet(m){modo=m;$('mg').className=m==='g'?'on':'';$('ml').className=m==='l'?'on':'';render()}
$('mg').onclick=function(){modoSet('g')};$('ml').onclick=function(){modoSet('l')};
function abrirC(k){var d=$('c-'+k);d.open=true;d.scrollIntoView({behavior:'smooth',block:'center'})}
function progresso(){var n=D.dias.filter(function(x){return store['d30'+x[0]]}).length;$('prog').textContent=n+' de '+D.dias.length+' dias publicados'}
var hoje=new Date(),hj=('0'+hoje.getDate()).slice(-2)+'/'+('0'+(hoje.getMonth()+1)).slice(-2);
D.semanas.forEach(function(w,i){var box=el('div');box.style.marginTop='30px';
 box.appendChild(el('span','tag',w[0]+' · '+w[1]));var h=el('h3',null,w[2]);h.style.marginTop='8px';box.appendChild(h);box.appendChild(el('p','mu',w[3]));
 var g=el('div','grid');g.style.gridTemplateColumns='repeat(auto-fill,minmax(240px,1fr))';
 D.dias.forEach(function(x,n){if(x[2]!==i+1)return;var c=el('div','card');c.style.padding='16px';
  c.appendChild(el('span','tag'+(x[0]===hj?' hot':''),'Dia '+(n+1)+' · '+x[1]+' '+x[0]));var f=el('h4',null,x[3]);c.appendChild(f);
  if(x[3]==='Reels')c.appendChild(botao(x[4]));
  else if(x[3]==='Carrossel'){var b=el('button','rbtn',D.carros[x[4]][0]);b.type='button';b.onclick=function(){abrirC(x[4])};c.appendChild(b)}
  if(x[3]!=='Reels'){c.appendChild(botao('Stories '+x[0]))}
  if(x[5]){var o=el('p','mu',x[5]);o.style.marginTop='8px';c.appendChild(o)}
  var l=el('label','acts'),k=el('input');k.type='checkbox';k.checked=!!store['d30'+x[0]];k.onchange=function(){store['d30'+x[0]]=k.checked;save();progresso()};l.appendChild(k);l.appendChild(el('span','mu','Publicado'));c.appendChild(l);g.appendChild(c)});
 box.appendChild(g);
 D.dias.forEach(function(x){if(x[2]!==i+1||x[3]!=='Carrossel')return;var car=D.carros[x[4]],d=el('details');d.id='c-'+x[4];
  var sm=el('summary');sm.appendChild(el('span','tag','Carrossel '+x[0]));sm.appendChild(el('b',null,car[0]));d.appendChild(sm);
  var bd=el('div','body');car[1].forEach(function(t,n){var l=el('div','fala');l.appendChild(el('span',null,'Lâmina '+(n+1)));l.appendChild(el('div',null,t));bd.appendChild(l)});
  var a=el('div','acts'),cp=el('button',null,'Copiar carrossel');cp.type='button';cp.onclick=function(){copiar(car[0]+'\n\n'+car[1].map(function(t,n){return 'Lâmina '+(n+1)+': '+t}).join('\n')+'\n\nLegenda: '+car[0]+'. Conteúdo educativo. Não substitui avaliação profissional.',cp)};a.appendChild(cp);bd.appendChild(a);d.appendChild(bd);box.appendChild(d)});
 $('semanas').appendChild(box)});
progresso();
</script>
</body></html>
'''


AVISOS = []
DIAS_SEMANA = {'Seg': 'Segunda', 'Ter': 'Terça', 'Qua': 'Quarta', 'Qui': 'Quinta', 'Sex': 'Sexta', 'Sáb': 'Sábado', 'Dom': 'Domingo'}

DOC_CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Outfit,Arial,sans-serif;color:#2b1d17;background:#fff;line-height:1.5;font-size:17px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
main{max-width:780px;margin:0 auto;padding:28px 20px 50px}
h1{font-size:34px;line-height:1.15;font-weight:800;color:#c4441b;margin-bottom:12px}
h2{font-size:25px;margin:34px 0 10px;color:#c4441b}p{margin-top:8px}
ul{margin:8px 0 0 20px}li{margin-top:5px}
.dica{font-size:14px;color:#6d5a52}.btn.sec{background:#fdeee3;color:#c4441b}
.btn{border:0;font:inherit;cursor:pointer;display:inline-block;margin-top:16px;background:#c4441b;color:#fff;text-decoration:none;font-weight:700;border-radius:40px;padding:12px 22px}
table{width:100%;border-collapse:collapse;font-size:15px;margin-top:10px}td,th{text-align:left;padding:6px;border-bottom:1px solid #f2d9ca;vertical-align:top}
tr{break-inside:avoid}.box{display:inline-block;width:15px;height:15px;border:1.5px solid #c4441b;border-radius:4px}
.v{border:1.5px solid #f2d0bb;border-radius:16px;padding:16px 18px;margin-top:16px;break-inside:avoid}
.top{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;font-size:13.5px;font-weight:700;color:#c4441b;text-transform:uppercase;letter-spacing:.04em}
h3{font-size:20px;margin:6px 0 4px;line-height:1.3}
.f{display:grid;grid-template-columns:66px 1fr;gap:10px;padding:7px 0;border-top:1px solid #f8e7dc}.f span{font-size:13px;color:#a0877c;padding-top:3px}
.x{font-size:14.5px;color:#6d5a52;margin-top:8px;background:#fdf1e9;border-radius:10px;padding:8px 12px}
.pb{break-before:page}
@page{size:A4;margin:12mm}
@media print{body{font-size:11pt;line-height:1.4}main{padding:0;max-width:none}.acoes{display:none}h1{font-size:26px}h2{font-size:19px;margin:18px 0 6px}h3{font-size:16px}.v{margin-top:10px;padding:11px 14px}.f{padding:4px 0}.x{font-size:12.5px;margin-top:5px;padding:6px 10px}table{font-size:12.5px}td,th{padding:3.5px 6px}}
@media(max-width:560px){.f{grid-template-columns:1fr;gap:0}}'''


def redes(fmt):
    # o video que chama para um carrossel nao vai para o Shorts (la nao ha carrossel)
    return ['IG', 'TT'] if fmt == C else ['IG', 'TT', 'YT']


def onde(fmt):
    ig = 'Instagram Reels' if fmt == R else 'Instagram Stories'
    return ' · '.join([ig, 'TikTok'] + (['YouTube Shorts'] if 'YT' in redes(fmt) else []))


def documento_luis(por):
    e = lambda t: html.escape(t, quote=False)
    linhas, blocos = [], []
    for n, (data, dia, sem, fmt, ref, obs) in enumerate(DIAS, 1):
        if fmt == R:
            x = por[ref]; v = x.get('g', x)
            tipo, titulo, tela, legenda = 'Vídeo principal · até 50 s', x['titulo'], x['titulo'], v['legenda']
            falas = [(f[0].split('·')[0].strip(), f[1]) for f in v['falas']]
        else:
            titulo, f, tela = STORIES[data]
            tipo, legenda = 'Vídeo curto · até 30 s', ''
            falas = list(zip(TEMPOS, f))
        quando = 'Gravar no próprio dia' if data in NO_DIA else ('Lote 1' if n <= 14 else 'Lote 2')
        linhas.append('<tr><td>%d</td><td>%s %s</td><td>%s</td><td>%s</td><td>%s</td><td><span class="box"></span></td></tr>' % (n, dia, data, tipo.split(' ·')[0].replace('Vídeo ', '').capitalize(), e(titulo), ' · '.join(redes(fmt))))
        extra = 'Publica em: <b>%s</b><br>Texto na tela: <b>%s</b>' % (onde(fmt), e(tela))
        if legenda:
            extra += '<br>Legenda do post (equipe): %s' % e(legenda)
        blocos.append('<div class="v"><div class="top"><span>Vídeo %d de 30 · %s, %s</span><span>%s · %s</span></div><h3>%s</h3>%s<div class="x">%s</div></div>' % (
            n, DIAS_SEMANA[dia], data, tipo, quando, e(titulo),
            ''.join('<div class="f"><span>%s</span><div>%s</div></div>' % (e(t), e(fa)) for t, fa in falas), extra))
    corpo = ('''<h1>Luís, seus 30 vídeos<br>de 07/12 a 05/01</h1>
<p>Luís, o objetivo deste primeiro mês é <b>fazer o Instagram, o TikTok e o YouTube Shorts crescerem</b> com conteúdo útil, sem vender nada. O que precisamos de você é constância: um vídeo para cada dia, gravados em lote para não pesar na sua rotina.</p>
<div class="acoes"><a class="btn" href="calendario.html">Ver o calendário</a> <button type="button" class="btn" onclick="window.print()">Gerar PDF</button> <a class="btn sec" href="roteiros-30-dias-luis.pdf" download>Baixar PDF pronto</a><p class="dica">Em "Gerar PDF", escolha o destino <b>Salvar como PDF</b> na janela de impressão.</p></div>
<h2>Onde os vídeos vão aparecer</h2>
<ul><li><b>Instagram:</b> os 17 vídeos principais como Reels e os 13 curtos nos stories.</li>
<li><b>TikTok:</b> os 30 vídeos.</li>
<li><b>YouTube Shorts:</b> 22 vídeos. Os 8 que chamam para um carrossel ficam fora, porque o carrossel não existe lá.</li>
<li>Você grava <b>uma vez só</b> e a equipe publica. Por isso, não cite o nome de uma rede na fala: diga "segue o perfil" e "escreve nos comentários".</li>
<li>Cada roteiro abaixo mostra em quais redes o vídeo sai.</li></ul>
<h2>Para combinarmos antes de começar</h2>
<ul><li>Se você quer aprovar cada vídeo editado antes de ele ser publicado.</li>
<li>Quem responde os comentários e as mensagens no Instagram, no TikTok e no YouTube.</li>
<li>Quais dessas contas já existem, quais precisam ser criadas e como a equipe terá acesso. Não envie senhas por mensagem.</li></ul>
<h2>O que pedimos</h2>
<ul><li><b>Lote 1, até domingo 06/12:</b> vídeos 1 a 13 (cerca de 2 horas). Se não der tudo, grave primeiro os vídeos 1 a 4.</li>
<li><b>Lote 2, no sábado 19/12:</b> vídeos 15 a 29 (cerca de 2 horas).</li>
<li><b>No próprio dia:</b> vídeo 14 (20/12) e vídeo 30 (05/01).</li>
<li>Enviar os arquivos originais para a equipe, com o número do vídeo no nome. A equipe edita, legenda e publica.</li></ul>
<h2>Como gravar</h2>
<ul><li>Celular na vertical, na altura dos olhos, enquadrando do peito para cima.</li>
<li>Grave direto na câmera do celular, não dentro do aplicativo, para o arquivo sair sem marca d'água.</li>
<li>Luz de janela de frente, ambiente silencioso, lente limpa.</li>
<li>Olhe para a lente. Fale um bloco por vez; se errar, repita só aquele bloco.</li>
<li>Espere 2 segundos antes de começar e depois de terminar.</li>
<li>Pode falar com as suas palavras, mantendo o sentido e o final.</li></ul>
<h2>Cuidados no que falar</h2>
<ul><li>Sem promessa de cura, de resultado ou de prazo.</li>
<li>Não dizer que a pessoa "tem" uma condição, nem avaliar caso individual.</li>
<li>Frases como "muita gente me conta" ou "no consultório" só ficam se forem verdade para você. Se não forem, ajuste.</li>
<li>Aviso na tela em todos os vídeos: "Conteúdo educativo. Não substitui avaliação profissional."</li></ul>
<h2 class="pb">Sua lista de controle</h2><p>IG = Instagram · TT = TikTok · YT = YouTube Shorts</p>
<table><tr><th>Nº</th><th>Dia</th><th>Tipo</th><th>Vídeo</th><th>Redes</th><th>Feito</th></tr>''' + ''.join(linhas) + '''</table>
<h2 class="pb">Os roteiros</h2>''' + ''.join(blocos))
    page = ('<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex,nofollow"><title>Luís Manoel · Roteiros dos 30 dias</title>'
            '<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap" rel="stylesheet">'
            '<style>' + DOC_CSS + '</style></head><body><main>' + corpo + '</main></body></html>\n')
    io.open(os.path.join(ROOT, 'live', 'roteiros-luis.html'), 'w', encoding='utf-8', newline='\n').write(page)
    chrome = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    if os.path.exists(chrome):
        pdf = os.path.join(ROOT, 'live', 'roteiros-30-dias-luis.pdf')
        # o Chrome sai com codigo 0 mesmo sem conseguir gravar: gerar num arquivo novo e conferir
        with tempfile.TemporaryDirectory() as tmp:
            novo = os.path.join(tmp, 'doc.pdf')
            res = subprocess.run([chrome, '--headless', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                                  '--user-data-dir=' + os.path.join(tmp, 'perfil'), '--print-to-pdf=' + novo,
                                  pathlib.Path(ROOT, 'live', 'roteiros-luis.html').as_uri()], capture_output=True, timeout=120)
            if not os.path.exists(novo):
                raise SystemExit('PDF NAO gerado: ' + res.stderr.decode('utf-8', 'replace')[-500:])
            try:
                shutil.copyfile(novo, pdf)
            except OSError as erro:
                reserva = os.path.join(tempfile.gettempdir(), 'roteiros-30-dias-luis-novo.pdf')
                shutil.copyfile(novo, reserva)
                AVISOS.append('PDF NAO atualizado (feche o arquivo e rode de novo): %s | copia nova em: %s' % (erro, reserva))
            else:
                print('pdf', os.path.getsize(pdf) // 1024, 'KB')
    else:
        print('Chrome nao encontrado: PDF nao atualizado')


def calendario(por):
    dias = []
    for n, (data, dia, sem, fmt, ref, obs) in enumerate(DIAS, 1):
        d, m = data.split('/')
        if fmt == R:
            x = por[ref]; v = x.get('g', x)
            titulo, tela = x['titulo'], x['titulo']
            falas = [[f[0].split('·')[0].strip(), f[1]] for f in v['falas']]
        else:
            titulo, f, tela = STORIES[data]
            falas = [list(p) for p in zip(TEMPOS, f)]
        dias.append({'n': n, 'iso': '%s-%s-%s' % ('2027' if m == '01' else '2026', m, d), 'data': data, 'dia': DIAS_SEMANA[dia],
                     'principal': fmt == R, 'titulo': titulo, 'tela': tela, 'falas': falas, 'redes': redes(fmt),
                     'quando': 'Gravar no próprio dia' if data in NO_DIA else ('Lote 1' if n <= 14 else 'Lote 2'),
                     'carrossel': CARROS[ref][0] if fmt == C else ''})
    gravar = {'2026-12-06': 'Lote 1: vídeos 1 a 13', '2026-12-19': 'Lote 2: vídeos 15 a 29'}
    js = json.dumps({'dias': dias, 'gravar': gravar}, ensure_ascii=False).replace('</', '<\\/')
    modelo = read(os.path.join(ROOT, 'marketing', 'explosion', 'calendario_modelo.html'))
    io.open(os.path.join(ROOT, 'live', 'calendario.html'), 'w', encoding='utf-8', newline='\n').write(modelo.replace('__DATA__', js))


def main():
    r = [ABERTURA] + roteiros()
    for x in r:
        if x['id'] == 'Abertura':
            continue
        x['live'] = x['id'] in SO_LIVE
        if not x['live']:
            fala, leg = CTA[x['tipo']]
            base = re.sub(r'\s*(Link na bio\.|Live Desparasitação[^.]*\.)', '', x['legenda']).strip()
            x['g'] = {'falas': x['falas'][:-1] + [[x['falas'][-1][0].split('·')[0].strip() + ' · Chamada', fala]],
                      'legenda': base + ' ' + leg + ' Conteúdo educativo.'}
    por = {x['id']: x for x in r}
    reels = [d[4] for d in DIAS if d[3] == R]
    assert len(DIAS) == 30 and len(set(reels)) == len(reels), (len(DIAS), reels)
    for i in reels:
        assert i in por and not por[i].get('live'), i
        v = por[i].get('g', por[i])
        txt = ' '.join(f[1] for f in v['falas']) + v['legenda']
        assert not re.search(r'Live|dia 10|R\$|Link na bio', txt), (i, txt)
    assert all(x['falas'] and x['legenda'] for x in r)
    sem_reels = [d[0] for d in DIAS if d[3] != R]
    assert sorted(sem_reels) == sorted(STORIES), sem_reels
    for d in DIAS:
        if d[3] != R:
            titulo, f, tela = STORIES[d[0]]
            r.append({'id': 'Stories ' + d[0], 'tipo': 'Stories', 'tec': 'Stories', 'titulo': titulo, 'tema': 'Texto na tela: ' + tela,
                      'falas': [[a, b] for a, b in zip(TEMPOS, f)], 'legenda': 'Conteúdo educativo. Não substitui avaliação profissional.', 'live': False})
    documento_luis(por)
    calendario(por)
    data = {'r': r, 'semanas': SEMANAS, 'dias': DIAS, 'carros': CARROS}
    print('reels no calendario:', len(reels))
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    io.open(os.path.join(ROOT, 'live', 'conteudo.html'), 'w', encoding='utf-8', newline='\n').write(PAGE.replace('__DATA__', js))
    print(len(r), 'roteiros ->', 'live/conteudo.html')


main()
if AVISOS:
    raise SystemExit(' / '.join(AVISOS))
