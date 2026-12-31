# -*- coding: utf-8 -*-
import json, os, re, sys, html, shutil
ROOT = os.path.dirname(os.path.abspath(__file__))
EMP = json.load(open(f"{ROOT}/empresa.json", encoding="utf-8"))
PRECOS = json.load(open(f"{ROOT}/precos.json", encoding="utf-8"))
AVAL = json.load(open(f"{ROOT}/avaliacoes.json", encoding="utf-8"))
sys.path.insert(0, ROOT)
import brasil
e = html.escape
GMB = EMP["ficha_google"]

def _mix(h,o,t):
    h=h.lstrip("#");o=o.lstrip("#")
    a=[int(h[i:i+2],16) for i in (0,2,4)];c=[int(o[i:i+2],16) for i in (0,2,4)]
    return "#"+"".join("%02x"%round(x+(y-x)*t) for x,y in zip(a,c))
BASE_CSS = open(f"{ROOT}/base.css",encoding="utf-8").read() + "\n" + open(f"{ROOT}/main_parts.css",encoding="utf-8").read()
def theme_css(t):
    a=t["acc"]; rgb=",".join(str(int(a.lstrip("#")[i:i+2],16)) for i in (0,2,4))
    v={"--c":a,"--c6":_mix(a,"#000000",.12),"--c7":_mix(a,"#000000",.3),"--c50":_mix(a,"#ffffff",.93),"--c100":_mix(a,"#ffffff",.82),"--c2":t.get("acc2",_mix(a,"#ffffff",.35)),
       "--k1":t["cta"][0],"--k2":t["cta"][1],"--r":t["r"],"--br":t["br"],"--fd":'Inter,"Inter Fallback",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif',"--fb":'Inter,"Inter Fallback",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif',
       "--meta-rgb":rgb,"--meta":"var(--c)","--meta-600":"var(--c6)","--meta-700":"var(--c7)","--meta-50":"var(--c50)","--meta-100":"var(--c100)","--cyan":"var(--c2)",
       "--shadow":f"0 1px 2px rgba(11,18,32,.04),0 14px 34px -14px rgba({rgb},.22)","--shadow-lg":f"0 30px 70px -26px rgba({rgb},.38)"}
    if a.lower() == "#0866ff":
        v.update({"--c6":"#0057D9","--c7":"#0046B0","--c50":"#EEF4FF","--c100":"#DCE8FF","--c2":"#00C2FF"})
    return ":root{"+";".join(f"{k}:{x}" for k,x in v.items())+"}"



QUEM = {
 "trafego-limeira": ("Quem vai cuidar dos seus anúncios",
   ["Eu sou o Matheus Rangel, de Limeira. Trabalho com tráfego pago desde 2016. Faz muitos anos que eu faço anúncio dar certo para negócios de vários tipos.",
    "Aprendi do jeito difícil: anúncio mal feito gasta dinheiro e não traz ninguém. Por isso eu cuido de cada real como se fosse meu. O público certo, o texto certo e o cliente caindo direto no seu WhatsApp.",
    "Você fala direto comigo. Eu explico tudo em palavras simples, sem enrolação."],
   ["Desde 2016", "Nota 5,0 no Google", "Limeira e região"], "tráfego pago"),
 "agencia-limeira": ("Quem está por trás da agência",
   ["Eu sou o Matheus Rangel, de Limeira. Desde 2016 eu ajudo empresas a aparecer e vender mais pela internet.",
    "Já vi muita empresa pagar por post bonito que não vende. Meu jeito é outro: primeiro entender o que você vende e para quem, depois fazer só o que traz cliente.",
    "Site, redes sociais e anúncios trabalham juntos e tudo termina no seu WhatsApp. Você tem uma pessoa para resolver, sem correr atrás de vários lugares."],
   ["Desde 2016", "Nota 5,0 no Google", "Limeira e região"], "marketing"),
 "cadastro-google": ("Quem vai cadastrar a sua empresa",
   ["Eu sou o Matheus Rangel, de Limeira. Trabalho com marketing na internet desde 2016. A minha própria empresa aparece no Google com nota 5,0.",
    "Eu conheço o que o Google olha quando alguém pesquisa perto de casa. Por isso o cadastro não é só preencher campos. É deixar tudo certo para a sua empresa ser encontrada.",
    "Eu cuido de tudo e explico cada passo em palavras simples. Você só me manda as informações pelo WhatsApp."],
   ["Desde 2016", "Nota 5,0 no Google", "Limeira e região"], "o Google"),
 "sites-vendas": ("Quem vai criar o seu site",
   ["Eu sou o Matheus Rangel, de Limeira. Faço marketing na internet desde 2016 e sei que site bonito que não vende não serve de nada.",
    "Por isso cada site que eu faço tem um objetivo só: fazer o seu cliente chamar no WhatsApp. Texto curto, tudo claro e rápido no celular.",
    "Você conversa direto comigo e tira todas as dúvidas antes de começar."],
   ["Desde 2016", "Nota 5,0 no Google", "Limeira e região"], "sites"),
 "automacao-whatsapp": ("Quem vai montar o seu atendimento",
   ["Eu sou o Matheus Rangel, de Limeira. Trabalho com marketing e vendas pela internet desde 2016 e conheço bem o seu problema: o cliente chama e ninguém responde na hora.",
    "Eu uso tecnologia para o seu WhatsApp atender na hora, do jeito certo, e passar para você só quem está pronto para comprar.",
    "Nada de robô travado nem conversa estranha. A ideia é soar como a sua empresa."],
   ["Desde 2016", "Nota 5,0 no Google", "Limeira e região"], "atendimento no WhatsApp"),
}
def quem_html(slug, cidade, home, btn, asset_fn, esc, site_url, razao):
    h, ps, chips, tema = QUEM[slug]
    if home:
        corpo = "".join("<p>" + esc(x) + "</p>" for x in ps)
        extra = '<p class="qs-l">Conheça a <a href="' + esc(site_url) + '" rel="noopener">' + esc(razao) + '</a>.</p>'
    else:
        corpo = "<p>Eu atendo " + esc(cidade or "Limeira e região") + " online. Eu sou o Matheus Rangel, de Limeira, e trabalho com " + esc(tema) + " desde 2016. A conversa é direto comigo, pelo WhatsApp.</p>"
        extra = ""
    cp = "".join("<li>" + esc(c) + "</li>" for c in chips)
    return ('<section class="qs"><div class="w qs-g"><figure class="photo-frame qs-photo"><img src="' + asset_fn("foto-sobre.webp") + '" alt="Retrato de quem atende você, em ambiente com luz azul e verde" width="700" height="982" loading="lazy"></figure>'
            '<div><span class="tag"><i></i>Quem sou eu?</span><h2>' + esc(h) + '</h2><div class="qs-t">' + corpo + '</div><ul class="qs-c">' + cp + '</ul>' + extra + btn("Falar comigo no WhatsApp") + '</div></div></section>')

