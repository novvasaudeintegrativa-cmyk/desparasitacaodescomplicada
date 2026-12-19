# -*- coding: utf-8 -*-
"""Legendas desenvolvidas dos 39 carrosseis, pela data de publicacao (dd/mm).
Cada uma: paragrafos com emojis + convite da fase + hashtags. Sem aviso, sem "remedio", "vacina" ou "cura"."""

BASE = '#saudeintestinal #intestino #educacaoemsaude #habitossaudaveis #terapeutaluismanoel'
SALVE = '📌 Salve para consultar depois e envie para quem precisa ver. Siga o perfil para acompanhar os próximos.'
GUIA = '💬 Comente GUIA que a equipe te envia o diário de 7 dias. E salve este post para consultar depois.'
BIO = '🔗 O link na bio leva para a página do Desparasitação Descomplicada. Salve este post para decidir com calma.'

L = {}


def add(data, cta, tags, *paragrafos):
    L[data] = '\n\n'.join(list(paragrafos) + [cta, BASE + ' ' + tags])


# mes 1
add('05/01', '📌 Siga o perfil e comente a sua dúvida: ela pode virar o próximo conteúdo.', '#bemestar #autocuidado #naturopatia',
    '👋 Seja bem-vinda! Se você se sente perdida em tanta informação sobre saúde intestinal, comece por aqui. Meu nome é Luís Manoel, sou terapeuta naturopata integrativo, e este espaço é para conversar sobre o assunto sem termo difícil e sem pressa.',
    '🌿 Aqui você vai encontrar o que observar no seu dia a dia, cuidados e contraindicações. O que você não vai encontrar: receita milagrosa nem promessa de resultado. Informação com responsabilidade, um passo de cada vez.')
add('07/01', SALVE, '#consulta #autoobservacao #saudedamulher',
    '📝 Na hora da consulta, a memória falha: quando começou? Com que frequência? O que você comeu? Chegar com tudo anotado ajuda o profissional a entender o seu caso e faz a conversa render.',
    '🔎 Anote o que sente e desde quando, como o intestino funcionou na semana, o que comeu, quanta água bebeu, como dormiu e tudo o que usa: medicamentos, chás e suplementos.',
    '🚨 Sangue nas fezes, febre, dor forte ou perda de peso sem explicação não esperam a consulta marcada: procure atendimento logo.')
add('09/01', SALVE, '#fodmaps #alimentacao #estufamento',
    '🧅 Já reparou que alguns alimentos parecem estufar mais? FODMAPs são carboidratos que o intestino fermenta, presentes em comidas bem comuns, como trigo, cebola, alho, leite e algumas frutas.',
    '🤔 Fermentar é normal, e a sensibilidade muda de pessoa para pessoa: o que pesa para uma pode não pesar para outra.',
    '⚠️ Cortar tudo por conta própria e por muito tempo pode empobrecer a sua alimentação. Retirada e reintrodução pedem orientação profissional.')
add('12/01', SALVE, '#intestinopreso #autoobservacao #rotina',
    '🚽 Um dia preso, outro solto? Antes de tirar conclusões, observe. Sete dias de anotação já mostram muita coisa que passa despercebida na correria.',
    '✍️ Anote quantas vezes vai ao banheiro e como foi, o que comeu, quanta água bebeu e como dormiu. Depois leve as anotações a um profissional.',
    '🚨 Sangue nas fezes, dor forte ou febre? Não espere os sete dias: procure atendimento.')
add('14/01', SALVE, '#alimentacaoconsciente #mastigacao #rotinasaudavel',
    '🍽️ Como foi a sua última refeição? Em pé, com o celular na mão, engolindo sem perceber? Acontece com muita gente, e dá para mudar aos poucos.',
    '🥗 Teste hoje: sente, deixe o celular de lado, mastigue com calma, varie o prato com folhas, legumes e fibras e beba água ao longo do dia.',
    '📝 Depois, note como se sentiu e anote. Observar é o primeiro passo para conhecer o seu corpo.')
add('16/01', SALVE, '#plantasmedicinais #cha #usoconsciente',
    '🌿 “É natural, então pode à vontade.” Será? Planta é ativa no corpo: existe quantidade certa, tempo de uso e gente que não deve usar.',
    '💊 Algumas podem interagir com medicamentos que você já toma. Por isso, conte tudo o que usa para quem acompanha você.',
    '🤰 Gestantes, lactantes, crianças e pessoas com alguma condição de saúde precisam de avaliação antes de usar qualquer coisa.')
