# -*- coding: utf-8 -*-
"""Conteudo dos meses 2 e 3 do funil, e os feeds de domingo do mes 1.
Editar aqui e rodar: python marketing/explosion/gerar_programacao.py"""

# ---------------------------------------------------------------- feeds de domingo do mes 1
# data: (titulo da arte, apoio, legenda)
FEEDS1 = {
    '13/12': ('Qual é a sua maior dúvida sobre saúde intestinal?', 'Escreva nos comentários. Ela pode virar o próximo vídeo.',
              'Quero ouvir você. Qual dúvida você nunca teve coragem de perguntar?'),
    '20/12': ('Observar vem antes de concluir', 'Anote horário, alimentação, água e sono por alguns dias.',
              'Quem observa conversa melhor com o profissional. Salve este lembrete.'),
    '27/12': ('Saiu da rotina? Volte com calma', 'Voltar com calma vale mais que radicalismo.',
              'Hoje é dia de recomeçar com gentileza. Envie para quem precisa ouvir.'),
    '03/01': ('Um hábito pequeno de cada vez', 'O que é pequeno cabe na rotina e permanece.',
              'Qual hábito você escolhe para esta semana? Conta nos comentários.'),
}

# ---------------------------------------------------------------- mes 2: mudar a consciencia
G = 'Comenta GUIA que a equipe te envia o diário de 7 dias.'

