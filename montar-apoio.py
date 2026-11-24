from pathlib import Path
from html import escape as E
import json
R=Path(__file__).resolve().parent
css='''body{margin:0;background:#f5f1e9;color:#292b2a;font:17px/1.65 system-ui}main,header,footer{max-width:850px;margin:auto;padding:22px}h1,h2,h3{font-family:Georgia,serif;line-height:1.2}h1{font-size:clamp(32px,6vw,52px)}a{color:#325550}section,article{border:1px solid #cdc9c0;background:#fffdf8;border-radius:12px;padding:22px;margin:18px 0}input,select,textarea,button{font:inherit;box-sizing:border-box;max-width:100%}input,textarea,select{width:100%;padding:10px;border:1px solid #797e77;border-radius:6px;background:#fff;color:#242824}label{display:block;margin:12px 0}button,.button{display:inline-block;padding:10px 16px;background:#325550;color:white;border:0;border-radius:6px;cursor:pointer;margin:6px 4px 6px 0}button:focus-visible,a:focus-visible{outline:3px solid #a75428;outline-offset:3px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#ede9e1;padding:14px;font:15px/1.6 system-ui}img{width:100%;height:auto;border-radius:8px}nav{display:flex;gap:18px;flex-wrap:wrap}.muted{color:#535952}*{box-sizing:border-box}output{font-weight:700}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}@media(max-width:500px){main,header,footer{padding:16px}section,article{padding:16px}}details{border:1px solid #cdc9c0;border-radius:12px;padding:16px;margin:14px 0;background:#fffdf8}summary{cursor:pointer;font-weight:700}input[type=checkbox]{width:auto;margin-right:8px}.check{display:flex;align-items:flex-start;gap:8px}.check input{margin-top:8px}.stats{background:#e9e3f0;padding:18px;border-radius:10px}small{display:block}.grid>*,details{min-width:0}@media print{nav,button{display:none}section{break-inside:avoid}}'''
def page(name,title,body,script=''):
 (R/name).write_text(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)} Â· Influenciador IA v6.2</title><style>{css}</style></head><body><header><nav><a href="curso.html#trilha">Curso</a><a href="caderno.html">Fichas</a><a href="sprint.html">21 dias</a><a href="recurso.html">Recurso aberto</a><a href="galeria.html">Galeria</a></nav></header><main><p>ARCKHÉ AI Â· Influenciador IA v6.2</p><h1>{E(title)}</h1>{body}</main><footer><a href="https://ARCKHÉ AI">Voltar ao portal ARCKHÉ AI</a></footer><script>{script}</script></body></html>')
body='''<p>Uma ficha aberta para planejar sua prÃ³pria mesa criativa. Sem cadastro, coleta de contatos ou promessa de produtividade. Use objetos reais e confira suas condiÃ§Ãµes; ilustraÃ§Ãµes nÃ£o provam estabilidade ou resistÃªncia.</p><section><h2>Uma mudanÃ§a possÃ­vel</h2><ol><li>Escolha uma atividade que vocÃª realiza nessa mesa.</li><li>Liste trÃªs materiais que precisa alcanÃ§ar durante a atividade.</li><li>Observe o espaÃ§o disponÃ­vel sem bloquear circulaÃ§Ã£o, cabos ou ventilaÃ§Ã£o.</li><li>Escolha um objeto Ã­ntegro e estÃ¡vel para organizar um grupo de materiais.</li><li>Teste com cuidado no espaÃ§o real e ajuste o que nÃ£o funcionar.</li></ol><pre>Minha atividade:
TrÃªs materiais necessÃ¡rios:
O que ocupa espaÃ§o sem ajudar:
Uma mudanÃ§a que quero testar:
CondiÃ§Ãµes do objeto real a conferir:
O que observei depois do teste:
O que vou manter ou ajustar:</pre><button id="imprimir">Imprimir ou salvar em PDF</button><p>Preencha nas suas notas ou no papel. Esta pÃ¡gina nÃ£o armazena respostas. VocÃª pode adaptar a ficha para uso prÃ³prio, citando ARCKHÉ AI quando redistribuir este modelo.</p></section>'''
page('recurso.html','Planeje uma pequena mudanÃ§a na sua mesa',body,"document.getElementById('imprimir').addEventListener('click',()=>window.print());")
body='''<p>ReferÃªncias didÃ¡ticas da personagem adulta original Lia Lume. Imagens criadas no recurso nativo do Codex. Elas ilustram escolhas de identidade, sem comprovar animaÃ§Ã£o ou publicaÃ§Ã£o em rede. Para seu desafio, crie uma personagem prÃ³pria.</p>'''
for n,title in [(1,'ApresentaÃ§Ã£o da personagem'),(6,'Vistas de identidade'),(7,'ReferÃªncia de corpo inteiro'),(8,'TrÃªs cenas com a mesma base'),(9,'PreparaÃ§Ã£o de movimento'),(14,'SequÃªncia ilustrada'),(15,'Um desvio deliberado para revisar')]:
 body+=f'<section><h2>{E(title)}</h2><img src="assets/img/aula-{n}.webp" width="1280" height="720" alt="{E(title)} de Lia Lume" loading="lazy"><p>'+('O broche vermelho Ã© um erro proposital de identidade. A referÃªncia aprovada usa broche dourado em semicÃ­rculo.' if n==15 else 'Compare rosto, cabelo, roupa e broche. O resultado de cada geraÃ§Ã£o precisa de conferÃªncia humana.')+'</p></section>'
