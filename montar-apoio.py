from pathlib import Path
from html import escape as E
import json
R=Path(__file__).resolve().parent
css='''body{margin:0;background:#f5f1e9;color:#292b2a;font:17px/1.65 system-ui}main,header,footer{max-width:850px;margin:auto;padding:22px}h1,h2,h3{font-family:Georgia,serif;line-height:1.2}h1{font-size:clamp(32px,6vw,52px)}a{color:#325550}section,article{border:1px solid #cdc9c0;background:#fffdf8;border-radius:12px;padding:22px;margin:18px 0}input,select,textarea,button{font:inherit;box-sizing:border-box;max-width:100%}input,textarea,select{width:100%;padding:10px;border:1px solid #797e77;border-radius:6px;background:#fff;color:#242824}label{display:block;margin:12px 0}button,.button{display:inline-block;padding:10px 16px;background:#325550;color:white;border:0;border-radius:6px;cursor:pointer;margin:6px 4px 6px 0}button:focus-visible,a:focus-visible{outline:3px solid #a75428;outline-offset:3px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#ede9e1;padding:14px;font:15px/1.6 system-ui}img{width:100%;height:auto;border-radius:8px}nav{display:flex;gap:18px;flex-wrap:wrap}.muted{color:#535952}*{box-sizing:border-box}output{font-weight:700}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}@media(max-width:500px){main,header,footer{padding:16px}section,article{padding:16px}}details{border:1px solid #cdc9c0;border-radius:12px;padding:16px;margin:14px 0;background:#fffdf8}summary{cursor:pointer;font-weight:700}input[type=checkbox]{width:auto;margin-right:8px}.check{display:flex;align-items:flex-start;gap:8px}.check input{margin-top:8px}.stats{background:#e9e3f0;padding:18px;border-radius:10px}small{display:block}.grid>*,details{min-width:0}@media print{nav,button{display:none}section{break-inside:avoid}}'''
def page(name,title,body,script=''):
 (R/name).write_text(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)} êÂ· Influenciador IA v6.2</title><style>{css}</style></head><body><header><nav><a href="curso.html#trilha">Curso</a><a href="caderno.html">Fichas</a><a href="sprint.html">21 dias</a><a href="recurso.html">Recurso aberto</a><a href="galeria.html">Galeria</a></nav></header><main><p>ARCKHê AI êÂ· Influenciador IA v6.2</p><h1>{E(title)}</h1>{body}</main><footer><a href="https://ARCKHê AI">Voltar ao portal ARCKHê AI</a></footer><script>{script}</script></body></html>')
body='''<p>Uma ficha aberta para planejar sua prêÂ³pria mesa criativa. Sem cadastro, coleta de contatos ou promessa de produtividade. Use objetos reais e confira suas condiêÂ§êÂµes; ilustraêÂ§êÂµes nêÂ£o provam estabilidade ou resistêÂªncia.</p><section><h2>Uma mudanêÂ§a possêÂ­vel</h2><ol><li>Escolha uma atividade que vocêÂª realiza nessa mesa.</li><li>Liste trêÂªs materiais que precisa alcanêÂ§ar durante a atividade.</li><li>Observe o espaêÂ§o disponêÂ­vel sem bloquear circulaêÂ§êÂ£o, cabos ou ventilaêÂ§êÂ£o.</li><li>Escolha um objeto êÂ­ntegro e estêÂ¡vel para organizar um grupo de materiais.</li><li>Teste com cuidado no espaêÂ§o real e ajuste o que nêÂ£o funcionar.</li></ol><pre>Minha atividade:
TrêÂªs materiais necessêÂ¡rios:
O que ocupa espaêÂ§o sem ajudar:
Uma mudanêÂ§a que quero testar:
CondiêÂ§êÂµes do objeto real a conferir:
O que observei depois do teste:
O que vou manter ou ajustar:</pre><button id="imprimir">Imprimir ou salvar em PDF</button><p>Preencha nas suas notas ou no papel. Esta pêÂ¡gina nêÂ£o armazena respostas. VocêÂª pode adaptar a ficha para uso prêÂ³prio, citando ARCKHê AI quando redistribuir este modelo.</p></section>'''
page('recurso.html','Planeje uma pequena mudanêÂ§a na sua mesa',body,"document.getElementById('imprimir').addEventListener('click',()=>window.print());")
body='''<p>ReferêÂªncias didêÂ¡ticas da personagem adulta original Lia Lume. Imagens criadas no recurso nativo do Codex. Elas ilustram escolhas de identidade, sem comprovar animaêÂ§êÂ£o ou publicaêÂ§êÂ£o em rede. Para seu desafio, crie uma personagem prêÂ³pria.</p>'''
for n,title in [(1,'ApresentaêÂ§êÂ£o da personagem'),(6,'Vistas de identidade'),(7,'ReferêÂªncia de corpo inteiro'),(8,'TrêÂªs cenas com a mesma base'),(9,'PreparaêÂ§êÂ£o de movimento'),(14,'SequêÂªncia ilustrada'),(15,'Um desvio deliberado para revisar')]:
 body+=f'<section><h2>{E(title)}</h2><img src="assets/img/aula-{n}.webp" width="1280" height="720" alt="{E(title)} de Lia Lume" loading="lazy"><p>'+('O broche vermelho êÂ© um erro proposital de identidade. A referêÂªncia aprovada usa broche dourado em semicêÂ­rculo.' if n==15 else 'Compare rosto, cabelo, roupa e broche. O resultado de cada geraêÂ§êÂ£o precisa de conferêÂªncia humana.')+'</p></section>'