REELS2 = {
    '07/01': ('Acostumou não é resposta', ['Você já falou "comigo é sempre assim"?', 'Quando um desconforto se repete, a gente para de perguntar sobre ele. Só que acostumar não responde se está tudo bem.', 'O primeiro passo não é tomar nada. É olhar: quando aparece, o que veio antes e quanto atrapalha o seu dia.'], 'Acostumar não é resposta.'),
    '09/01': ('O que anotar durante 7 dias', ['Sete dias de anotação mudam uma consulta.', 'Anote o que comeu, quanta água bebeu, como dormiu e como o intestino funcionou.', 'Não é para tirar conclusão sozinha. É para chegar ao profissional com informação, e não só com memória.'], 'Sete dias que ajudam a conversar melhor.'),
    '11/01': ('Quando não dá para esperar', ['Alguns sinais não são para observar em casa.', 'Sangue nas fezes, febre que persiste, dor forte, vômito que não passa ou perda de peso sem explicação.', 'Nesses casos, procure atendimento. Conteúdo na internet nunca substitui avaliação.'], 'Salve: sinais que pedem atendimento.'),
    '12/01': ('Normal, comum e saudável', ['Comum e saudável são a mesma coisa? Não.', 'Muita gente sentir algo parecido só mostra que é frequente. Não mostra que é bom, nem que é grave.', 'Quem responde isso é a observação somada à avaliação de um profissional.'], 'Comum não é o mesmo que saudável.'),
    '14/01': ('A quinta receita', ['Por que a quinta receita confunde mais que a primeira?', 'Porque cada uma veio de um lugar, com uma regra diferente, e você mistura tudo sem saber o que fez o quê.', 'Antes de somar mais uma, vale parar e organizar o que você já sabe.'], 'Mais receita não é mais clareza.'),
    '16/01': ('Entender, observar ou fazer?', ['O que vem primeiro: entender, observar ou fazer?', 'Quase todo mundo começa pelo fazer. E aí não sabe o que observar nem quando parar.', 'A ordem que eu defendo é entender, observar, conferir os cuidados e só então agir, com orientação.'], 'A ordem protege você.'),
    '18/01': ('Um passo isolado', ['Um passo isolado é um cuidado completo?', 'Chá sem olhar a alimentação, alimentação sem olhar a higiene, higiene sem olhar a rotina. Fica sempre uma ponta solta.', 'Cuidar é olhar o conjunto, no seu ritmo, com quem possa avaliar o seu caso.'], 'O cuidado está no conjunto.'),
    '19/01': ('Pressa atrapalha', ['Quer resolver tudo em uma semana?', 'A pressa leva a dose errada, mistura e corte radical de alimentos. E o desânimo vem junto.', 'Um passo de cada vez permite perceber o que ajuda e o que atrapalha.'], 'Devagar você enxerga melhor.'),
    '21/01': ('Planta é ativa', ['Chá é só água com folha?', 'Planta tem substâncias que agem no corpo. Por isso existe quantidade, tempo de uso e quem não deve usar.', 'Natural merece o mesmo respeito que qualquer outra coisa que você coloca no corpo.'], 'Natural também pede critério.'),
    '23/01': ('Quem precisa de avaliação antes', ['Algumas pessoas não devem começar nada sem avaliação.', 'Gestantes, quem amamenta, crianças, idosos, quem usa remédio contínuo e quem tem uma condição de saúde.', 'Se você está nessa lista, converse primeiro com quem acompanha você.'], 'Segurança primeiro. Envie para quem precisa.'),
    '25/01': ('Três perguntas antes do chá', ['Antes de tomar qualquer chá, três perguntas.', 'Um: sei o nome certo da planta? Dois: ela combina com o que eu já uso? Três: por quanto tempo posso usar?', 'Se você não sabe responder, esse é o momento de perguntar, não de tomar.'], 'Três perguntas que protegem.'),
    '26/01': ('Mais não é melhor', ['Se um pouco é bom, muito é melhor?', 'Não. Aumentar quantidade ou juntar várias coisas pode sobrecarregar o corpo.', 'Respeitar a orientação é parte do cuidado, não é excesso de zelo.'], 'Excesso não é cuidado.'),
    '28/01': ('Como eu organizo o assunto', ['Parece complicado? Eu divido em etapas.', 'Primeiro, entender o básico. Depois, preparar a rotina. Em seguida, alimentação e higiene. E sempre os cuidados.', 'Em etapas, o que parecia um monte de informação vira um caminho.'], 'Etapas deixam tudo mais leve.'),
    '30/01': ('Dez minutos por dia', ['Sem tempo? Veja o que cabe em dez minutos.', 'Ler uma orientação, anotar como foi o dia e separar o que vai precisar amanhã.', 'Constância pequena rende mais que um fim de semana inteiro e depois nada.'], 'Dez minutos cabem na rotina.'),
    '01/02': ('O que um material sério precisa ter', ['Como saber se um material de saúde é sério?', 'Ele diz quem fez, explica os cuidados, mostra para quem não é indicado e manda procurar um profissional.', 'Se só tem promessa e pressa, desconfie.'], 'Use essa régua em qualquer conteúdo, inclusive o meu.'),
    '02/02': ('Você não precisa decorar nada', ['Acha que precisa virar especialista?', 'Não precisa. Precisa de linguagem simples, uma ordem para seguir e um lugar para tirar dúvidas.', 'Aprender no seu ritmo é permitido.'], 'Aprender devagar também é aprender.'),
    '04/02': ('O que mudou em um mês', ['Faz um mês que falamos de observar e cuidar com ordem.', 'Se hoje você pergunta mais antes de testar qualquer coisa, isso já é uma mudança importante.', 'Nos próximos dias vou mostrar como organizei esse caminho no meu método.'], 'Perguntar mais é um avanço.'),
}

