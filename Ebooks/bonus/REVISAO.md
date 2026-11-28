# Bônus da Imersão: roteiro de revisão

**Material:** Checklist inicial e Mapa dos sinais, em PDFs separados (capa + 2 páginas cada, A4, para imprimir), no mesmo layout dos e-books "Limpeza Intestinal em 3 dias" e "Chás do Método".
**Versão:** 0.1 · rascunho para revisão.
**Fluxo:** Equipe de Marketing revisa → ajustes → Luís Manoel faz a revisão final → versão final (sem a etiqueta "Rascunho para revisão").

## Arquivos
- `checklist-inicial.pdf` (capa + 2 páginas) e `mapa-dos-sinais.pdf` (capa + 2 páginas), para leitura e impressão.
- As imagens são as já usadas nos e-books (foto do limão com água, ilustração da flora intestinal, prato de legumes, foto de descanso). Se quiserem ilustrações novas e exclusivas, é preciso gerar de novo.
- `src/` guarda os arquivos editáveis (HTML e CSS) para aplicar os ajustes.

## O que a Equipe de Marketing deve revisar
1. **Linguagem de saúde e conformidade**
   - Sem promessa de cura, de resultado ou de diagnóstico.
   - Nenhuma frase diz ou sugere que a pessoa "tem" uma condição.
   - O aviso "Conteúdo educativo. Não substitui avaliação profissional." aparece em todas as páginas.
2. **Clareza e tom**
   - Texto simples, acolhedor e sem termos técnicos desnecessários.
   - As instruções se entendem sem explicação extra.
3. **Consistência com a página e com os outros bônus**
   - A promessa da página ("receba o guia, o checklist e o mapa de sinais") bate com o que está nos PDFs.
   - A marca, as cores e a logo seguem os e-books.
4. **Impressão e uso**
   - Cabe bem em A4, com espaço para escrever à mão.
   - As caixas de marcar e as linhas de anotação funcionam impressas.

## O que o Luís Manoel deve confirmar na revisão final
- **Lista de contraindicações** ("converse com um profissional antes se…"): foi montada a partir das contraindicações do e-book "Limpeza Intestinal em 3 dias" e dos cuidados do "Chás do Método". Confirmar se está completa e se os cortes de idade (menos de 18 e mais de 65 anos) são os que ele quer.
- **Sinais de alerta** ("pare e procure atendimento"): confirmar se a lista é adequada.
- **Itens do Mapa dos sinais** (digestão, energia e rotina, hábitos): confirmar se refletem o que ele observa nos atendimentos.
- **Orientações do Checklist** ("o que evitar" e "depois"), em especial "ingerir óleo essencial", "alimentação leve" e "água de coco natural".
- **Nome e tratamento:** "Luís" ou "Dr. Luís", e se a assinatura deve aparecer.

## Decisões de design que a equipe pode contestar
- O Mapa dos sinais **não tem pontuação nem resultado**, de propósito: uma pontuação poderia parecer diagnóstico e gerar problema com as plataformas de anúncio.
- O Checklist usa só texto e caixas de marcar, sem ícones médicos nem imagens de corpo.

## Como fechar a versão final
1. Reunir os comentários da equipe e do Luís.
2. Aplicar os ajustes nos arquivos de `src/`.
3. Retirar a etiqueta "Rascunho para revisão" e o trecho "Versão 0.1 para revisão" do rodapé.
4. Gerar de novo os PDFs e substituir os que estão na pasta.