page('galeria.html','Uma identidade, escolhas observêÂ¡veis',body)
body='''<p>Fichas autorais do caso Lia Lume, personagem adulta fictêÂ­cia. Copie para suas notas. Nenhuma conta social foi operada ou campanha executada na criaêÂ§êÂ£o deste material.</p><section><h2>Antes do dia 1</h2><ul><li>Identidade adulta original e sete referêÂªncias analisadas.</li><li>Imagem-base aprovada e trêÂªs cenas reais.</li><li>VêÂ­deo de movimento real revisado.</li><li>Carrossel de quatro pêÂ¡ginas exportado e legêÂ­vel.</li><li>Conta acessêÂ­vel com apresentaêÂ§êÂ£o de personagem virtual.</li><li>TrêÂªs pilares, sete ideias e pelo menos trêÂªs peêÂ§as editoriais prontas.</li><li>Fontes, permissêÂµes, legendas e identificaêÂ§êÂ£o conferidas.</li><li>CalendêÂ¡rio com datas viêÂ¡veis e cêÂ³pia exportada.</li></ul><p>A reserva pode aproveitar as imagens, o vêÂ­deo e o carrossel produzidos nas aulas. Uma peêÂ§a pronta sêÂ³ conta como publicaêÂ§êÂ£o quando estiver acessêÂ­vel na rede e conferida.</p></section>
<section><h2>Ficha de sete referêÂªncias</h2><pre>1. Paleta ê¢â¬â autor/endereêÂ§o, observaêÂ§êÂ£o, decisêÂ£o prêÂ³pria:
2. Luz ê¢â¬â autor/endereêÂ§o, observaêÂ§êÂ£o, decisêÂ£o prêÂ³pria:
3. Roupa ê¢â¬â autor/endereêÂ§o, observaêÂ§êÂ£o, decisêÂ£o prêÂ³pria:
4. CenêÂ¡rio ê¢â¬â autor/endereêÂ§o, observaêÂ§êÂ£o, decisêÂ£o prêÂ³pria:
5. Enquadramento ê¢â¬â autor/endereêÂ§o, observaêÂ§êÂ£o, decisêÂ£o prêÂ³pria:
6. Linguagem ê¢â¬â autor/endereêÂ§o, observaêÂ§êÂ£o, decisêÂ£o prêÂ³pria:
7. Formato ê¢â¬â autor/endereêÂ§o, observaêÂ§êÂ£o, decisêÂ£o prêÂ³pria:
Materiais apenas para anêÂ¡lise:
Materiais autorizados para enviar ao gerador:</pre></section>
<section><h2>DNA do exemplo e pedido de cena</h2><pre>Lia Lume ê¢â¬â personagem adulta fictêÂ­cia, aparêÂªncia de 32 anos.
Pele morena; cabelo preto curto com mecha azul-esverdeada; olhos escuros.
Jaqueta ameixa; camiseta e calêÂ§a creme; broche dourado em semicêÂ­rculo.
Estilo de ilustraêÂ§êÂ£o 3D com textura de papel e argila.
Fixar rosto, cabelo, roupa, broche e estilo.
Variar pose, objeto e cenêÂ¡rio coerente.
Cena: mantenha a personagem da referêÂªncia e mostre-a segurando um caderno.
Fundo simples, luz suave, mêÂ£os e rosto legêÂ­veis. Sem texto na imagem.</pre><p>Escreva uma identidade prêÂ³pria para seu projeto. A descriêÂ§êÂ£o nêÂ£o garante resultado; compare cada arquivo com a referêÂªncia aprovada.</p></section>
<section><h2>Roteiro do carrossel êÂ· quatro pêÂ¡ginas</h2><ol><li><b>Pergunta:</b> Onde ficam seus lêÂ¡pis? Personagem virtual criada com IA.</li><li><b>OpêÂ§êÂ£o:</b> Uma composiêÂ§êÂ£o ilustrada para reunir os materiais.</li><li><b>CritêÂ©rio:</b> Confira espaêÂ§o, integridade e estabilidade no objeto real.</li><li><b>Convite:</b> Abra a ficha gratuita e planeje uma mudanêÂ§a possêÂ­vel.</li></ol><p>Use texto legêÂ­vel no editor; nêÂ£o dependa de letras geradas dentro da imagem. As quatro pêÂ¡ginas formam uma publicaêÂ§êÂ£o editorial.</p></section>
<section><h2>IdentificaêÂ§êÂµes separadas</h2><pre>Editorial: personagem virtual criada com IA. Cena ilustrativa.
Estudo de oferta: personagem virtual criada com IA. Estudo fictêÂ­cio de oferta, sem parceria comercial.
RelaêÂ§êÂ£o real: identificaêÂ§êÂ£o de IA + publicidade e vêÂ­nculo verdadeiro, conforme contexto e regras da plataforma.
IndicaêÂ§êÂ£o remunerada real: informar que pode haver comissêÂ£o, alêÂ©m da identificaêÂ§êÂ£o publicitêÂ¡ria aplicêÂ¡vel.</pre><p>A regra editorial deste desafio identifica a personagem em todos os posts. Consulte tambêÂ©m as exigêÂªncias da rede. O aviso de IA nêÂ£o substitui a identificaêÂ§êÂ£o comercial. O guia CONAR 2026 trata publicidade e responsabilidade, sem criar uma nova obrigaêÂ§êÂ£o universal de rotular qualquer IA.</p></section>
<section><h2>Rotina de uma publicaêÂ§êÂ£o</h2><pre>Tema e promessa:
Pilar e formato:
Roteiro ou sequêÂªncia:
Materiais, origem e permissêÂµes:
Arquivo e versêÂ£o:
[ ] Identidade e mensagem conferidas.
[ ] Leitura, som e movimento conferidos quando aplicêÂ¡veis.
[ ] Legenda, direitos e identificaêÂ§êÂ£o de IA conferidos.
[ ] Natureza comercial ou estudo corretamente identificados.
SituaêÂ§êÂ£o: planejado / em produêÂ§êÂ£o / pronto / publicado
EndereêÂ§o e data real apêÂ³s publicar:
Data da prêÂ³xima consulta:
Minutos de trabalho ativo:
Filas, espera e pendêÂªncias:</pre></section>
<section><h2>Cinco grupos de sinais</h2><ol><li><b>ExposiêÂ§êÂ£o:</b> visualizaêÂ§êÂµes ou alcance, sem tratar definiêÂ§êÂµes diferentes como equivalentes.</li><li><b>PermanêÂªncia:</b> tempo de exibiêÂ§êÂ£o ou retenêÂ§êÂ£o, quando disponêÂ­veis.</li><li><b>Utilidade:</b> salvamentos ou compartilhamentos, conforme objetivo.</li><li><b>Interesse:</b> cliques ou perguntas pertinentes, com critêÂ©rio descrito.</li><li><b>Resultado:</b> conversas qualificadas ou transaêÂ§êÂµes reais; estudo pode ser nêÂ£o aplicêÂ¡vel.</li></ol><pre>Fonte e definiêÂ§êÂ£o:
Data e tempo desde a publicaêÂ§êÂ£o:
ExposiêÂ§êÂ£o:
PermanêÂªncia:
Utilidade:
Interesse:
Resultado comercial:
O que observei:
O que ainda nêÂ£o sei:
PrêÂ³xima consulta e aêÂ§êÂ£o:</pre><p><b>Exemplo fictêÂ­cio:</b>20 salvamentos em 1.000 visualizaêÂ§êÂµes = 2%. A razêÂ£o usa essas contagens, nêÂ£o pessoas êÂºnicas. Sem visualizaêÂ§êÂµes disponêÂ­veis, nêÂ£o existe taxa calculêÂ¡vel. Comparar exige mesma definiêÂ§êÂ£o e intervalo; uma taxa nêÂ£o prova receita.</p></section>
<section><h2>TrêÂªs ofertas para estudar</h2><article><h3>ServiêÂ§o</h3><p>Um vêÂ­deo curto de produto com escopo, revisêÂ£o, prazo e uso definidos. SêÂ³ anuncie como disponêÂ­vel se vocêÂª consegue produzir e cumprir as condiêÂ§êÂµes.</p></article><article><h3>Produto prêÂ³prio</h3><p>Um conjunto autoral de modelos de planejamento, existente e revisado. NêÂ£o revenda material de terceiros ou cursos gratuitos ARCKHê como se fossem seus.</p></article><article><h3>IndicaêÂ§êÂ£o remunerada</h3><p>Um produto pertinente num programa que vocêÂª realmente integra. Confira regras, direitos, adequaêÂ§êÂ£o e identificaêÂ§êÂ£o da comissêÂ£o. NêÂ£o existe afiliaêÂ§êÂ£o ARCKHê presumida neste curso.</p></article></section>
<section><h2>Encerramento com evidêÂªncias</h2><p>21 editoriais  + 1 oferta adicional = 22 publicaêÂ§êÂµes. Guarde arquivos e endereêÂ§os. Confira trêÂªs revisêÂµes semanais e a êÂºltima consulta prevista apêÂ³s a publicaêÂ§êÂ£o final. Uma lacuna diêÂ¡ria deve aparecer como calendêÂ¡rio estendido, sem alterar datas reais.</p><pre>Arquivos e referêÂªncias conferidos:
Perfil e endereêÂ§o:
Quantidade editorial publicada:
Post de oferta adicional:
SequêÂªncia diêÂ¡ria ou lacunas:
RevisêÂµes de 7, 14 e 21 dias realizadas:
êÅ¡ltima consulta realizada ou pendente:
O que observei:
O que ainda nêÂ£o sei:
DecisêÂ£o e prêÂ³ximo passo:</pre><p>O resumo do acompanhamento usa declaraêÂ§êÂµes suas. Ele nêÂ£o acessa as redes nem certifica que um endereêÂ§o corresponde êÂ  publicaêÂ§êÂ£o.</p></section>'''
for i,d in enumerate(json.loads((R/'context/aulas-editoriais.json').read_text()),1):body+=f'<section id="aula-{i}"><h2>Aula {i} êÂ· {E(d["titulo"])}</h2><pre>{E(d["molde"])}</pre></section>'
body+='<section><h2>Fontes oficiais êÂ· consulta em 25/09/2026</h2><ul>'+''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></li>' for u,t in json.loads((R/'context/fontes.json').read_text()))+'</ul></section>'
page('caderno.html','Fichas para preparar e executar',body)
body='''<p>21 registros editoriais e uma oferta adicional. Preencher temas nêÂ£o conclui o desafio. O painel usa suas declaraêÂ§êÂµes; nêÂ£o acessa, publica ou agenda conteêÂºdo nas redes. Os dados ficam neste navegador. Exporte cêÂ³pias e nêÂ£o guarde senhas ou dados pessoais de contatos.</p><div class="stats" aria-live="polite"><p id="contagem"></p><p id="sequencia"></p><p id="revisao-resumo"></p><p id="pendencias"></p></div><p id="status" role="status">Pronto para preencher.</p><section><h2>Seu plano</h2><label>Projeto<input id="projeto" maxlength="200"></label><label>InêÂ­cio planejado<input id="inicio" type="date"></label><button id="datas" type="button">Preencher apenas datas vazias</button><p>O botêÂ£o sugere 21 dias seguidos e revisêÂµes. NêÂ£o altera datas jêÂ¡ preenchidas. Depois de publicar, registre a data real.</p><button id="exportar" type="button">Exportar cêÂ³pia JSON</button><label>Importar cêÂ³pia JSON<input id="importar" type="file" accept="application/json,.json"></label><p>Importar substitui os campos atuais. Exporte antes para preservar outra versêÂ£o. Arquivo invêÂ¡lido êÂ© rejeitado sem substituir os registros.</p></section><h2>PublicaêÂ§êÂµes editoriais</h2><p>Para entrar na contagem, um registro precisa de situaêÂ§êÂ£o publicado, tema, data real, endereêÂ§o HTTP/HTTPS êÂºnico, nome do arquivo e conferêÂªncias marcadas. Isso êÂ© uma conferêÂªncia dos campos, nêÂ£o uma verificaêÂ§êÂ£o externa.</p><div id="dias"></div><h2>Oferta adicional êÂ· publicaêÂ§êÂ£o 22</h2><div id="oferta"></div><h2>RevisêÂµes semanais</h2><div id="revisoes"></div><section id="ultima"><h2>êÅ¡ltima consulta</h2><p>Registre a consulta prevista apêÂ³s a publicaêÂ§êÂ£o final. Ela pode acontecer depois do dia 21.</p></section>'''
script=(R/'assets/sprint.js').read_text()
page('sprint.html','Acompanhe o que realmente aconteceu',body,script)