CAR2 = {
    '06/01': ('Acostumar não é resposta', ['"Comigo é sempre assim." Você já disse isso?', 'Repetir não significa que seja normal.', 'Também não significa que seja grave.', 'Significa que vale observar.', 'Quando aparece? O que veio antes? Quanto atrapalha?', 'Leve essas respostas a um profissional.'], ['Quantas vezes você disse "é assim mesmo"?', 'No post de hoje eu explico por que isso não responde nada.', G]),
    '08/01': ('Diário de 7 dias: como preencher', ['Sete dias de anotação, passo a passo.', 'Horário e o que comeu.', 'Água ao longo do dia.', 'Sono: quantas horas e como acordou.', 'Intestino: frequência e como foi.', 'Remédios, chás e suplementos usados.', 'Anotar não é diagnosticar. É informar quem avalia.'], ['Anotar parece pouco, mas muda a conversa na consulta.', 'Mostrei como preencher no post de hoje.', G]),
    '13/01': ('Sinais que não esperam', ['Alguns sinais pedem atendimento.', 'Sangue nas fezes.', 'Febre que persiste.', 'Dor forte ou que piora.', 'Vômitos que não passam.', 'Perda de peso sem explicação.', 'Salve e envie para a família.'], ['Tem coisa que não é para pesquisar na internet.', 'Está no post de hoje: quando procurar atendimento.', 'Salva e envia para quem você ama.']),
    '15/01': ('Receita solta x caminho organizado', ['Mais uma receita ou um caminho?', 'Receita solta: cada dia uma regra.', 'Caminho: uma ordem para seguir.', 'Receita solta: sem saber o que observar.', 'Caminho: observação desde o começo.', 'Receita solta: cuidados esquecidos.', 'Caminho: cuidados antes de tudo.'], ['Receita solta ou caminho organizado?', 'Comparei os dois no post de hoje.', G]),
    '20/01': ('A ordem que protege', ['Antes de fazer qualquer coisa, a ordem.', '1. Entender o básico.', '2. Observar o seu dia a dia.', '3. Conferir contraindicações.', '4. Conversar com um profissional.', '5. Só então agir, e acompanhar.'], ['Começar pelo fim é o erro mais comum.', 'No post de hoje está a ordem que eu defendo.', 'Salva para consultar.']),
    '22/01': ('Mitos sobre o que é natural', ['Três ideias que merecem cuidado.', '"É natural, não faz mal." Planta também age no corpo.', '"Quanto mais, melhor." Existe quantidade.', '"Serviu para ela, serve para mim." Cada pessoa é diferente.', 'Na dúvida, pergunte antes.', 'Envie para quem usa chá todo dia.'], ['Natural não faz mal? Cuidado com essa frase.', 'Separei três ideias no post de hoje.', G]),
    '27/01': ('Antes de usar qualquer planta', ['Uma lista para conferir.', 'Nome correto da planta.', 'Parte usada e preparo.', 'Quantidade e tempo de uso.', 'Quem não deve usar.', 'Remédios que você já toma.', 'Sem resposta? Pergunte antes.'], ['Você confere isso antes de preparar um chá?', 'A lista completa está no post de hoje.', 'Salva antes do próximo.']),
    '29/01': ('Um caminho em etapas', ['De muita informação a um caminho.', 'Etapa 1: entender.', 'Etapa 2: preparar a rotina.', 'Etapa 3: alimentação com atenção.', 'Etapa 4: higiene e prevenção.', 'Em todas: cuidados e quando procurar ajuda.'], ['Parece muita coisa? Em etapas fica simples.', 'Desenhei o caminho no post de hoje.', G]),
    '03/02': ('Como reconhecer um material sério', ['Antes de confiar, confira.', 'Diz quem fez e qual a formação.', 'Explica cuidados e contraindicações.', 'Não promete cura nem prazo.', 'Manda procurar um profissional.', 'Deixa claro o preço e o que entrega.'], ['Você sabe separar conteúdo sério de promessa?', 'Cinco pontos no post de hoje.', 'Salva e usa em qualquer perfil.']),
}

SUN2 = {
    '10/01': ('Observar é um ato de cuidado', 'Antes de qualquer dica, olhe para o seu dia.', ['Hoje é um bom dia para começar a observar.', 'Pega um papel e anota só o dia de hoje.', G]),
    '17/01': ('Clareza antes de pressa', 'Organizar o que você já sabe evita a próxima confusão.', ['Quantas dicas você guardou e nunca conferiu?', 'Escolhe uma e confere os cuidados antes de qualquer coisa.', 'Me conta nos comentários qual foi.']),
    '24/01': ('Natural também tem contraindicação', 'Planta merece respeito.', ['Qual chá faz parte da sua rotina?', 'Escreve nos comentários, que eu falo dos cuidados de forma geral.', 'Para o seu caso, converse com quem acompanha você.']),
    '31/01': ('Dez minutos hoje', 'O pequeno que se repete é o que fica.', ['Separa dez minutos hoje só para você.', 'Anota o que deu certo na semana.', G]),
}

# ---------------------------------------------------------------- mes 3: convidar para a pagina de vendas
L = 'O link na bio leva para a página do Desparasitação Descomplicada.'