ANIM_JS = "(function(){var d=document.documentElement;d.classList.add('js');var els=[].slice.call(document.querySelectorAll('.an'));if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('on')});return}els.forEach(function(c){[].forEach.call(c.querySelectorAll('.dor i,.mk'),function(m,i){m.style.setProperty('--d',(i*.32)+'s')})});var o=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');o.unobserve(x.target)}})},{threshold:.3});els.forEach(function(e){o.observe(e)})})();"
_TK = '<s class="mk"><svg viewBox="0 0 24 24" aria-hidden="true"><path pathLength="1" d="M5.5 12.5l4.3 4.3L18.5 7.5"/></svg></s>'
_XX = '<s class="mk"><svg viewBox="0 0 24 24" aria-hidden="true"><path pathLength="1" d="M7 7l10 10"/><path pathLength="1" d="M17 7L7 17"/></svg></s>'
def post_anim(b):
    def ul(m):
        mk = _XX if "no" in m.group(1).split() else _TK
        inner = m.group(2).replace("<li>", "<li>" + mk)
        return '<ul class="' + m.group(1) + '">' + inner + "</ul>"
    b = re.sub(r'<ul class="(ul(?: no)?)">(.*?)</ul>', ul, b, flags=re.S)
    b = b.replace('<div class="gr3 c2"><div class="cd dor">', '<div class="gr3 c2 an"><div class="cd dor">')
    b = b.replace('<div class="gr3 c3 pas">', '<div class="gr3 c3 pas an">')
    b = re.sub(r'<div class="gr3 c2">(?=<div class="cd"><h3>[^<]*</h3><ul class="ul)', '<div class="gr3 c2 an">', b)
    return b

GOOGLE_CSS = """
:root{--g:linear-gradient(100deg,#4285F4 0%,#EA4335 34%,#F9AB00 66%,#34A853 100%);--g90:linear-gradient(90deg,#4285F4 0 25%,#EA4335 25% 50%,#FBBC05 50% 75%,#34A853 75% 100%)}
.top{border-bottom:0;box-shadow:0 1px 0 var(--line)}.top::after{content:"";display:block;height:4px;background:var(--g90)}
.hero h1 .c{background:linear-gradient(100deg,#1e8e3e,#34A853);-webkit-background-clip:text;background-clip:text;color:transparent}.gl{background:none!important;-webkit-text-fill-color:currentColor}.gl1{color:#4285F4}.gl2{color:#EA4335}.gl3{color:#FBBC05}.gl4{color:#4285F4}.gl5{color:#34A853}.gl6{color:#EA4335}
.hero{background:radial-gradient(520px 340px at 8% 6%,rgba(66,133,244,.16),transparent 70%),radial-gradient(480px 320px at 96% 12%,rgba(234,67,53,.13),transparent 70%),radial-gradient(520px 340px at 90% 92%,rgba(52,168,83,.15),transparent 70%),radial-gradient(420px 280px at 4% 96%,rgba(251,188,5,.18),transparent 70%),#fff}
.tag{background:#fff;border:1.5px solid transparent;background-image:linear-gradient(#fff,#fff),var(--g);background-origin:border-box;background-clip:padding-box,border-box;color:#3c4043}
.btn.cta{background:linear-gradient(135deg,#4285F4,#1a73e8);box-shadow:0 14px 30px -12px #1a73e8,inset 0 1px 0 rgba(255,255,255,.3)}
.cd{border-top:4px solid #4285F4}.cd:nth-child(4n+2){border-top-color:#EA4335}.cd:nth-child(4n+3){border-top-color:#FBBC05}.cd:nth-child(4n+4){border-top-color:#34A853}
.pas .cd::before{background:#4285F4;box-shadow:0 10px 20px -8px rgba(66,133,244,.6)}.pas .cd:nth-child(4n+2)::before{background:#EA4335;box-shadow:0 10px 20px -8px rgba(234,67,53,.6)}.pas .cd:nth-child(4n+3)::before{background:#F9AB00;box-shadow:0 10px 20px -8px rgba(249,171,0,.6)}.pas .cd:nth-child(4n+4)::before{background:#34A853;box-shadow:0 10px 20px -8px rgba(52,168,83,.6)}
.cta-box{background:radial-gradient(420px 260px at 6% 100%,rgba(52,168,83,.55),transparent 70%),radial-gradient(420px 260px at 96% 0%,rgba(234,67,53,.5),transparent 70%),radial-gradient(360px 220px at 100% 100%,rgba(251,188,5,.45),transparent 70%),linear-gradient(135deg,#4285F4,#1a56c4)}
.cta-box .btn.cta{background:#fff;color:#1a73e8}
.hl{color:#1a73e8}.fq summary::marker{color:#4285F4}
footer{border-top:0;position:relative}footer::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--g90)}
h2{position:relative}
.hd h2::after{content:"";display:block;width:84px;height:5px;border-radius:99px;background:var(--g90);margin-top:14px}.hero .hd h2::after,.hd[style*="center"] h2::after{margin-left:auto;margin-right:auto}

.pc{text-align:center;align-items:center}.pc .btn,.pc a.btn{justify-content:center;margin-left:auto;margin-right:auto}.pc .pv,.pc .parc,.pc h3,.pc small,.pc p{text-align:center}
"""

def _rgba(h,a):
    h=h.lstrip("#"); return "rgba(%d,%d,%d,%s)"%(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),a)
def pal_css(p):
    a,b,c,d=p
    g="linear-gradient(100deg,%s 0%%,%s 50%%,%s 100%%)"%(a,c,b)
    s="linear-gradient(90deg,%s 0 25%%,%s 25%% 50%%,%s 50%% 75%%,%s 75%% 100%%)"%(a,b,c,d)
    o=":root{--g:%s;--g90:%s}"%(g,s)
    o+=".top{border-bottom:0;box-shadow:0 1px 0 var(--line)}.top::after{content:\"\";display:block;height:4px;background:var(--g90)}"
    o+=".hero h1 .c{background:var(--g);-webkit-background-clip:text;background-clip:text;color:transparent}"
    o+=".hero{background:radial-gradient(520px 340px at 8%% 6%%,%s,transparent 70%%),radial-gradient(480px 320px at 96%% 12%%,%s,transparent 70%%),radial-gradient(520px 340px at 90%% 92%%,%s,transparent 70%%),radial-gradient(420px 280px at 4%% 96%%,%s,transparent 70%%),#fff}"%(_rgba(a,.14),_rgba(b,.12),_rgba(c,.13),_rgba(d,.11))
    o+=".cd{border-top:4px solid %s}.cd:nth-child(4n+2){border-top-color:%s}.cd:nth-child(4n+3){border-top-color:%s}.cd:nth-child(4n+4){border-top-color:%s}"%(a,b,c,d)
    for i,col in enumerate((a,b,c,d)):
        sel=".pas .cd::before" if i==0 else ".pas .cd:nth-child(4n+%d)::before"%(i+1)
        o+="%s{background:%s;box-shadow:0 10px 20px -8px %s}"%(sel,col,_rgba(col,.55))
    o+=".cta-box{background:radial-gradient(420px 260px at 6%% 100%%,%s,transparent 70%%),radial-gradient(420px 260px at 96%% 0%%,%s,transparent 70%%),radial-gradient(360px 220px at 100%% 100%%,%s,transparent 70%%),linear-gradient(135deg,%s,%s)}"%(_rgba(c,.55),_rgba(b,.5),_rgba(d,.45),a,d)
    o+=".cta-box .btn.cta{background:#fff;color:%s}"%a
    o+="footer{border-top:0;position:relative}footer::before{content:\"\";position:absolute;left:0;right:0;top:0;height:4px;background:var(--g90)}"
    o+=".hd h2::after{content:\"\";display:block;width:84px;height:5px;border-radius:99px;background:var(--g90);margin-top:14px}.hero .hd h2::after{margin-left:auto;margin-right:auto}"
    return o