add('19/01', SALVE, '#informacaodequalidade #fakenews #cuidado',
    '📱 Na internet não falta perfil prometendo resolver tudo. Antes de acreditar, vale conferir alguns sinais de alerta.',
    '🚩 Fala em eliminação certa e garantida, mostra antes e depois de corpo, não diz quem é nem qual a formação, esconde as contraindicações e cria urgência falsa, como “últimas vagas” que nunca acabam.',
    '🧠 Cuidado sério mostra os limites. Conhece alguém que está em dúvida sobre um perfil? Mande este post.')
add('21/01', SALVE, '#comerfora #equilibrio #semdietaradical',
    '🍴 Almoço em família, restaurante, festa: comer fora faz parte da vida, e não precisa vir com culpa.',
    '😊 Coma devagar e saboreie, sirva porções que façam sentido para você e mantenha água por perto. Depois, vida normal: sem castigo e sem dieta radical.')
add('23/01', SALVE, '#sinaisdealerta #procureummedico #autocuidado',
    '🩺 Sentiu um desconforto e ficou na dúvida se vai ao médico? Sem critério, a gente corre por qualquer coisa ou adia o que não deveria.',
    '🚨 Não espere em caso de dor forte, sangue nas fezes, febre que persiste ou vômito que não passa.',
    '📝 Desconforto leve? Observe, anote e converse com um profissional. E, na dúvida, procure avaliação: perguntar não é exagero.')
add('26/01', SALVE, '#fibras #comidadeverdade #alimentacao',
    '🥦 Onde estão as fibras no seu prato? Elas são a parte dos vegetais que o corpo não digere por completo e estão em frutas, verduras, legumes, feijões e grãos integrais.',
    '💧 Aumente aos poucos, porque muita fibra de uma vez pode causar gases e estufamento, e beba água ao longo do dia.',
    '🤝 Tem alguma restrição ou condição de saúde? Converse antes com um profissional.')
add('28/01', SALVE, '#vontadededoce #desafio #autoconhecimento',
    '🍫 A vontade de doce aparece sempre na mesma hora? Faça o desafio de 3 dias e descubra o seu padrão, sem cobrança.',
    '📝 Dia 1: anote o horário. Dia 2: como dormiu e o que comeu antes. Dia 3: como estava o seu humor. Cansaço, pressa e ansiedade costumam aparecer nessas anotações.',
    '🤝 Isso não é diagnóstico: leve o que notar a um profissional ou nutricionista.')
add('30/01', SALVE, '#rotina #novoshabitos #constancia',
    '🌱 Recomeçar não precisa de promessa impossível. Escolha um hábito só: um já é suficiente para começar.',
    '💧 Deixe a água visível, faça ao menos uma refeição sem tela ou marque um horário para desacelerar antes de dormir.',
    '🗓️ Anote por 7 dias, veja o que funcionou e ajuste. Pequeno e constante vale mais que radical.')
add('02/02', SALVE, '#aprendizado #autonomia #bemestar',
    '💭 Antes: termos difíceis, medo de perguntar e dependência de quem fala mais alto. Você se reconhece?',
    '💡 Quando você entende o básico, percebe os sinais, sabe o que perguntar e reconhece quando algo pede avaliação. A conversa com o profissional fica mais clara.')

# mes 2
add('04/02', GUIA, '#autoobservacao #sinaisdocorpo #rotina',
    '🔁 “Comigo é sempre assim.” Você já disse isso? Repetir não significa que seja normal, e também não significa que seja grave. Significa que vale observar.',
    '🔎 Quando aparece? O que veio antes? Quanto atrapalha o seu dia? Anote as respostas e leve a um profissional.')
add('06/02', GUIA, '#diario #autoobservacao #organizacao',
    '🗓️ Sete dias de anotação podem organizar o que hoje parece confuso. E é mais simples do que parece.',
    '✍️ Registre o horário e o que comeu, a água do dia, quantas horas dormiu e como acordou, como o intestino funcionou e os medicamentos, chás e suplementos usados.',
    '🤝 Anotar não é diagnosticar. É informar melhor quem vai avaliar você.')
