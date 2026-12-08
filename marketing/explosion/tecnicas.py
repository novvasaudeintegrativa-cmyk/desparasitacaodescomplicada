# -*- coding: utf-8 -*-
"""Tecnica de copy e etapa do funil de cada peca (informacao para a revisao da equipe; nao vai para o Luis).
As chaves sao as datas internas usadas nos geradores."""

FUNIL = {1: 'Topo', 2: 'Meio', 3: 'Fundo'}
OBJETIVO = {1: 'Descobrir: alcançar quem ainda não conhece. Pede seguir, salvar ou enviar. Sem venda.',
            2: 'Mudar a consciência: quem já segue muda a forma de pensar. Pede o diário (GUIA) ou salvar.',
            3: 'Convidar: apresentar o método e levar à página de vendas.'}

AI, IH, HS, TU, PA, TR, CO, BA, DE, PR = ('AIDA', 'IHC', 'Hook, Story, Offer', 'Tutorial', 'PAS', 'Transformação',
                                          'Compilação', 'Bastidores', 'Desafio', 'Pergunta-Resposta')


def _d(texto, tec):
    return {k: tec for k in texto.split()}


def _junta(*partes):
    r = {}
    for p in partes:
        r.update(p)
    return r


# videos dos meses 2 e 3 (os Reels do mes 1 herdam a tecnica do arquivo .md de origem)
REELS = _junta(_d('07/01 18/01 19/01 02/02 09/02 18/02', PA), _d('09/01 30/01 16/02 01/03', TU),
               _d('11/01 23/01 25/01 01/02 06/02 13/02 02/03', CO),
               _d('12/01 14/01 16/01 21/01 26/01 11/02 22/02 23/02 25/02 27/02 04/03', PR),
               _d('28/01 15/02', BA), _d('04/02 08/02 20/02 06/03', HS))
# domingos: video curto e feed
DOMINGOS = _junta(_d('13/12', BA), _d('20/12', PR), _d('27/12', PR), _d('03/01', HS),
                  _d('10/01 17/01 31/01', DE), _d('24/01 21/02', PR), _d('07/02 14/02 28/02', HS))
FEEDS = _junta(_d('13/12', PR), _d('20/12', TU), _d('27/12', IH), _d('03/01', DE))
SEM_FEED = _d('05/01', IH)
CARROSSEIS = _junta(_d('C1', IH), _d('C2 C6 C7', CO), _d('C3 C5', PR), _d('C4 C8', TU),
                    _d('06/01', PA), _d('08/01 20/01 29/01 17/02 03/03', TU),
                    _d('13/01 22/01 27/01 03/02 10/02 12/02 05/03', CO), _d('15/01', TR),
                    _d('05/02', AI), _d('19/02', BA), _d('24/02 26/02', PR))

# carrosseis criados a partir de roteiros de video (chave: C9 a C13 ou a data do roteiro)
CARROSSEIS.update(_junta(_d('C9 C12', TU), _d('C10 23/01 25/01 06/02', CO), _d('C11 12/01 23/02 25/02', PR),
                         _d('C13', TR), _d('18/01 09/02', PA)))
DOMINGOS['22/02'] = PR

# nomes das etapas: videos de 4 falas, videos curtos de 3 falas e carrosseis (capa, miolo, fim)
V4 = {AI: ['Atenção', 'Interesse', 'Desejo', 'Ação'], IH: ['Identificação', 'História', 'Conteúdo', 'Convite'],
      HS: ['Gancho', 'História', 'Oferta', 'Chamada'], TU: ['Gancho', 'Passo a passo', 'Cuidado', 'Convite'],
      PA: ['Problema', 'Agitação', 'Solução', 'Convite'], TR: ['Gancho', 'Antes', 'Depois', 'Convite'],
      CO: ['Gancho', 'Lista', 'Fechamento', 'Convite'], BA: ['Gancho', 'Bastidor', 'Valor', 'Convite'],
      DE: ['Gancho', 'Desafio', 'Resultado', 'Convite'], PR: ['Pergunta', 'Resposta', 'Complemento', 'Convite']}
V3 = {IH: ['Identificação', 'História e conteúdo', 'Convite'], HS: ['Gancho', 'História', 'Oferta'],
      BA: ['Gancho', 'Bastidor', 'Convite'], DE: ['Gancho', 'Desafio', 'Convite'], PR: ['Pergunta', 'Resposta', 'Convite']}
CAR = {AI: ('Atenção', ['Interesse', 'Desejo'], 'Ação'), IH: ('Identificação', ['História', 'Conteúdo'], 'Convite'),
       TU: ('Gancho', ['Passo'], 'Convite'), PA: ('Problema', ['Agitação', 'Solução'], 'Convite'),
       TR: ('Gancho', ['Antes e depois'], 'Convite'), CO: ('Gancho', ['Item da lista'], 'Convite'),
       BA: ('Gancho', ['Bastidor'], 'Convite'), PR: ('Pergunta', ['Resposta'], 'Convite')}


def etapas_carrossel(tec, total):
    capa, miolo, fim = CAR[tec]
    n = total - 2
    return [capa] + [miolo[i * len(miolo) // n] for i in range(n)] + [fim]


# origem de cada peca (dor, desejo ou objecao). Os Reels do mes 1 herdam do arquivo .md; o resto e classificacao sugerida.
def _o(dor, desejo, objecao):
    r = _d(dor, 'Dor')
    r.update(_d(desejo, 'Desejo'))
    r.update(_d(objecao, 'Objeção'))
    return r


ORIGEM = _o(
    # dor
    'Abertura C1 C2 C3 C7 C9 C12 20/12 27/12 07/01 11/01 12/01 14/01 16/01 23/01 25/01 06/01 13/01 15/01 27/01 17/01 08/02 09/02 18/02',
    # desejo
    'C4 C6 C8 C11 13/12 03/01 05/01 09/01 19/01 04/02 08/01 20/01 29/01 10/01 06/02 13/02 15/02 16/02 20/02 01/03 06/03 05/02 12/02 17/02 19/02 03/03 07/02 14/02',
    # objecao
    'C5 C10 C13 18/01 21/01 26/01 28/01 30/01 01/02 02/02 22/01 03/02 24/01 31/01 11/02 22/02 23/02 25/02 27/02 02/03 04/03 10/02 24/02 26/02 05/03 21/02 28/02')