CHIPS = {"trafego-limeira": ("alvo","google-ads"), "agencia-limeira": ("maleta","lampada"), "cadastro-google": ("google-negocio","mapa"), "sites-vendas": ("criacao-site","site-publicado"), "automacao-whatsapp": ("robo-engrenagem","chat-raio")}
GFONT = "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;600&display=optional"
CALC_JS = """(function(){function brl(n){return 'R$ '+n.toLocaleString('pt-BR')}
document.querySelectorAll('.calc').forEach(function(c){var g=+c.getAttribute('data-gestao')||0,d=+c.getAttribute('data-dia')||30,MIN=30,MAX=1000,abaixo=false;
var wa=c.querySelector('.js-wa'),base=wa?wa.getAttribute('data-msg'):'',url=wa?wa.getAttribute('data-base'):'';
function q(k){return c.querySelector('[data-k="'+k+'"]')}
function up(){var mes=d*30;q('dia').textContent=brl(d);q('dia2').textContent=brl(d);q('mes').textContent=brl(mes);q('mes2').textContent=brl(mes);q('total').textContent=brl(g+mes);
var h=q('hint');if(abaixo){h.className='calc-hint low';h.textContent='Valor abaixo do mínimo para a estratégia: o mínimo é R$ 30 por dia.'}else if(d<=50){h.className='calc-hint ok';h.textContent='Dentro do recomendado (R$ 30 a R$ 50 por dia).'}else{h.className='calc-hint hi';h.textContent='Acima do recomendado: mais alcance e mais mensagens.'}
c.querySelector('[data-d="10"]').disabled=d>=MAX;
if(wa){wa.href=url+'?text='+encodeURIComponent(base+' Pensei em investir '+brl(d)+' por dia em anúncios ('+brl(mes)+' no mês), pagos direto às plataformas.')}}
c.querySelectorAll('[data-d]').forEach(function(b){b.addEventListener('click',function(){var n=d+(+b.getAttribute('data-d'));abaixo=n<MIN;d=Math.min(MAX,Math.max(MIN,n));up()})});up()})})();"""
WA_SVG = '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7a11 11 0 0 1-4.6-4.1c-.4-.5-1.1-1.5-1.1-2.8s.7-2 1-2.3a1 1 0 0 1 .7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6-.3.4c-.1.1-.3.3-.1.6a7.6 7.6 0 0 0 3.4 2.9c.3.1.5.1.6-.1l.9-1.1c.2-.2.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.1.1.6-.1 1.1z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3zm5 3.5A4.5 4.5 0 1 1 7.5 12 4.5 4.5 0 0 1 12 7.5zm0 2A2.5 2.5 0 1 0 14.5 12 2.5 2.5 0 0 0 12 9.5zM17.3 6a1.1 1.1 0 1 1-1.1 1.1A1.1 1.1 0 0 1 17.3 6z"/></svg>'
LI_SVG = '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-1.9 3.7-1.9 4 0 4.7 2.6 4.7 6V21h-4v-5c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.700V21h-4z"/></svg>'


INCLUSO = [
  ("Campanhas no Instagram e no Facebook", "Criamos e configuramos as campanhas no Meta Ads, com objetivo, orçamento e posicionamentos certos."),
  ("Anúncios no Google", "Quando faz sentido para o seu negócio, combinamos também anúncios na busca do Google."),
  ("Público certo, na sua região", "Segmentamos por localização, idade e interesses para o anúncio aparecer para quem tem chance real de comprar."),
  ("Desenvolvimento de página de vendas simples", "Criamos uma página simples e direta para o anúncio: apresenta a oferta, qualifica o interessado e leva com um toque para o seu WhatsApp."),
  ("Clientes direto no seu WhatsApp", "Os anúncios levam a pessoa para uma conversa com você, onde a venda acontece."),
  ("Criação dos criativos", "Produzimos os anúncios em imagem e vídeo, com a cara da sua empresa."),
  ("Gestão e ajuste das campanhas", "Acompanhamos os números e ajustamos público, anúncios e verba para baixar o custo de cada cliente."),
  ("Estratégia de marketing", "Definimos a oferta, a mensagem e o caminho do anúncio até a conversa no WhatsApp."),
  ("Painel de métricas e relatórios", "Você acompanha quanto investiu, quantas mensagens chegaram e quanto custou cada uma."),
  ("Roteiro de atendimento", "Ajudamos você a responder rápido e conduzir a conversa até a venda."),
  ("Acompanhamento do Instagram", "Dicas para o seu perfil passar confiança para quem chega pelo anúncio."),
  ("Atendimento direto com a gente", "Você fala pelo WhatsApp, sem atendente e sem robô. Sem contrato: se um dia parar, a conta de anúncios continua no seu nome."),
]
EYEBROW = {"dor": "O problema", "solucao": "A solução", "passos": "Como funciona", "preco": "Preço", "precos": "Valores", "filtro": "Para quem é", "servicos": "O que fazemos", "cidades": "Onde atendemos", "faq": "Dúvidas", "calc": "Quanto custa"}
GCOLORS = ["#4285F4", "#EA4335", "#FBBC05", "#34A853"]
SYM = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><symbol id="i-g" viewBox="0 0 24 24"><path fill="#4285F4" d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.9h5.4a4.6 4.6 0 01-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.4z"/><path fill="#34A853" d="M12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0012 22z"/><path fill="#FBBC05" d="M6.4 14c-.2-.6-.3-1.3-.3-2s.1-1.4.3-2V7.4H3.1a10 10 0 000 9.2z"/><path fill="#EA4335" d="M12 5.9c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 003.1 7.4L6.4 10c.8-2.3 3-4.1 5.6-4.1z"/></symbol><symbol id="i-check" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.5"/><path d="M8 12.3l2.7 2.7L16.2 9.5"/></g></symbol></defs></svg>'
from urllib.parse import quote as _q