add('09/02', GUIA, '#mitoseverdades #sinaisdocorpo #autocuidado',
    '👥 “Todo mundo sente isso.” Pode até ser frequente, mas comum e saudável não são a mesma coisa.',
    '⚖️ Frequente não quer dizer bom, e também não quer dizer grave. Quem responde é a sua observação somada à avaliação de um profissional.')
add('11/02', GUIA, '#sinaisdealerta #atendimento #familia',
    '🚨 Alguns sinais pedem atendimento: sangue nas fezes, febre que persiste, dor forte ou que piora, vômitos que não passam e perda de peso sem explicação.',
    '👨‍👩‍👧 Se perceber algum deles, não espere e não tente resolver em casa. Envie este post para a família: informação assim precisa circular.')
add('13/02', GUIA, '#metodo #organizacao #cuidado',
    '🔀 Cada dia uma receita nova e uma regra diferente? É fácil se perder assim, sem saber o que observar e esquecendo os cuidados.',
    '🧭 Um caminho organizado tem ordem: primeiro os cuidados, depois a observação desde o começo, e então cada etapa no seu tempo.')
add('16/02', GUIA, '#cuidadointegral #higiene #alimentacao',
    '🧩 Só um chá, só a alimentação, só a higiene: um passo isolado deixa pontas soltas.',
    '🌿 Cuidar é olhar o conjunto, com alimentação, higiene e rotina, no seu ritmo e com alguém que possa avaliar o seu caso.')
add('18/02', GUIA, '#passoapasso #prevencao #autocuidado',
    '🛡️ Antes de fazer qualquer coisa, existe uma ordem que protege você.',
    '1️⃣ Entender o básico\n2️⃣ Observar o seu dia a dia\n3️⃣ Conferir contraindicações\n4️⃣ Conversar com um profissional\n5️⃣ Só então agir, e acompanhar')
add('20/02', GUIA, '#mitoseverdades #plantasmedicinais #cha',
    '🍵 “É natural, não faz mal.” “Quanto mais, melhor.” “Serviu para ela, serve para mim.” Três ideias que merecem cuidado.',
    '🌿 Planta também age no corpo, existe quantidade certa e cada pessoa é diferente. Na dúvida, pergunte antes. E envie para quem toma chá todo dia.')
add('23/02', GUIA, '#contraindicacoes #gestantes #cuidado',
    '✋ Algumas pessoas não devem começar nada sem avaliação: gestantes e quem amamenta, crianças, idosos, quem usa medicamento contínuo e quem tem uma condição de saúde.',
    '🤝 Está nessa lista, ou cuida de alguém que está? Converse primeiro com o profissional que acompanha. Cuidado vem antes de pressa.')
add('25/02', GUIA, '#cha #plantasmedicinais #usoconsciente',
    '☕ Antes de tomar qualquer chá, faça três perguntas: sei o nome certo da planta? Ela combina com o que eu já uso? Por quanto tempo posso usar?',
    '❓ Não sabe responder alguma delas? Então é hora de perguntar, não de tomar.')
add('27/02', GUIA, '#plantasmedicinais #checklist #contraindicacoes',
    '📋 Antes de usar qualquer planta, confira: nome correto, parte usada e preparo, quantidade e tempo de uso, quem não deve usar e os medicamentos que você já toma.',
    '🌿 Ficou alguma linha sem resposta? Pergunte antes. Guarde esta lista para a próxima vez que alguém indicar um chá.')
add('02/03', GUIA, '#metodo #rotina #prevencao',
    '🗺️ De um monte de informação para um caminho: é assim que o cuidado fica possível.',
    '🌱 Primeiro entender, depois preparar a rotina, então cuidar da alimentação com atenção e da higiene e prevenção. Em todas as etapas, saber os cuidados e quando procurar ajuda.')
add('04/03', GUIA, '#informacaodequalidade #consumoconsciente #cuidado',
    '🔍 Antes de confiar em um material, confira: ele diz quem fez e qual a formação? Explica cuidados e contraindicações?',
    '✅ Material sério não promete resultado nem prazo, manda procurar um profissional e deixa claro o preço e o que entrega.')