REELS3 = {
    '06/02': ('Comendo na rua', ['Vai comer na rua? Três lembretes.', 'Água por perto, atenção à procedência do que come e mãos limpas antes das refeições.', 'Se passar mal de verdade, procure atendimento.'], 'Três lembretes para fora de casa.'),
    '08/02': ('Por que organizei o método', ['Sabe por que eu organizei o Desparasitação Descomplicada?', 'Porque eu via gente com muita informação solta e pouca ordem, sem saber o que observar nem quando procurar ajuda.', 'Juntei as explicações em um treinamento online, em linguagem simples.'], 'Ordem no lugar de informação solta.'),
    '09/02': ('Saiu da rotina? Calma', ['Saiu da rotina? Sem castigo.', 'Retome água, sono e refeições simples. Nada de radicalismo.', 'E se algum sinal de alerta aparecer, atendimento primeiro.'], 'Volte para a rotina com gentileza.'),
    '11/02': ('Para quem é e para quem não é', ['O método não é para todo mundo, e eu explico.', 'É para quem quer aprender com ordem e cuidado. Não é para quem busca promessa de cura ou quer substituir o médico.', 'Gestantes, quem amamenta, crianças e quem trata alguma condição precisam de avaliação antes.'], 'Honestidade antes da compra.'),
    '13/02': ('O que tem dentro, em um minuto', ['O que você recebe no Desparasitação Descomplicada?', 'Aulas explicativas, protocolo educativo de 30 dias, guia alimentar com lista de compras e guia de higiene e prevenção.', 'Também guia de utilização, orientações de cuidados posteriores e grupo para dúvidas do treinamento.'], 'Veja o que vem no método.'),
    '15/02': ('Um passeio pelas aulas', ['Quer saber como são as aulas?', 'São explicativas, em linguagem simples, para assistir no seu ritmo, pelo celular ou computador.', 'Você pode pausar, voltar e anotar as dúvidas para o grupo.'], 'Aprenda no seu ritmo.'),
    '16/02': ('Como é a jornada de 30 dias', ['Como funcionam os 30 dias?', 'O protocolo é educativo e dividido em etapas: preparação, alimentação, higiene e cuidados posteriores.', 'Antes de aplicar qualquer coisa no corpo, confira as contraindicações e converse com um profissional.'], 'Trinta dias organizados em etapas.'),
    '18/02': ('A lista de compras', ['A parte que mais dá trabalho: o mercado.', 'Por isso o método traz guia alimentar e lista de compras, para você não improvisar.', 'Adapte ao que a sua nutricionista ou o seu médico orientarem.'], 'Menos improviso na cozinha.'),
    '20/02': ('Higiene e prevenção', ['O cuidado que quase ninguém lembra.', 'Água, preparo dos alimentos, mãos e ambiente. Existe um guia só para isso no método.', 'Prevenção é rotina, não é uma semana.'], 'Prevenção faz parte.'),
    '22/02': ('Não entendo nada. Dá para acompanhar?', ['"Luís, eu não entendo nada disso."', 'Tudo bem. O conteúdo começa do básico e usa palavras simples.', 'E quando surgir dúvida sobre o treinamento, há o grupo de acompanhamento.'], 'Começar do zero é permitido.'),
    '23/02': ('Tem de graça na internet', ['"Isso não tem de graça na internet?"', 'Muita informação solta tem. O difícil é saber a ordem, o que confere e quais os cuidados.', 'No método essas partes estão organizadas em um só lugar.'], 'Você paga pela organização.'),
    '25/02': ('Isso substitui o médico?', ['Substitui o médico? Não.', 'É um conteúdo educativo. Ele ajuda você a entender e a conversar melhor com quem avalia o seu caso.', 'Remédio e tratamento só com o profissional que acompanha você.'], 'Complementa, não substitui.'),
    '27/02': ('Quanto custa e o que vem', ['Quanto custa o Desparasitação Descomplicada?', 'São 197 reais, com pagamento pela Kiwify. Você recebe o treinamento, o protocolo educativo, os guias e o grupo.', 'Veja a lista completa na página antes de decidir.'], 'Preço e conteúdo às claras.'),
    '01/03': ('Como entrar, passo a passo', ['Como entrar? É simples.', 'Abra o link na bio, leia a página até o fim, clique no botão e faça o pagamento pela Kiwify.', 'O acesso chega pelo e-mail que você cadastrar.'], 'Quatro passos para entrar.'),
    '02/03': ('Antes de comprar, leia isto', ['Antes de comprar, três coisas.', 'Leia para quem é indicado. Confira as contraindicações. E não espere promessa de resultado, porque cada pessoa é diferente.', 'Se fizer sentido para você, seja bem-vinda.'], 'Decida com calma.'),
    '04/03': ('Ficou uma dúvida?', ['Ficou com dúvida antes de decidir?', 'Chama a equipe no WhatsApp pela página. Perguntar não é compromisso de compra.', 'Dúvidas sobre a sua saúde, leve ao seu profissional.'], 'Pergunte antes de decidir.'),
    '06/03': ('O convite', ['Foram três meses conversando com você.', 'Se você quer aprender com ordem e cuidado, o Desparasitação Descomplicada está esperando.', 'E se ainda não é a hora, continue por aqui. O conteúdo segue.'], 'O convite está feito.'),
}