def make(site):
    _ps = [pp["rel"] for pp in site["paginas"]]
    if "privacidade" not in _ps:
        site["paginas"] = site["paginas"] + [
         {"rel": "privacidade", "title": "Política de privacidade | " + site["marca"], "desc": "Como tratamos os dados de quem entra em contato por este site.", "h1": "Política de privacidade", "blocos": [
          {"t": "texto", "h": "Quais dados usamos", "ps": ["Este site não tem cadastro nem login. Quando você clica no botão de WhatsApp, a conversa acontece no próprio WhatsApp, e usamos o que você escrever (nome, telefone e mensagem) só para responder ao seu contato.", "O site pode registrar dados simples de visita, como páginas acessadas e tipo de aparelho, para entendermos o que funciona. Esses dados não identificam você pelo nome.", "O WhatsApp é um serviço da Meta e tem a política de privacidade própria dele. Ao chamar no WhatsApp, você concorda com esta política."]},
          {"t": "texto", "h": "Com quem compartilhamos", "ps": ["Não vendemos seus dados. Eles ficam com a " + EMP["razao_social"] + " e só são repassados quando a lei exigir ou para prestar o serviço que você pediu."]},
          {"t": "texto", "h": "Seus direitos", "ps": ["Pela Lei Geral de Proteção de Dados (LGPD), você pode pedir acesso, correção ou exclusão dos seus dados. É só mandar uma mensagem no WhatsApp " + EMP["telefone"] + "."]}]},
         {"rel": "termos", "title": "Termos de uso | " + site["marca"], "desc": "Regras de uso deste site e do contato pelo WhatsApp.", "h1": "Termos de uso", "blocos": [
          {"t": "texto", "h": "Sobre este site", "ps": ["Este site apresenta serviços da " + EMP["razao_social"] + " (CNPJ " + EMP["cnpj"] + "). As informações servem para você entender o serviço e falar com a gente. A contratação é combinada por conversa no WhatsApp."]},
          {"t": "texto", "h": "Valores e resultados", "ps": ["Os valores mostrados podem mudar. O que vale é o combinado na conversa. Os resultados variam conforme o negócio, a oferta e o atendimento, e não prometemos posição no Google nem número de vendas."]},
          {"t": "texto", "h": "Desistência e reembolso", "ps": ["Como a contratação é feita à distância, você pode desistir em até 7 dias depois de contratar, como a lei prevê (Código de Defesa do Consumidor, art. 49). É só avisar pelo WhatsApp " + EMP["telefone"] + ". O valor pago é devolvido pelo mesmo meio de pagamento.", "Qualquer outra condição, como prazo de entrega e forma de pagamento, é combinada por escrito na conversa antes da contratação."]},
          {"t": "texto", "h": "Marcas de terceiros", "ps": ["Google, Facebook, Instagram e WhatsApp são marcas de seus respectivos donos. Este site não é afiliado, patrocinado ou endossado por eles."]}]}]
    if site.get("quem"): QUEM[site["slug"]] = tuple(site["quem"])
    pub = site.get("publicado", False)
    clean = pub or bool(os.environ.get("VERCEL")) or bool(os.environ.get("LINKS_LIMPOS"))
    T = site["tema"]
    todos = []

    def tok(s):
        return re.sub(r"\{\{p:([a-z_]+):([a-z_]+)\}\}", lambda m: PRECOS[m.group(1)][m.group(2)], s)

    def plano_txt(k):
        pr = PRECOS[k]; v = pr["valor"]; per = pr["periodo"]
        if per.startswith("a partir de"):
            return '"' + pr["nome"] + '" com valor a partir de ' + v
        return '"' + pr["nome"] + '" no valor de ' + v + (" por mês" if "por mês" in per else "")
    def wa(ctx="", plano=None):
        k = plano or site.get("preco_chave")
        if k:
            t = "Olá, Matheus! Passei pelo seu site e quero contratar " + plano_txt(k) + "." + ((" Minha empresa fica em " + ctx + ".") if ctx else "")
        else:
            t = "Olá! Vim pelo site e quero saber sobre " + site["servico"] + ((" em " + ctx) if ctx else "") + "."
        return "https://wa.me/" + EMP["whatsapp_e164"] + "?text=" + _q(t)

    _fv = "?v=2" if site["slug"] == "agencia-limeira" else ""
    _fp = "/" if pub else "./"
    FAVLINKS = ('<link rel="icon" href="' + _fp + 'favicon.ico' + _fv + '" sizes="48x48">'
                '<link rel="icon" type="image/png" sizes="48x48" href="' + _fp + 'assets/favicon-48.png' + _fv + '">'
                '<link rel="icon" type="image/png" sizes="192x192" href="' + _fp + 'assets/favicon-192.png' + _fv + '">'
                '<link rel="apple-touch-icon" href="' + _fp + 'assets/apple-touch-icon.png' + _fv + '">')
    def render(p):
        p = dict(p); p["title"] = tok(p["title"]); p["desc"] = tok(p["desc"])
        rel = p["rel"]
        depth = len(rel.split("/")) if rel else 0
        up = "../" * depth
        def href(to):
            if to == "":
                return (up + "index.html") if not clean else (up or "./")
            return up + to + ("/index.html" if not clean else "/")
        def asset(n): return up + "assets/" + n
        def ic(n, alt="", cls=""):
            c = (' class="' + cls + '"') if cls else ""
            return '<img' + c + ' src="' + asset(n + ".webp") + '" alt="' + e(alt) + '" width="96" height="96" loading="lazy">'
        cidade = p.get("cidade", "")
        ANCHOR = "#preco" if any(b["t"] in ("preco", "precos", "calc") for b in p["blocos"]) else href("") + "#preco"
        def BTN(txt="Quero falar no WhatsApp", plano=None):
            return '<a class="btn cta js-wa" href="' + (wa(cidade, plano) if plano else ANCHOR) + '" rel="noopener"><img src="' + asset("whatsapp.webp") + '" alt="" width="28" height="28">' + e(txt) + '</a>'
        faqs = []
        body = ""; ctad = None
        def eyebrow(t):
            return ('<span class="tag"><i></i>' + EYEBROW[t] + '</span>') if t in EYEBROW else ""
        usa_calc = False
        for blk in p["blocos"]:
            t = blk["t"]
            if t == "hero":
                h1 = e(blk["h1"]).replace("[[", '<span class="c">').replace("]]", "</span>")
                if True: h1 = h1.replace("Google", ''.join('<span class="gl gl%d">%s</span>' % (i + 1, ch) for i, ch in enumerate("Google")))
                h1 = re.sub(r"(?<!\w)Instagram(?!\w)", '<span class="ig">Instagram</span>', h1)
                h1 = re.sub(r"(?<!\w)WhatsApp(?!\w)", '<span class="wa">WhatsApp</span>', h1)
                body += ('<section class="hero h-' + T["hero"] + '"><div class="w hg"><div><span class="tag">' + ic(site["icone"]) + e(blk["tag"]) + '</span><h1>' + h1 + '</h1><p class="lead">' + e(tok(blk["sub"])) + '</p>' + BTN(blk.get("btn", "Quero falar no WhatsApp")) + '<p class="sub">' + e(blk.get("nota", "Resposta direto no WhatsApp, sem robô.")) + '</p><a class="gb" href="' + GMB + '" target="_blank" rel="noopener"><svg aria-hidden="true"><use href="#i-g"/></svg><span class="st">★★★★★</span><span><b>Nota 5,0</b> no Google · mais de 80 avaliações</span></a></div><div class="hf"><img class="p" src="' + asset("foto.webp") + '" alt="Matheus Rangel, Limeira SP" width="800" height="860" fetchpriority="high"><span class="ch c1">' + ic(blk.get("i1", CHIPS.get(site["slug"], ("alvo","alvo"))[0])) + '</span><span class="ch c2">' + ic(blk.get("i2", CHIPS.get(site["slug"], ("alvo","alvo"))[1])) + '</span></div></div></section>')
            elif t == "dor":
                its = "".join('<div class="cd dor"><i><svg class="x" viewBox="0 0 24 24" aria-hidden="true"><path pathLength="1" d="M7 7l10 10"/><path pathLength="1" d="M17 7L7 17"/></svg></i><h3>' + e(x) + '</h3></div>' for x in blk["itens"])
                body += '<section class="soft"><div class="w"><div class="hd">' + eyebrow(t) + '<h2>' + e(blk["h"]) + '</h2></div><div class="gr3 c2">' + its + '</div></div></section>'
            elif t in ("solucao", "servicos"):
                its = "".join('<div class="cd">' + ic(x["i"], cls="ic") + '<h3>' + e(x["h"]) + '</h3><p>' + e(tok(x["t"])) + '</p></div>' for x in blk["itens"])
                body += '<section><div class="w"><div class="hd">' + eyebrow(t) + '<h2>' + e(blk["h"]) + '</h2></div><div class="gr3 c3">' + its + '</div></div></section>'
            elif t == "passos":
                its = "".join('<div class="cd"><h3>' + e(x["h"]) + '</h3><p>' + e(tok(x["t"])) + '</p></div>' for x in blk["itens"])
                body += '<section class="tint" id="como"><div class="w"><div class="hd">' + eyebrow(t) + '<h2>' + e(blk["h"]) + '</h2></div><div class="gr3 c3 pas">' + its + '</div></div></section>'
            elif t in ("preco", "precos"):
                chaves = [blk["chave"]] if t == "preco" else blk["chaves"]
                cards = ""
                for k in chaves:
                    pcr = PRECOS[k]
                    cards += ('<div class="pc"><h3>' + e(pcr["nome"]) + '</h3><small>' + e(pcr["periodo"]) + '</small><div class="pv">' + e(pcr["valor"]) + '</div><div class="parc">' + e(pcr["parcelas"]) + '</div>'
                              + (('<div class="pix">' + e(pcr["pix"]) + '</div>') if pcr.get("pix") else "")
                              + (('<p class="mut" style="margin:10px 0 0">' + e(pcr["resumo"]) + '</p>') if t == "precos" else "") + BTN("Quero este no WhatsApp", k) + '</div>')
                if t == "preco":
                    its = "".join("<li>" + e(x) + "</li>" for x in blk["itens"])
                    body += '<section id="preco"><div class="w"><div class="hd">' + eyebrow(t) + '<h2>' + e(blk["h"]) + '</h2></div><div class="pg d2"><div><h3>' + e(blk.get("sub", "O que está incluso")) + '</h3><ul class="ul">' + its + '</ul></div>' + cards + '</div></div></section>'
                else:
                    body += '<section id="preco"><div class="w"><div class="hd">' + eyebrow(t) + '<h2>' + e(blk["h"]) + '</h2>' + (('<p class="lead">' + e(blk["sub"]) + '</p>') if blk.get("sub") else "") + '</div><div class="gr3 c' + ("2" if len(chaves) == 4 else str(len(chaves))) + '">' + cards + '</div></div></section>'
            elif t == "calc":
                usa_calc = True
                g = PRECOS["trafego_gestao"]; gn = int(g["num"]); gv = g["valor"]
                fmt = lambda n: "R$ " + f"{n:,}".replace(",", ".")
                msg = "Olá, Matheus! Passei pelo seu site e quero contratar " + plano_txt("trafego_gestao") + "." + ((" Minha empresa fica em " + cidade + ".") if cidade else "")
                base = "https://wa.me/" + EMP["whatsapp_e164"]
                its = "".join('<li><svg aria-hidden="true"><use href="#i-check"/></svg><span><b>' + e(a) + '</b>' + e(d) + '</span></li>' for a, d in INCLUSO)
                wimg = '<img src="' + asset("whatsapp.webp") + '" alt="" width="28" height="28">'
                body += ('<section class="tint" id="preco"><div class="w"><div class="hd ct">' + eyebrow("calc") + '<h2>' + e(blk["h"]) + '</h2><p class="lead">Dois valores separados e claros. Sem contrato e sem multa.</p></div>'
                  '<div class="calc-wrap"><div class="calc" data-gestao="' + str(gn) + '" data-dia="30"><small class="calc-k">Simule o seu investimento no mês</small><div class="calc-l"><div class="calc-item"><span class="calc-n">1. Gestão dos anúncios <em>(nosso trabalho)</em></span><div class="calc-v">' + e(gv) + '<small>/mês</small></div><p class="calc-nota">Valor fixo referente ao nosso trabalho (mão de obra).</p></div><div class="calc-op" aria-hidden="true">+</div>'
                  '<div class="calc-item"><span class="calc-n">2. Verba dos anúncios <em>(você paga direto à Meta e ao Google)</em></span><div class="calc-ctl"><button type="button" class="calc-b" data-d="-10" aria-label="Diminuir R$ 10 por dia">&minus;</button><div class="calc-dia"><output data-k="dia" aria-live="polite">R$ 30</output><small>por dia</small></div><button type="button" class="calc-b" data-d="10" aria-label="Aumentar R$ 10 por dia">+</button></div>'
                  '<p class="calc-conta"><span data-k="dia2">R$ 30</span> por dia &times; 30 dias = <b data-k="mes">R$ 900</b>/mês</p><p class="calc-hint ok" data-k="hint">Dentro do recomendado (R$ 30 a R$ 50 por dia).</p><p class="calc-nota">Esse valor não passa por nós: você paga no seu cartão ou Pix, direto para as plataformas.</p></div></div>'
                  '<div class="calc-op calc-eq" aria-hidden="true">=</div><div class="calc-r"><div class="calc-total"><span>Investimento total no mês</span><b data-k="total">' + fmt(gn + 900) + '</b><small><span class="calc-nw">gestão ' + e(gv) + '</span> + <span class="calc-nw">anúncios <span data-k="mes2">R$ 900</span></span></small></div>'
                  '<p class="calc-sc"><span class="calc-sc-ic" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" style="vertical-align:-3px;margin-right:6px"><circle cx="12" cy="12" r="10" fill="currentColor"/><path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span>Sem contrato: você pode parar quando quiser.</p>'
                  '<a class="btn cta js-wa" data-msg="' + e(msg) + '" data-base="' + base + '" href="' + base + '?text=' + _q(msg) + '" rel="noopener">' + wimg + 'Quero começar</a></div></div></div>'
                  '<div class="inc"><div class="hd ct"><span class="tag"><i></i>Plano de gestão</span><h2>O que está incluso no plano?</h2><p class="lead">Tudo isso está dentro dos ' + e(gv) + ' por mês. A verba dos anúncios é à parte e vai direto para as plataformas.</p></div><ul class="inc-list">' + its + '</ul></div></div></section>')
            elif t == "filtro":
                a = "".join("<li>" + e(x) + "</li>" for x in blk["para"]); n = "".join("<li>" + e(x) + "</li>" for x in blk["nao"])
                body += '<section class="soft"><div class="w"><div class="hd">' + eyebrow(t) + '<h2>' + e(blk["h"]) + '</h2></div><div class="gr3 c2"><div class="cd"><h3>É para você se</h3><ul class="ul">' + a + '</ul></div><div class="cd"><h3>Não é para você se</h3><ul class="ul no">' + n + '</ul></div></div></div></section>'
            elif t == "provas":
                def rc(i, r):
                    return ('<figure class="gr"><div class="gr-top"><span class="av" style="background:' + GCOLORS[i % 4] + '">' + e(r["nome"].strip()[0].upper()) + '</span><span class="gr-n"><b>' + e(r["nome"]) + '</b>' + ('<span class="lg">Local Guide</span>' if r.get("guia") else "") + '</span><svg class="gr-g" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-g"/></svg></div><div class="gr-st" role="img" aria-label="5 estrelas"></div><blockquote>' + e(r["texto"]) + '</blockquote></figure>')
                A = "".join(rc(i, r) for i, r in enumerate(AVAL[:10])); B = "".join(rc(i + 1, r) for i, r in enumerate(AVAL[10:]))
                dup = lambda s: s + s.replace('<figure class="gr">', '<figure class="gr" aria-hidden="true">')
                body += ('<section class="g-sec" id="avaliacoes"><div class="w"><div class="g-card"><div class="g-head"><div class="g-brand"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-g"/></svg><span><b>Avaliações no Google</b><small>Matheus Rangel · Gestor de Tráfego Pago</small></span></div><div class="g-score"><span class="g-big">5,0</span><span><span class="g-stars" aria-hidden="true"></span><small><b>Excelente</b> · mais de 80 avaliações</small></span></div><a class="btn btn-ghost g-btn" href="' + GMB + '" target="_blank" rel="noopener">Ver todas no Google</a></div>'
                         '<div class="marquee"><div class="track">' + dup(A) + '</div></div><div class="marquee rev"><div class="track">' + dup(B) + '</div></div></div></div></section>')
                body += ("" if p["rel"] == "sobre" else quem_html(site["slug"], cidade, p["rel"] == "", BTN, asset, e, EMP["site_principal"], EMP["razao_social"]))
            elif t == "mapa":
                MB = {"trafego-limeira": ["Reuniões por videochamada", "Anúncios pensados para a sua cidade e o seu bairro", "Painel simples para acompanhar de onde estiver"],
                      "agencia-limeira": ["Reuniões por videochamada", "Anúncios, redes sociais e site com uma pessoa só", "Conversa direto no WhatsApp, sem robô"],
                      "cadastro-google": ["Atendimento 100% online", "Perfil no Google e no Maps para a sua cidade", "Você manda os dados pelo WhatsApp"],
                      "sites-vendas": ["Reuniões por videochamada", "Site feito para o seu negócio e a sua cidade", "Tudo combinado pelo WhatsApp"],
                      "automacao-whatsapp": ["Reuniões por videochamada", "Atendimento ajustado ao seu tipo de negócio", "Conversa direto no WhatsApp com uma pessoa de verdade"]}
                lis = "".join('<li><svg aria-hidden="true"><use href="#i-check"/></svg>' + e(x) + '</li>' for x in (site.get("mb") or MB.get(site["slug"], [])))
                body += ('<section class="mapa"><div class="w bg"><div><span class="tag on"><i></i>Atendimento online</span><h2>De Limeira para <span class="gt">todo o Brasil</span></h2><p class="lead">' + e(blk.get("sub", "Além da região de Campinas, atendemos empresas de qualquer estado por WhatsApp e videochamada. O trabalho é feito para a sua cidade, onde quer que ela esteja.")) + '</p><ul class="mb">' + lis + '</ul>' + BTN("Atender minha empresa") + '</div><div class="bw">' + brasil.svg() + '</div></div></section>')
            elif t == "cidades":
                ls = "".join('<a href="' + href(site["base"] + "/" + c["slug"]) + '">' + ic("maps-pin") + e(c["nome"]) + '</a>' for c in site["cidades"])
                body += '<section><div class="w"><div class="hd">' + eyebrow(t) + '<h2>' + e(blk["h"]) + '</h2></div><div class="cl">' + ls + '</div></div></section>'
            elif t == "faq":
                its = ""
                HLR = re.compile(r"(R\$ ?[\d.,]+(?:/mês)?|\b\d+x de R\$ ?[\d.,]+|5% a menos|[Ss]em contrato|[Ss]em multa|[Pp]agamento único|[Ss]em mensalidade|no Google e no Instagram|Google e no Maps|WhatsApp|inteligência artificial|na hora|em pagamento único|o dinheiro do anúncio|noindex|domínio \.com\.br|hospedagem|1 ano|desde 2016|Google Maps|Google)")
                def hl(s):
                    out, last = "", 0
                    for m in HLR.finditer(s):
                        out += e(s[last:m.start()]) + '<strong class="hl">' + e(m.group(0)) + '</strong>'; last = m.end()
                    return out + e(s[last:])
                for k, x in enumerate(blk["itens"]):
                    q, a = tok(x["q"]), tok(x["a"])
                    faqs.append((q, a))
                    its += '<details' + (' open' if k == 0 else '') + '><summary><span>' + e(q) + '</span><i class="pm" aria-hidden="true"></i></summary><div class="fa"><p>' + hl(a) + '</p></div></details>'
                body += '<section id="perguntas" class="fqs"><div class="w fqg"><figure class="photo-frame faq-photo"><img src="' + asset("foto-faq.webp") + '" alt="Matheus Rangel com notebook, em ambiente com luz azul e verde" width="700" height="982" loading="lazy"></figure><div><span class="tag">' + ic(site["icone"]) + 'Perguntas</span><h2>' + e(blk.get("h", "Perguntas frequentes")) + '</h2><div class="fq">' + its + '</div></div></div></section>'
            elif t == "texto":
                ps = "".join("<p>" + e(tok(x)) + "</p>" for x in blk.get("ps", []))
                ls = ('<ul class="ul">' + "".join("<li>" + e(x) + "</li>" for x in blk["lista"]) + "</ul>") if blk.get("lista") else ""
                ext = ('<p><a href="' + e(blk["link"]["url"]) + '" rel="noopener">' + e(blk["link"]["texto"]) + '</a></p>') if blk.get("link") else ""
                body += '<section><div class="w tx"><h2>' + e(blk["h"]) + '</h2>' + ps + ls + ext + '</div></section>'
            elif t == "cta":
                ctad = blk
            else:
                raise SystemExit("bloco desconhecido " + t)
        if not any(x["t"] == "hero" for x in p["blocos"]):
            body = '<section class="hero" style="padding:44px 0"><div class="w"><h1>' + e(p["h1"]) + '</h1></div></section>' + body
        navl = [("Como funciona", href("") + "#como"), ("Preço", href("") + "#preco"), ("Avaliações", href("") + "#avaliacoes"), ("Perguntas", href("") + "#perguntas")]
        for n in site.get("menu", []):
            navl.append((n["n"], href(n["rel"])))
        navl.append(("Sobre", href("sobre")))
        nav = "".join('<a href="' + u + '">' + e(n) + '</a>' for n, u in navl)
        wimg24 = '<img src="' + asset("whatsapp.webp") + '" alt="" width="24" height="24">'
        LOGOI = ('<i class="lg"><img src="' + up + 'assets/logo-agencia.webp" alt="" width="42" height="42"></i>') if site["slug"] == "agencia-limeira" else ('<i>' + ic(site["icone"]) + '</i>')
        top = '<header class="top"><div class="w"><a class="logo" href="' + href("") + '" aria-label="' + e(site["marca"]) + ' - página inicial">' + LOGOI + '<span><b>' + e(site["marca"]) + '</b><small>Limeira, SP</small></span></a><nav class="nav" aria-label="Menu">' + nav + '</nav><div class="r"><a class="btn cta" href="' + ANCHOR + '">' + wimg24 + 'WhatsApp</a><details class="mn"><summary>Menu</summary><div>' + nav + '</div></details></div></div></header>'
        def socimg(n, alt): return '<img src="' + asset(n + ".webp") + '" alt="' + alt + '" width="54" height="54" loading="lazy">'
        soc = ('<div class="soc"><a href="' + EMP["instagram"] + '" target="_blank" rel="noopener me" aria-label="Instagram">' + socimg("instagram", "Instagram") + '</a><a href="' + EMP["linkedin"] + '" target="_blank" rel="noopener me" aria-label="LinkedIn">' + socimg("linkedin", "LinkedIn") + '</a><a href="' + wa() + '" rel="noopener" aria-label="WhatsApp">' + socimg("whatsapp", "WhatsApp") + '</a></div>')
        links = "".join('<a href="' + u + '">' + e(n) + '</a>' for n, u in navl)
        def wam(t):
            kk = {"gestão de tráfego pago": "trafego_gestao", "cadastro da empresa no google": "cadastro_google", "criação de site de vendas": "site_vendas"}.get(t)
            if kk: return wa("", kk)
            return "https://wa.me/" + EMP["whatsapp_e164"] + "?text=" + _q("Olá! Vim pelo site e quero saber sobre " + t + ".")
        SERV = [("Gestão de tráfego pago", "trafego-limeira"), ("Cadastro da empresa no Google", "cadastro-google"), ("Gestão de redes sociais", ""), ("Criação de site de vendas", "sites-vendas"), ("Aplicativos e sistemas", ""), ("Atendimento automático no WhatsApp com IA", "automacao-whatsapp")]
        serv_html = "".join(('<a href="' + href("") + '">' + e(n) + '</a>') if s == site["slug"] else ('<a href="' + wam(n.lower()) + '" rel="noopener">' + e(n) + '</a>') for n, s in SERV)
        pgs = [pp for pp in site["paginas"] if pp["rel"] not in ("", "sobre", "perguntas-frequentes", "privacidade", "termos") and not (site["cidades"] and pp["rel"].startswith(site["base"] + "/"))]
        grp1 = [(site["servico"][0].upper() + site["servico"][1:] if not pgs else pgs[0]["h1"], href(pgs[0]["rel"]) if pgs else href(""))]
        grp1 = [(n, u) for n, u in navl[:3]] + [(pp["h1"].split(":")[0], href(pp["rel"])) for pp in pgs] + [("Perguntas frequentes", href("perguntas-frequentes")), ("Quem somos", href("sobre"))]
        g1 = "".join('<a href="' + u + '">' + e(n) + '</a>' for n, u in grp1)
        if site["cidades"]:
            g2h = "Atendemos em"; g2 = "".join('<a href="' + href(site["base"] + "/" + c["slug"]) + '">' + e(c["nome"]) + '</a>' for c in site["cidades"])
        else:
            g2h = "Atendemos Limeira e região"; g2 = "".join('<span>' + e(c) + '</span>' for c in ["Limeira", "Iracemápolis", "Cordeirópolis", "Cosmópolis", "Santa Bárbara d'Oeste", "Americana", "Piracicaba", "Rio Claro", "Araras", "Campinas"])
        EXTRA = {"trafego-limeira": "A verba dos anúncios é paga direto às plataformas.", "agencia-limeira": "A verba dos anúncios é paga direto às plataformas.", "cadastro-google": "A aprovação do perfil segue as regras do Google.", "sites-vendas": "Hospedagem e domínio .com.br incluídos no primeiro ano.", "automacao-whatsapp": "O assistente usa inteligência artificial e passa a conversa para uma pessoa quando for preciso."}
        disc = "Resultados variam conforme o negócio, a oferta e o atendimento. Não há garantia de posição no Google nem de vendas. " + EXTRA.get(site["slug"], "") + " Ao chamar no WhatsApp, você concorda com a Política de Privacidade. Este site não é afiliado, patrocinado ou endossado pelo Google, pela Meta (Facebook e Instagram) ou pelo WhatsApp. Google, Facebook, Instagram e WhatsApp são marcas de seus respectivos donos."
        ig = EMP["instagram"].rstrip("/").split("/")[-1]
        foot = ('<footer><div class="w"><div class="f-top"><div class="f-b"><a class="logo" href="' + href("") + '" aria-label="' + e(site["marca"]) + ' - página inicial">' + LOGOI + '<span><b>' + e(site["marca"]) + '</b><small>Limeira, SP</small></span></a><p>' + e(site["rodape"]) + '</p>' + soc + '</div>'
                + '<div><b>Serviços</b>' + serv_html + '</div>'
                + '<div><b>Contato</b><a href="' + wa() + '" rel="noopener">' + e(EMP["telefone"]) + ' (WhatsApp)</a><a href="' + EMP["instagram"] + '" target="_blank" rel="noopener me">@' + e(ig) + '</a><a href="' + EMP["linkedin"] + '" target="_blank" rel="noopener me">LinkedIn</a></div></div>'
                + '<div class="f-g"><b>' + e(site["servico"][0].upper() + site["servico"][1:]) + '</b><div class="f-l">' + g1 + '</div></div>'
                + '<div class="f-g"><b>' + e(g2h) + '</b><div class="f-l">' + g2 + '</div></div>'
                + '<div class="f-end"><p>© ' + str(__import__("datetime").date.today().year) + ' <b>' + e(EMP["nome"] if "nome" in EMP else "Matheus Rangel") + '</b> · Todos os direitos reservados · CNPJ <b>' + e(EMP["cnpj"]) + '</b></p><p>Site desenvolvido por <a class="f-dev" href="https://wa.me/5519998701408?text=Ol%C3%A1%2C%20Matheus!%20Vi%20o%20site%20que%20voc%C3%AA%20desenvolveu%20e%20quero%20um%20site%20assim%20para%20a%20minha%20empresa.">Matheus Rangel</a></p><small>' + e(disc) + '</small><p class="f-leg"><a href="' + href("privacidade") + '">Política de privacidade</a> · <a href="' + href("termos") + '">Termos de uso</a></p></div></div></footer>')
        ctad = ctad or {"h": "Vamos conversar?", "x": "Conte o que você vende e para quem. A gente responde direto no WhatsApp."}
        ig2 = EMP["instagram"].rstrip("/").split("/")[-1]
        closing = ('<section class="fim"><div class="w"><div class="cta-box"><img class="p" src="' + asset("foto-cta.webp") + '" alt="Matheus Rangel em retrato no estúdio" width="720" height="720" loading="lazy"><div><span class="tag w">Conversa sem compromisso</span><h2>' + e(tok(ctad["h"])) + '</h2><p>' + e(tok(ctad["x"])) + '</p><a class="btn cta" href="' + wa(cidade) + '" rel="noopener"><img src="' + asset("whatsapp.webp") + '" alt="" width="26" height="26">Falar com o Matheus agora</a></div></div>'
            + '<div class="cc"><a class="cc-w" href="' + ANCHOR + '"><img class="wm" src="' + asset("whatsapp.webp") + '" alt="" width="200" height="200" loading="lazy"><img class="ico" src="' + asset("whatsapp.webp") + '" alt="" width="80" height="80" loading="lazy"><span class="tx2"><small>WhatsApp de atendimento</small><b>' + e(EMP["telefone"]) + '</b><em>Resposta direto, sem robô</em></span><span class="bt">Chamar agora →</span></a>'
            + '<a class="cc-i" href="' + EMP["instagram"] + '" target="_blank" rel="noopener me"><img class="wm" src="' + asset("instagram.webp") + '" alt="" width="200" height="200" loading="lazy"><img class="ico" src="' + asset("instagram.webp") + '" alt="" width="80" height="80" loading="lazy"><span class="tx2"><small>Siga no Instagram</small><b>@' + e(ig2) + '</b><em>Dicas de anúncios, Google e sites para vender mais</em></span><span class="bt">Seguir →</span></a></div></div></section>')
        body += closing
        fx = '<a class="wa-float js-wa" href="' + ANCHOR + '" aria-label="Falar no WhatsApp"><i class="wa-glow" aria-hidden="true"></i><i class="wa-sonar" aria-hidden="true"></i><i class="wa-sonar s2" aria-hidden="true"></i><i class="wa-sonar s3" aria-hidden="true"></i><img class="wa-img" src="' + asset("whatsapp.webp") + '" alt="" width="64" height="64"><span class="wa-badge" aria-hidden="true">1</span></a>'
        base_url = "https://" + site["dominio"]
        url = base_url + ("/" + rel + "/" if rel else "/")
        graph = [{"@type": "WebSite", "@id": base_url + "/#site", "url": base_url + "/", "name": site["marca"], "inLanguage": "pt-BR"}, {"@type": "ProfessionalService", "@id": base_url + "/#empresa", "name": EMP["razao_social"], "url": base_url + "/", "telephone": EMP["telefone"], "areaServed": site["areaServed"], "sameAs": EMP["sameAs"], "image": base_url + "/assets/foto.webp"}]
        sv = {"@type": "Service", "name": site["servico"] + (" em " + cidade if cidade else ""), "provider": {"@id": base_url + "/#empresa"}, "areaServed": [cidade] if cidade else site["areaServed"], "url": url}
        pk = site.get("preco_chave")
        if pk and PRECOS[pk].get("num"):
            sv["offers"] = {"@type": "Offer", "price": PRECOS[pk]["num"], "priceCurrency": "BRL", "url": url}
        graph.append(sv)
        if faqs:
            graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
        crumbs = [{"@type": "ListItem", "position": 1, "name": site["marca"], "item": base_url + "/"}]
        if rel:
            crumbs.append({"@type": "ListItem", "position": 2, "name": p["h1"] if len(p["h1"]) < 70 else p["title"], "item": url})
        graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"
        robots = "" if pub else '<meta name="robots" content="noindex,nofollow">'
        og = ('<meta property="og:title" content="' + e(p["title"]) + '"><meta property="og:description" content="' + e(p["desc"]) + '"><meta property="og:type" content="website"><meta property="og:url" content="' + url + '"><meta property="og:image" content="' + base_url + '/assets/og.jpg"><meta property="og:locale" content="pt_BR">')
        fonts = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="' + GFONT + '" rel="stylesheet">'
        theme = "<style>" + theme_css(T) + BASE_CSS + (GOOGLE_CSS if T.get("google") else (pal_css(T["pal"]) if T.get("pal") else "")) + "</style>"
        body = post_anim(body)
        js = ("<script>" + CALC_JS + "</script>") if usa_calc else ""
        js += "<script>" + ANIM_JS + "</script>"
        doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + e(p["title"]) + '</title><meta name="description" content="' + e(p["desc"]) + '">' + robots + '<link rel="canonical" href="' + url + '">' + og + '<meta name="theme-color" content="' + T["acc"] + '">' + (FAVLINKS if os.path.exists(ROOT + "/assets/favicon.ico") else '') + fonts + theme + ld + '</head><body class="cs-' + T["cards"] + '"><a class="skip" href="#main">Ir para o conteúdo</a>' + SYM + top + '<main id="main">' + body + '</main>' + foot + fx + js + '</body></html>')
        return doc, url

    out = ROOT + "/dist"
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    shutil.copytree(ROOT + "/assets", out + "/assets")
    if os.path.exists(out + "/assets/favicon.ico"): shutil.copy(out + "/assets/favicon.ico", out + "/favicon.ico")
    urls = []
    for p in site["paginas"]:
        doc, url = render(p)
        if re.search(r"\bTODO\b", doc):
            todos.append(p["rel"])
        d = (out + "/" + p["rel"]).rstrip("/")
        os.makedirs(d, exist_ok=True)
        open(d + "/index.html", "w", encoding="utf-8").write(doc)
        urls.append(url)
    if pub and (EMP["cnpj"] == "PREENCHER" or "PENDENTE" in site["dominio"] or todos):
        sys.exit("bloqueado: CNPJ, dominio ou TODO pendente")
    open(out + "/robots.txt", "w").write(("User-agent: *\nAllow: /\nSitemap: https://" + site["dominio"] + "/sitemap.xml\n") if pub else "User-agent: *\nDisallow: /\n")
    if pub:
        open(out + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join("<url><loc>" + u + "</loc></url>" for u in urls) + "</urlset>")
    print(site["slug"], len(urls), "paginas", "PUBLICADO" if pub else "previa noindex", "pendencias:", len(todos))

if __name__ == "__main__":
    make(json.load(open(ROOT + "/site.json", encoding="utf-8")))
