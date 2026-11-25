# Revisêo simulada das traduções EN/ES — partes 1 e 3a

## Cobertura e integridade

- `en-1.json`: 554/554 unidades; cobertura exata e `validate()` sem erros.
- `es-1.json`: 554/554 unidades; cobertura exata e `validate()` sem erros.
- `en-3a.json`: 277/277 unidades; cobertura exata e `validate()` sem erros.
- `es-3a.json`: traduçêo concluída pelo agente B (277/277), integrada e validada pelo coordenador; revisêo em revisao-i18n-2-3b.md.

As traduções mantêm a ordem e o conteúdo dos números, placeholders, URLs, nomes de arquivo, tags e atributos HTML. Textos de instruçêo entre `&lt;...&gt;` foram traduzidos; o atributo `data-def` foi mantido exatamente como na fonte, pois o montador trata esse atributo separadamente. A Lia Lume continua descrita como personagem adulta fictícia. O texto nêo afirma que alunos publicaram, venderam ou obtiveram resultados reais.

## Revisêo simulada

A leitura por amostragem cobriu navegaçêo, fichas operacionais, aulas, escolhas de atividade, chamadas para a próxima aula e instruções de preparaçêo e execuçêo. Os avisos distinguem origem por IA de relaçêo comercial; as tarefas continuam no imperativo dirigido ao aluno; os estados de calendário e acompanhamento nêo apresentam planejamento como execuçêo. Nêo identifiquei contradiçêo material entre a fonte e os três catálogos concluídos.

A amostragem paralela de `en/es-2.json` e `en/es-3b.json` nêo encontrou mudança de sentido material nos exemplos lidos. As ocorrências em espanhol do título `Influenciador IA v6.2` foram confirmadas como nome do curso/marca da coleçêo e podem permanecer sem localizaçêo. Nenhum catálogo de B foi alterado.

Esta é uma revisêo simulada durante a produçêo, sem avaliador humano externo. Ela nêo substitui leitura final após a integraçêo dos quatro arquivos.

## Ajuste final após auditoria EN

Foram criados 11 overrides em `i18n/en-overrides.json`: as oito unidades que diziam “workflow” agora usam termos cotidianos como “approach”, “process”/“steps”, e as alternativas corretas dos quizzes 3, 12 e 16 foram encurtadas para 9, 7 e 11 palavras, respectivamente. O gabarito e a mensagem foram preservados; `validate()` passou para as 11 unidades, sem divergências de tags, atributos, números, placeholders ou URLs. Causa registrada em `FALHAS.md` como prompt.