CAR3 = {
    '05/02': ('Conheça o Desparasitação Descomplicada', ['Um caminho organizado, em linguagem simples.', 'Treinamento online com aulas.', 'Protocolo educativo de 30 dias.', 'Guias de alimentação e higiene.', 'Grupo para dúvidas do treinamento.', 'Conteúdo educativo, sem promessa de cura.'], ['Hoje eu apresento o método.', 'Está no post: o que é e o que não é.', L]),
    '10/02': ('Para quem é', ['Veja se faz sentido para você.', 'Quer aprender com ordem.', 'Está cansada de informação solta.', 'Aceita conferir cuidados antes de agir.', 'Não é para quem busca cura prometida.', 'Gestantes, lactantes, crianças e quem trata algo: avaliação antes.'], ['Será que o método é para você?', 'Fiz um post sincero sobre isso.', L]),
    '12/02': ('O que você recebe', ['Tudo em um só lugar.', 'Aulas explicativas.', 'Protocolo educativo de 30 dias.', 'Guia alimentar e lista de compras.', 'Guia de higiene e prevenção.', 'Guia de utilização e dúvidas frequentes.', 'Cuidados posteriores e grupo.'], ['Quer ver a lista completa?', 'Coloquei item por item no post.', L]),
    '17/02': ('Como são os 30 dias', ['Em etapas, no seu ritmo.', 'Preparação: entender e conferir cuidados.', 'Alimentação com atenção.', 'Higiene e prevenção.', 'Cuidados posteriores.', 'Em todas: quando procurar um profissional.'], ['Trinta dias podem parecer muito.', 'Veja como são divididos no post de hoje.', L]),
    '19/02': ('Por dentro dos materiais', ['O que acompanha as aulas.', 'Lista de compras para o mercado.', 'Guia de higiene para a rotina.', 'Respostas para dúvidas frequentes.', 'Orientações para depois.', 'Para consultar quando precisar.'], ['Material bom é o que você consulta depois.', 'Mostrei os guias no post.', L]),
    '24/02': ('Dúvidas mais comuns', ['Respostas diretas.', 'Preciso saber algo antes? Não, começa do básico.', 'Substitui o médico? Não.', 'Promete resultado? Não.', 'Como pago? Pela Kiwify.', 'Ficou outra dúvida? Chame no WhatsApp.'], ['Separei as perguntas que mais chegam.', 'As respostas estão no post.', L]),
    '26/02': ('Quanto custa', ['Preço às claras.', 'R$ 197.', 'Pagamento pela Kiwify.', 'Treinamento, protocolo educativo, guias e grupo.', 'Leia a página antes de decidir.', 'Link na bio.'], ['Vamos falar de preço sem rodeio.', 'Está tudo no post.', L]),
    '03/03': ('Como entrar', ['Quatro passos.', '1. Toque no link da bio.', '2. Leia a página até o fim.', '3. Clique no botão e pague pela Kiwify.', '4. Acesse pelo e-mail cadastrado.', 'Dúvida? Chame no WhatsApp.'], ['Quer entrar e não sabe como?', 'Passo a passo no post de hoje.', L]),
    '05/03': ('Antes de decidir', ['Decida com calma.', 'É conteúdo educativo.', 'Cada pessoa é diferente.', 'Confira contraindicações.', 'Mantenha seu acompanhamento profissional.', 'Se fizer sentido, o link está na bio.'], ['Decidir com calma é decidir melhor.', 'Deixei um resumo honesto no post.', L]),
}