# mes 3
add('06/03', BIO, '#treinamentoonline #metodo #bemestar',
    '🌿 O Desparasitação Descomplicada é um caminho organizado, em linguagem simples, para quem quer entender o assunto antes de agir.',
    '📚 São aulas online, um protocolo educativo de 30 dias, guias de alimentação e higiene e um grupo para dúvidas do treinamento.')
add('09/03', BIO, '#comidaderua #higienedasmaos #prevencao',
    '🌭 Vai comer na rua? Aproveite com três lembretes: água por perto, atenção à procedência do que você come e mãos limpas antes das refeições.',
    '🚨 E, se passar mal de verdade, procure atendimento.')
add('11/03', BIO, '#recomecar #rotina #semculpa',
    '🔄 Saiu da rotina? Sem castigo. Viagem, festa e semana corrida acontecem com todo mundo.',
    '💧 Retome a água, depois o sono e volte às refeições simples, sem radicalismo. Se aparecer sinal de alerta, o atendimento vem primeiro.')
add('13/03', BIO, '#metodo #autocuidado #decisaoconsciente',
    '🙋‍♀️ Faz sentido para você? Se quer aprender com ordem, está cansada de informação solta e aceita conferir os cuidados antes de agir, provavelmente sim.',
    '✋ Não é para quem busca resultado garantido. Gestantes, lactantes, crianças e quem trata alguma condição precisam de avaliação antes.')
add('16/03', BIO, '#treinamentoonline #guiaalimentar #higiene',
    '🎁 Tudo em um só lugar: aulas explicativas, protocolo educativo de 30 dias, guia alimentar com lista de compras e guia de higiene e prevenção.',
    '📚 Também entram o guia de utilização, as dúvidas frequentes, as orientações de cuidados posteriores e o grupo.')
add('18/03', BIO, '#30dias #passoapasso #rotina',
    '🗓️ São 30 dias em etapas, no seu ritmo, sem pressa e sem radicalismo.',
    '🌱 Preparação para entender e conferir cuidados, alimentação com atenção, higiene e prevenção e cuidados posteriores. Em todas elas, você aprende quando procurar um profissional.')
add('20/03', BIO, '#materialdeapoio #listadecompras #organizacao',
    '📂 Por dentro dos materiais: o que acompanha as aulas para você colocar em prática no dia a dia.',
    '🛒 Lista de compras para o mercado, guia de higiene para a rotina, respostas para dúvidas frequentes e orientações para depois, tudo para consultar quando precisar.')
add('23/03', BIO, '#informacao #metodo #organizacao',
    '🤷‍♀️ “Isso não tem de graça na internet?” Muita informação solta tem, sim.',
    '🧭 O difícil é saber a ordem, o que conferir e quais os cuidados. No método, essas partes estão organizadas em um só lugar.')
add('25/03', BIO, '#duvidasfrequentes #perguntaseresposta #transparencia',
    '❓ Respostas diretas. Preciso saber algo antes? Não, começa do básico. Substitui o médico? Não. Promete resultado? Não.',
    '💳 O pagamento é feito pela Kiwify. Ficou outra dúvida? Chame no WhatsApp.')
add('27/03', BIO, '#medico #acompanhamento #responsabilidade',
    '🩺 Isso substitui o médico? Não. O material ajuda você a entender o assunto e a conversar melhor com quem avalia o seu caso.',
    '🤝 Medicamento e tratamento, só com o profissional que acompanha você. Informação e acompanhamento andam juntos.')
add('30/03', BIO, '#treinamentoonline #transparencia #metodo',
    '💰 Preço às claras: R$ 197, com pagamento pela Kiwify.',
    '📚 Inclui o treinamento, o protocolo educativo, os guias e o grupo. Leia a página inteira antes de decidir e tire as suas dúvidas.')
add('01/04', BIO, '#comoentrar #treinamentoonline #passoapasso',
    '🚪 Entrar é simples: toque no link da bio, leia a página até o fim, clique no botão e pague pela Kiwify.',
    '📧 Depois, acesse pelo e-mail cadastrado. Ficou com dúvida em algum passo? Chame no WhatsApp.')
add('03/04', BIO, '#decisaoconsciente #autocuidado #semPressa',
    '⏳ Decida com calma. Cada pessoa é diferente, e cuidado sério não combina com pressa.',
    '✅ Confira as contraindicações e mantenha o seu acompanhamento profissional. Se fizer sentido para você, o link está na bio.')