page('galeria.html','Uma identidade, escolhas observÃ¡veis',body)
body='''<p>Fichas autorais do caso Lia Lume, personagem adulta fictÃ­cia. Copie para suas notas. Nenhuma conta social foi operada ou campanha executada na criaÃ§Ã£o deste material.</p><section><h2>Antes do dia 1</h2><ul><li>Identidade adulta original e sete referÃªncias analisadas.</li><li>Imagem-base aprovada e trÃªs cenas reais.</li><li>VÃ­deo de movimento real revisado.</li><li>Carrossel de quatro pÃ¡ginas exportado e legÃ­vel.</li><li>Conta acessÃ­vel com apresentaÃ§Ã£o de personagem virtual.</li><li>TrÃªs pilares, sete ideias e pelo menos trÃªs peÃ§as editoriais prontas.</li><li>Fontes, permissÃµes, legendas e identificaÃ§Ã£o conferidas.</li><li>CalendÃ¡rio com datas viÃ¡veis e cÃ³pia exportada.</li></ul><p>A reserva pode aproveitar as imagens, o vÃ­deo e o carrossel produzidos nas aulas. Uma peÃ§a pronta sÃ³ conta como publicaÃ§Ã£o quando estiver acessÃ­vel na rede e conferida.</p></section>
<section><h2>Ficha de sete referÃªncias</h2><pre>1. Paleta â€” autor/endereÃ§o, observaÃ§Ã£o, decisÃ£o prÃ³pria:
2. Luz â€” autor/endereÃ§o, observaÃ§Ã£o, decisÃ£o prÃ³pria:
3. Roupa â€” autor/endereÃ§o, observaÃ§Ã£o, decisÃ£o prÃ³pria:
4. CenÃ¡rio â€” autor/endereÃ§o, observaÃ§Ã£o, decisÃ£o prÃ³pria:
5. Enquadramento â€” autor/endereÃ§o, observaÃ§Ã£o, decisÃ£o prÃ³pria:
6. Linguagem â€” autor/endereÃ§o, observaÃ§Ã£o, decisÃ£o prÃ³pria:
7. Formato â€” autor/endereÃ§o, observaÃ§Ã£o, decisÃ£o prÃ³pria:
Materiais apenas para anÃ¡lise:
Materiais autorizados para enviar ao gerador:</pre></section>
<section><h2>DNA do exemplo e pedido de cena</h2><pre>Lia Lume â€” personagem adulta fictÃ­cia, aparÃªncia de 32 anos.
Pele morena; cabelo preto curto com mecha azul-esverdeada; olhos escuros.
Jaqueta ameixa; camiseta e calÃ§a creme; broche dourado em semicÃ­rculo.
Estilo de ilustraÃ§Ã£o 3D com textura de papel e argila.
Fixar rosto, cabelo, roupa, broche e estilo.
Variar pose, objeto e cenÃ¡rio coerente.
Cena: mantenha a personagem da referÃªncia e mostre-a segurando um caderno.
Fundo simples, luz suave, mÃ£os e rosto legÃ­veis. Sem texto na imagem.</pre><p>Escreva uma identidade prÃ³pria para seu projeto. A descriÃ§Ã£o nÃ£o garante resultado; compare cada arquivo com a referÃªncia aprovada.</p></section>
<section><h2>Roteiro do carrossel Â· quatro pÃ¡ginas</h2><ol><li><b>Pergunta:</b> Onde ficam seus lÃ¡pis? Personagem virtual criada com IA.</li><li><b>OpÃ§Ã£o:</b> Uma composiÃ§Ã£o ilustrada para reunir os materiais.</li><li><b>CritÃ©rio:</b> Confira espaÃ§o, integridade e estabilidade no objeto real.</li><li><b>Convite:</b> Abra a ficha gratuita e planeje uma mudanÃ§a possÃ­vel.</li></ol><p>Use texto legÃ­vel no editor; nÃ£o dependa de letras geradas dentro da imagem. As quatro pÃ¡ginas formam uma publicaÃ§Ã£o editorial.</p></section>
<section><h2>IdentificaÃ§Ãµes separadas</h2><pre>Editorial: personagem virtual criada com IA. Cena ilustrativa.
Estudo de oferta: personagem virtual criada com IA. Estudo fictÃ­cio de oferta, sem parceria comercial.
RelaÃ§Ã£o real: identificaÃ§Ã£o de IA + publicidade e vÃ­nculo verdadeiro, conforme contexto e regras da plataforma.
IndicaÃ§Ã£o remunerada real: informar que pode haver comissÃ£o, alÃ©m da identificaÃ§Ã£o publicitÃ¡ria aplicÃ¡vel.</pre><p>A regra editorial deste desafio identifica a personagem em todos os posts. Consulte tambÃ©m as exigÃªncias da rede. O aviso de IA nÃ£o substitui a identificaÃ§Ã£o comercial. O guia CONAR 2026 trata publicidade e responsabilidade, sem criar uma nova obrigaÃ§Ã£o universal de rotular qualquer IA.</p></section>
<section><h2>Rotina de uma publicaÃ§Ã£o</h2><pre>Tema e promessa:
Pilar e formato:
Roteiro ou sequÃªncia:
Materiais, origem e permissÃµes:
Arquivo e versÃ£o:
[ ] Identidade e mensagem conferidas.
[ ] Leitura, som e movimento conferidos quando aplicÃ¡veis.
[ ] Legenda, direitos e identificaÃ§Ã£o de IA conferidos.
[ ] Natureza comercial ou estudo corretamente identificados.
SituaÃ§Ã£o: planejado / em produÃ§Ã£o / pronto / publicado
EndereÃ§o e data real apÃ³s publicar:
Data da prÃ³xima consulta:
Minutos de trabalho ativo:
Filas, espera e pendÃªncias:</pre></section>
<section><h2>Cinco grupos de sinais</h2><ol><li><b>ExposiÃ§Ã£o:</b> visualizaÃ§Ãµes ou alcance, sem tratar definiÃ§Ãµes diferentes como equivalentes.</li><li><b>PermanÃªncia:</b> tempo de exibiÃ§Ã£o ou retenÃ§Ã£o, quando disponÃ­veis.</li><li><b>Utilidade:</b> salvamentos ou compartilhamentos, conforme objetivo.</li><li><b>Interesse:</b> cliques ou perguntas pertinentes, com critÃ©rio descrito.</li><li><b>Resultado:</b> conversas qualificadas ou transaÃ§Ãµes reais; estudo pode ser nÃ£o aplicÃ¡vel.</li></ol><pre>Fonte e definiÃ§Ã£o:
Data e tempo desde a publicaÃ§Ã£o:
ExposiÃ§Ã£o:
PermanÃªncia:
Utilidade:
Interesse:
Resultado comercial:
O que observei:
O que ainda nÃ£o sei:
PrÃ³xima consulta e aÃ§Ã£o:</pre><p><b>Exemplo fictÃ­cio:</b>20 salvamentos em 1.000 visualizaÃ§Ãµes = 2%. A razÃ£o usa essas contagens, nÃ£o pessoas Ãºnicas. Sem visualizaÃ§Ãµes disponÃ­veis, nÃ£o existe taxa calculÃ¡vel. Comparar exige mesma definiÃ§Ã£o e intervalo; uma taxa nÃ£o prova receita.</p></section>
<section><h2>TrÃªs ofertas para estudar</h2><article><h3>ServiÃ§o</h3><p>Um vÃ­deo curto de produto com escopo, revisÃ£o, prazo e uso definidos. SÃ³ anuncie como disponÃ­vel se vocÃª consegue produzir e cumprir as condiÃ§Ãµes.</p></article><article><h3>Produto prÃ³prio</h3><p>Um conjunto autoral de modelos de planejamento, existente e revisado. NÃ£o revenda material de terceiros ou cursos gratuitos ARCKHÉ como se fossem seus.</p></article><article><h3>IndicaÃ§Ã£o remunerada</h3><p>Um produto pertinente num programa que vocÃª realmente integra. Confira regras, direitos, adequaÃ§Ã£o e identificaÃ§Ã£o da comissÃ£o. NÃ£o existe afiliaÃ§Ã£o ARCKHÉ presumida neste curso.</p></article></section>
<section><h2>Encerramento com evidÃªncias</h2><p>21 editoriais  + 1 oferta adicional = 22 publicaÃ§Ãµes. Guarde arquivos e endereÃ§os. Confira trÃªs revisÃµes semanais e a Ãºltima consulta prevista apÃ³s a publicaÃ§Ã£o final. Uma lacuna diÃ¡ria deve aparecer como calendÃ¡rio estendido, sem alterar datas reais.</p><pre>Arquivos e referÃªncias conferidos:
Perfil e endereÃ§o:
Quantidade editorial publicada:
Post de oferta adicional:
SequÃªncia diÃ¡ria ou lacunas:
RevisÃµes de 7, 14 e 21 dias realizadas:
Ãšltima consulta realizada ou pendente:
O que observei:
O que ainda nÃ£o sei:
DecisÃ£o e prÃ³ximo passo:</pre><p>O resumo do acompanhamento usa declaraÃ§Ãµes suas. Ele nÃ£o acessa as redes nem certifica que um endereÃ§o corresponde Ã  publicaÃ§Ã£o.</p></section>'''
for i,d in enumerate(json.loads((R/'context/aulas-editoriais.json').read_text()),1):body+=f'<section id="aula-{i}"><h2>Aula {i} Â· {E(d["titulo"])}</h2><pre>{E(d["molde"])}</pre></section>'
body+='<section><h2>Fontes oficiais Â· consulta em 25/09/2026</h2><ul>'+''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></li>' for u,t in json.loads((R/'context/fontes.json').read_text()))+'</ul></section>'
page('caderno.html','Fichas para preparar e executar',body)
body='''<p>21 registros editoriais e uma oferta adicional. Preencher temas nÃ£o conclui o desafio. O painel usa suas declaraÃ§Ãµes; nÃ£o acessa, publica ou agenda conteÃºdo nas redes. Os dados ficam neste navegador. Exporte cÃ³pias e nÃ£o guarde senhas ou dados pessoais de contatos.</p><div class="stats" aria-live="polite"><p id="contagem"></p><p id="sequencia"></p><p id="revisao-resumo"></p><p id="pendencias"></p></div><p id="status" role="status">Pronto para preencher.</p><section><h2>Seu plano</h2><label>Projeto<input id="projeto" maxlength="200"></label><label>InÃ­cio planejado<input id="inicio" type="date"></label><button id="datas" type="button">Preencher apenas datas vazias</button><p>O botÃ£o sugere 21 dias seguidos e revisÃµes. NÃ£o altera datas jÃ¡ preenchidas. Depois de publicar, registre a data real.</p><button id="exportar" type="button">Exportar cÃ³pia JSON</button><label>Importar cÃ³pia JSON<input id="importar" type="file" accept="application/json,.json"></label><p>Importar substitui os campos atuais. Exporte antes para preservar outra versÃ£o. Arquivo invÃ¡lido Ã© rejeitado sem substituir os registros.</p></section><h2>PublicaÃ§Ãµes editoriais</h2><p>Para entrar na contagem, um registro precisa de situaÃ§Ã£o publicado, tema, data real, endereÃ§o HTTP/HTTPS Ãºnico, nome do arquivo e conferÃªncias marcadas. Isso Ã© uma conferÃªncia dos campos, nÃ£o uma verificaÃ§Ã£o externa.</p><div id="dias"></div><h2>Oferta adicional Â· publicaÃ§Ã£o 22</h2><div id="oferta"></div><h2>RevisÃµes semanais</h2><div id="revisoes"></div><section id="ultima"><h2>Ãšltima consulta</h2><p>Registre a consulta prevista apÃ³s a publicaÃ§Ã£o final. Ela pode acontecer depois do dia 21.</p></section>'''
script=(R/'assets/sprint.js').read_text()
page('sprint.html','Acompanhe o que realmente aconteceu',body,script)