SUN3 = {
    '07/02': ('Cuidado fora de casa', 'Água, mãos limpas e atenção ao que come na rua.', ['Já bebeu água hoje?', 'Fora de casa o cuidado vai junto.', 'Nos próximos dias eu apresento o método por dentro.']),
    '14/02': ('Aprender com ordem', 'Desparasitação Descomplicada: conteúdo educativo em um só lugar.', ['Essa semana você conheceu o método.', 'Qual dúvida ficou? Escreve nos comentários.', L]),
    '21/02': ('Sua dúvida tem resposta', 'Pergunte antes de decidir.', ['Abri espaço para perguntas sobre o treinamento.', 'Manda a sua nos comentários.', 'Dúvidas sobre a sua saúde, leve ao seu profissional.']),
    '28/02': ('Quando fizer sentido', 'Sem pressa e sem pressão.', ['Essa é a semana do convite.', 'Leia a página com calma antes de decidir.', L]),
}

CTA_FEED3 = ' Link na bio.'

# ---------------------------------------------------------------- calendario dos meses 2 e 3
def _sem(fim):
    return fim


PERIODOS = [
    (2, '2027-01-07', '2027-02-05', REELS2, CAR2, SUN2),
    (3, '2027-02-06', '2027-03-07', REELS3, CAR3, SUN3),
]
CHAMADA = {2: G, 3: L}

# roteiros de video que viram carrossel (3 por semana): data do roteiro -> (titulo, laminas)
VIRA_CARROSSEL = {
    '12/01': ('Comum não é o mesmo que saudável', ['Comum e saudável são a mesma coisa?', 'Não. Muita gente sentir algo parecido só mostra que é frequente.', 'Frequente não quer dizer bom.', 'Também não quer dizer grave.', 'Quem responde é a observação somada à avaliação de um profissional.']),
    '18/01': ('Um passo isolado não é cuidado completo', ['Um passo isolado resolve o cuidado?', 'Chá sem olhar a alimentação deixa uma ponta solta.', 'Alimentação sem olhar a higiene, também.', 'Higiene sem olhar a rotina, também.', 'Cuidar é olhar o conjunto, no seu ritmo, com quem possa avaliar o seu caso.']),
    '23/01': ('Quem precisa de avaliação antes', ['Algumas pessoas não devem começar nada sem avaliação.', 'Gestantes e quem amamenta.', 'Crianças e idosos.', 'Quem usa remédio contínuo.', 'Quem tem uma condição de saúde.', 'Está nessa lista? Converse primeiro com quem acompanha você.']),
    '25/01': ('Três perguntas antes do chá', ['Antes de tomar qualquer chá, três perguntas.', 'Sei o nome certo da planta?', 'Ela combina com o que eu já uso?', 'Por quanto tempo posso usar?', 'Não sabe responder? É hora de perguntar, não de tomar.']),
    '06/02': ('Comendo na rua', ['Vai comer na rua? Três lembretes.', 'Água por perto.', 'Atenção à procedência do que você come.', 'Mãos limpas antes das refeições.', 'Se passar mal de verdade, procure atendimento.']),
    '09/02': ('Saiu da rotina? Retome com calma', ['Saiu da rotina? Sem castigo.', 'Retome a água.', 'Retome o sono.', 'Volte às refeições simples, sem radicalismo.', 'Apareceu sinal de alerta? Atendimento primeiro.']),
    '23/02': ('Tem de graça na internet?', ['"Isso não tem de graça na internet?"', 'Muita informação solta tem.', 'O difícil é saber a ordem.', 'E saber o que conferir e quais os cuidados.', 'No método essas partes estão organizadas em um só lugar.']),
    '25/02': ('Isso substitui o médico?', ['Substitui o médico? Não.', 'É um conteúdo educativo.', 'Ele ajuda você a entender o assunto.', 'E a conversar melhor com quem avalia o seu caso.', 'Remédio e tratamento só com o profissional que acompanha você.']),
}
# roteiro de video que vira post de feed: data -> (titulo da arte, apoio, None)
VIRA_FEED = {'22/02': ('Não entende nada do assunto? Tudo bem', 'O conteúdo começa do básico e usa palavras simples.', None)}
