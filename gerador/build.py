#!/usr/bin/env python3
"""Gera o site estático da Clínica Oralmax (GitHub Pages)."""
import json
import os
import pathlib
import shutil
from urllib.parse import quote

OUT = pathlib.Path(__file__).resolve().parent.parent
DOMAIN = "https://oralmaxpiripiri.com.br"
PHONE_DISPLAY = "(86) 99455-6183"
PHONE_E164 = "5586994556183"
ADDRESS = "Av. Dr. Pádua Mendes, 101 – Centro, Piripiri – PI, 64260-000"
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=OralMax+Dentistas&query_place_id=ChIJxd5WqvYHkwcRQ5e49hXox8o"
MAPS_EMBED = "https://maps.google.com/maps?q=OralMax%20Dentistas%2C%20Av.%20Dr.%20P%C3%A1dua%20Mendes%2C%20101%2C%20Piripiri%20PI&z=16&output=embed"
REVIEW_URL = "https://search.google.com/local/writereview?placeid=ChIJxd5WqvYHkwcRQ5e49hXox8o"
INSTAGRAM = "https://www.instagram.com/oralmaxpiripiri/"
RT = "Dr. Valdeir Mendes Ribeiro Sousa – CRO-PI 3437"


def wa(text: str) -> str:
    return f"https://wa.me/{PHONE_E164}?text={quote(text)}"


# ------------------------------------------------------------------ tratamentos
TREATMENTS = [
    {
        "slug": "implante-dentario",
        "name": "Implante dentário",
        "icon": "🦷",
        "short": "Repõe um ou mais dentes perdidos com uma raiz de titânio e uma coroa fixa.",
        "title": "Implante dentário em Piripiri (PI)",
        "intro": "O implante dentário substitui a raiz de um dente perdido. Sobre ele é instalada uma coroa ou prótese fixa, que devolve a mastigação e a estética sem precisar desgastar os dentes vizinhos.",
        "for": [
            "Quem perdeu um ou mais dentes",
            "Quem usa ponte ou prótese removível e quer uma solução fixa",
            "Quem tem espaço sem dente que está fazendo os outros dentes se moverem",
        ],
        "steps": [
            ("Avaliação e exames", "Consulta clínica e exame de imagem (tomografia) para avaliar o osso e planejar a posição do implante."),
            ("Cirurgia do implante", "Instalação do implante com anestesia local. Em alguns casos é possível colocar um dente provisório no mesmo dia."),
            ("Cicatrização", "Período em que o osso se une ao implante. O tempo varia de caso para caso e é definido no planejamento."),
            ("Coroa definitiva", "Moldagem ou escaneamento e instalação da coroa definitiva sobre o implante."),
        ],
        "faq": [
            ("Dói colocar implante?", "O procedimento é feito com anestesia local. Depois pode haver desconforto e inchaço por alguns dias, controlados com as orientações e a medicação indicadas pelo dentista."),
            ("Quem tem pouco osso pode fazer?", "Em muitos casos sim, com enxerto ósseo antes ou junto do implante. Isso é avaliado nos exames."),
            ("Quanto tempo dura o tratamento?", "Depende da quantidade de implantes, da qualidade do osso e da necessidade de enxerto. O prazo é informado na avaliação."),
        ],
    },
    {
        "slug": "protese-protocolo",
        "name": "Prótese protocolo",
        "icon": "😁",
        "short": "Arcada inteira fixa sobre implantes, para quem perdeu todos os dentes ou usa dentadura.",
        "title": "Prótese protocolo sobre implantes em Piripiri (PI)",
        "intro": "A prótese protocolo é uma arcada completa fixada sobre implantes (normalmente de 4 a 6). Ela não sai da boca para limpar e substitui a dentadura convencional com mais firmeza para mastigar e falar.",
        "for": [
            "Quem perdeu todos os dentes de uma arcada",
            "Quem usa dentadura e sente que ela solta ou machuca",
            "Quem tem dentes muito comprometidos e precisa substituir a arcada",
        ],
        "steps": [
            ("Avaliação e tomografia", "Planejamento da quantidade e da posição dos implantes de acordo com o osso disponível."),
            ("Cirurgia dos implantes", "Instalação dos implantes. Quando o caso permite, a prótese provisória fixa é instalada logo nos primeiros dias."),
            ("Prótese definitiva", "Após a cicatrização, a prótese definitiva é confeccionada (em resina acrílica ou zircônia) e parafusada sobre os implantes."),
            ("Manutenção", "Consultas periódicas para limpeza, conferência dos parafusos e da mordida."),
        ],
        "faq": [
            ("Protocolo é a mesma coisa que dentadura?", "Não. A dentadura fica apoiada na gengiva e é removível. O protocolo fica preso aos implantes e só é removido pelo dentista nas manutenções."),
            ("Qual a diferença entre acrílico e zircônia?", "São materiais diferentes para a prótese definitiva, com diferenças de resistência, estética e custo. A indicação é feita na avaliação."),
            ("Precisa de manutenção?", "Sim. As consultas de manutenção são importantes para a saúde da gengiva ao redor dos implantes e para a durabilidade da prótese."),
        ],
    },
    {
        "slug": "proteses-dentarias",
        "name": "Próteses dentárias",
        "icon": "🦷",
        "short": "Coroas, pontes, próteses parciais e totais para recuperar dentes desgastados ou perdidos.",
        "title": "Próteses dentárias em Piripiri (PI)",
        "intro": "As próteses dentárias recuperam dentes muito desgastados, quebrados ou ausentes. Podem ser fixas (coroas e pontes) ou removíveis (prótese parcial e prótese total).",
        "for": [
            "Dentes muito destruídos ou com tratamento de canal",
            "Falta de um ou mais dentes",
            "Troca de próteses antigas que soltam ou machucam",
        ],
        "steps": [
            ("Avaliação", "Exame clínico e, se necessário, radiografias para definir o tipo de prótese."),
            ("Preparo e moldagem", "Preparo dos dentes ou da boca e moldagem ou escaneamento digital."),
            ("Provas", "Prova da prótese para ajustar cor, formato e mordida."),
            ("Instalação", "Cimentação ou entrega da prótese, com orientações de uso e higiene."),
        ],
        "faq": [
            ("Qual prótese é a mais indicada para mim?", "Depende de quantos dentes faltam, da condição dos dentes que ficaram e da gengiva. Isso é definido na avaliação."),
            ("Prótese removível precisa ser trocada?", "Com o tempo a gengiva e o osso mudam e a prótese pode precisar de ajuste ou troca. As revisões periódicas ajudam a identificar isso."),
        ],
    },
    {
        "slug": "ortodontia-aparelho-e-alinhadores",
        "name": "Ortodontia: aparelho e alinhadores",
        "icon": "🙂",
        "short": "Correção da posição dos dentes e da mordida com aparelho fixo ou alinhadores transparentes.",
        "title": "Aparelho ortodôntico e alinhadores em Piripiri (PI)",
        "intro": "A ortodontia corrige dentes tortos, espaçados ou apinhados e problemas de mordida. O tratamento pode ser feito com aparelho fixo ou com alinhadores transparentes, conforme o caso.",
        "for": [
            "Dentes tortos, encavalados ou com espaços",
            "Mordida cruzada, aberta ou profunda",
            "Quem quer alinhar os dentes de forma mais discreta (alinhadores)",
        ],
        "steps": [
            ("Avaliação e documentação", "Fotos, radiografias e modelos (ou escaneamento) para o diagnóstico."),
            ("Planejamento", "Definição do tipo de aparelho e da sequência do tratamento."),
            ("Instalação", "Colagem do aparelho fixo ou entrega dos primeiros alinhadores."),
            ("Manutenções", "Consultas periódicas de acompanhamento até a contenção final."),
        ],
        "faq": [
            ("Adulto pode usar aparelho?", "Sim. A ortodontia pode ser feita em qualquer idade, desde que dentes e gengiva estejam saudáveis."),
            ("Alinhador serve para todos os casos?", "Muitos casos podem ser tratados com alinhadores, mas alguns têm melhor resultado com aparelho fixo. A indicação é feita na avaliação."),
            ("Quanto tempo dura?", "Varia conforme a complexidade do caso. O tempo estimado é informado no planejamento."),
        ],
    },
    {
        "slug": "tratamento-de-canal",
        "name": "Tratamento de canal",
        "icon": "🩺",
        "short": "Trata a polpa do dente inflamada ou infeccionada e evita a extração.",
        "title": "Tratamento de canal em Piripiri (PI)",
        "intro": "O tratamento de canal (endodontia) remove a polpa inflamada ou infeccionada de dentro do dente, limpa e sela os canais. Assim o dente pode ser mantido em vez de extraído.",
        "for": [
            "Dor forte ou latejante, principalmente à noite",
            "Sensibilidade prolongada ao quente ou ao frio",
            "Dente escurecido, inchaço ou abscesso na gengiva",
        ],
        "steps": [
            ("Diagnóstico", "Exame clínico e radiografia para confirmar a necessidade do canal."),
            ("Limpeza dos canais", "Com anestesia local, os canais são limpos e modelados."),
            ("Obturação", "Os canais são preenchidos e selados."),
            ("Restauração final", "O dente recebe restauração ou coroa para voltar a mastigar com segurança."),
        ],
        "faq": [
            ("Tratamento de canal dói?", "É feito com anestesia local. Depois pode haver sensibilidade por alguns dias."),
            ("Depois do canal o dente precisa de coroa?", "Muitas vezes sim, principalmente em dentes de trás ou muito destruídos. Isso é avaliado após o tratamento."),
        ],
    },
    {
        "slug": "clareamento-dental",
        "name": "Clareamento dental",
        "icon": "✨",
        "short": "Clareamento supervisionado pelo dentista, no consultório ou em casa com moldeira.",
        "title": "Clareamento dental em Piripiri (PI)",
        "intro": "O clareamento dental deixa os dentes naturais mais claros com géis próprios, aplicados no consultório ou em casa com moldeira personalizada, sempre com acompanhamento do dentista.",
        "for": [
            "Dentes amarelados ou escurecidos com o tempo",
            "Manchas de café, chá, vinho ou cigarro",
            "Quem vai fazer facetas ou lentes e quer acertar a cor antes",
        ],
        "steps": [
            ("Avaliação", "Verificação de cáries, restaurações e sensibilidade antes de clarear."),
            ("Escolha da técnica", "Clareamento de consultório, caseiro com moldeira ou a combinação dos dois."),
            ("Aplicações", "Sessões ou uso em casa conforme as orientações do dentista."),
            ("Acompanhamento", "Controle da sensibilidade e orientações para manter a cor."),
        ],
        "faq": [
            ("Clareamento estraga o dente?", "Quando indicado e acompanhado pelo dentista, o clareamento é um procedimento seguro. Pode causar sensibilidade temporária."),
            ("Restaurações e próteses clareiam?", "Não. Elas mantêm a cor original e podem precisar de troca depois do clareamento."),
        ],
    },
    {
        "slug": "lentes-de-contato-e-facetas",
        "name": "Lentes de contato e facetas",
        "icon": "💎",
        "short": "Lentes de porcelana e facetas em resina para mudar cor, forma e tamanho dos dentes.",
        "title": "Lentes de contato dental e facetas em resina em Piripiri (PI)",
        "intro": "Lentes de contato dental e facetas são lâminas coladas na frente dos dentes para corrigir cor, formato, tamanho e pequenos espaços. Podem ser de cerâmica (porcelana) ou de resina composta.",
        "for": [
            "Dentes com formato ou tamanho que incomodam",
            "Manchas que não saem com clareamento",
            "Pequenos espaços entre os dentes ou dentes desgastados",
        ],
        "steps": [
            ("Avaliação e planejamento do sorriso", "Fotos e análise do sorriso para definir formato, cor e quantidade de dentes."),
            ("Ensaio", "Quando indicado, simulação do resultado antes do tratamento definitivo."),
            ("Preparo e confecção", "Preparo mínimo dos dentes (quando necessário) e confecção das lentes ou facetas."),
            ("Cimentação e ajustes", "Colagem das peças e ajustes finais da mordida."),
        ],
        "faq": [
            ("Qual a diferença entre lente de porcelana e faceta de resina?", "São materiais diferentes, com diferenças de durabilidade, brilho, manutenção e custo. A indicação é feita na avaliação."),
            ("Precisa desgastar o dente?", "Depende do caso. Em muitos casos o desgaste é mínimo ou não é necessário."),
        ],
    },
    {
        "slug": "limpeza-restauracao-e-extracao",
        "name": "Limpeza, restauração e extração",
        "icon": "🪥",
        "short": "Prevenção e tratamentos do dia a dia: limpeza (profilaxia), restaurações e extrações.",
        "title": "Limpeza, restauração e extração dentária em Piripiri (PI)",
        "intro": "Os cuidados básicos mantêm a boca saudável e evitam tratamentos maiores: limpeza profissional (profilaxia e remoção de tártaro), restaurações de cáries em resina e extrações quando o dente não pode ser mantido.",
        "for": [
            "Revisão e limpeza periódicas",
            "Cáries, dentes quebrados ou restaurações antigas",
            "Dentes do siso ou dentes sem possibilidade de tratamento",
        ],
        "steps": [
            ("Consulta e exame", "Avaliação de dentes e gengiva e, se necessário, radiografias."),
            ("Limpeza profissional", "Remoção de placa e tártaro e polimento."),
            ("Restaurações", "Tratamento das cáries com resina na cor do dente."),
            ("Extrações", "Quando indicadas, feitas com anestesia local e orientações de pós-operatório."),
        ],
        "faq": [
            ("De quanto em quanto tempo devo fazer limpeza?", "Em geral a cada 6 meses, mas o intervalo pode ser menor dependendo da saúde da gengiva."),
            ("Toda extração de siso é necessária?", "Não. A indicação depende da posição do dente e de problemas que ele esteja causando."),
        ],
    },
    {
        "slug": "toxina-botulinica",
        "name": "Toxina botulínica",
        "icon": "💉",
        "short": "Aplicação de toxina botulínica com finalidade terapêutica e estética na face.",
        "title": "Aplicação de toxina botulínica em Piripiri (PI)",
        "intro": "A toxina botulínica pode ser usada pelo cirurgião-dentista com finalidade terapêutica (como no bruxismo e no apertamento dos dentes) e estética na região da face, após avaliação.",
        "for": [
            "Bruxismo e apertamento dos dentes",
            "Sorriso gengival",
            "Linhas de expressão do terço superior da face",
        ],
        "steps": [
            ("Avaliação", "Conversa sobre a queixa, histórico de saúde e indicação do procedimento."),
            ("Planejamento", "Definição dos pontos de aplicação e da dose."),
            ("Aplicação", "Procedimento rápido, no consultório."),
            ("Retorno", "Reavaliação para conferir o resultado."),
        ],
        "faq": [
            ("Quanto tempo dura o efeito?", "O efeito é temporário e costuma durar alguns meses, variando de pessoa para pessoa."),
            ("Dentista pode aplicar toxina botulínica?", "Sim. O uso da toxina botulínica pelo cirurgião-dentista é regulamentado pelo Conselho Federal de Odontologia."),
        ],
    },
]

# ------------------------------------------------------------------ layout

CSS = r"""
:root{--azul:#0f6fb4;--azul-2:#1a9fd4;--azul-escuro:#0b3d66;--texto:#1c2833;--suave:#5b6b7a;--fundo:#f4f8fb;--borda:#dde7ef;--verde:#1fa855;--raio:16px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Outfit",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--texto);background:#fff;line-height:1.6;font-size:17px}
img{max-width:100%;display:block}a{color:var(--azul)}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header.topo{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.95);backdrop-filter:blur(8px);border-bottom:1px solid var(--borda)}
header.topo .wrap{display:flex;align-items:center;justify-content:space-between;height:68px;gap:16px}
.logo img{height:34px;width:auto}
nav.menu{display:flex;gap:22px;align-items:center}
nav.menu a{color:var(--texto);text-decoration:none;font-weight:500;font-size:15px}
nav.menu a:hover{color:var(--azul)}
nav.menu a.btn-whats,nav.menu a.btn-whats:hover{color:#fff}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;border-radius:999px;padding:13px 24px;font-weight:600;text-decoration:none;font-size:16px;border:0;cursor:pointer;transition:transform .15s,box-shadow .15s}
.btn:hover{transform:translateY(-1px);box-shadow:0 6px 18px rgba(15,111,180,.18)}
.btn-whats{background:var(--verde);color:#fff}
.btn-claro{background:#fff;color:var(--azul-escuro)}
.btn-borda{background:transparent;color:var(--azul);border:1.5px solid var(--azul)}
.btn-pq{padding:9px 16px;font-size:14px}
.hero{background:linear-gradient(135deg,var(--azul-escuro) 0%,var(--azul) 55%,var(--azul-2) 100%);color:#fff;padding:72px 0 80px;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;right:-120px;top:-120px;width:420px;height:420px;border-radius:50%;background:rgba(255,255,255,.06)}
.hero .wrap{position:relative;z-index:1}
.hero h1{font-size:clamp(30px,5vw,50px);line-height:1.12;margin:0 0 16px;max-width:760px}
.hero p.lead{font-size:clamp(17px,2.2vw,20px);max-width:640px;opacity:.95;margin:0 0 28px}
.hero .acoes{display:flex;flex-wrap:wrap;gap:12px}
.hero .selos{display:flex;flex-wrap:wrap;gap:18px;margin-top:34px;font-size:15px;opacity:.95}
.hero .selos span{display:flex;align-items:center;gap:8px}
.migalha{font-size:14px;margin-bottom:14px;opacity:.85}.migalha a{color:#fff}
section{padding:64px 0}
section.cinza{background:var(--fundo)}
h2{font-size:clamp(26px,3.4vw,36px);line-height:1.2;margin:0 0 10px;color:var(--azul-escuro)}
.sub{color:var(--suave);margin:0 0 34px;max-width:680px}
.grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px}
.card{background:#fff;border:1px solid var(--borda);border-radius:var(--raio);padding:22px;text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:8px;transition:border-color .15s,transform .15s}
a.card:hover{border-color:var(--azul-2);transform:translateY(-2px)}
.card .ico{font-size:28px}
.card h3{margin:0;font-size:19px;color:var(--azul-escuro)}
.card p{margin:0;color:var(--suave);font-size:15px}
.card .mais{margin-top:auto;color:var(--azul);font-weight:600;font-size:15px}
.dois{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:start}
.lista{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.lista li{padding-left:30px;position:relative}
.lista li:before{content:"✓";position:absolute;left:0;top:0;color:var(--verde);font-weight:700}
.passos{counter-reset:p;display:grid;gap:14px;margin:0;padding:0;list-style:none}
.passos li{background:#fff;border:1px solid var(--borda);border-radius:var(--raio);padding:18px 18px 18px 64px;position:relative}
.passos li:before{counter-increment:p;content:counter(p);position:absolute;left:18px;top:18px;width:32px;height:32px;border-radius:50%;background:var(--azul);color:#fff;display:grid;place-items:center;font-weight:700}
.passos strong{display:block;color:var(--azul-escuro)}
details{background:#fff;border:1px solid var(--borda);border-radius:12px;padding:16px 18px;margin-bottom:10px}
details summary{cursor:pointer;font-weight:600;color:var(--azul-escuro)}
details p{margin:10px 0 0;color:var(--suave)}
.equipe{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px}
.pessoa{background:#fff;border:1px solid var(--borda);border-radius:var(--raio);padding:24px;display:flex;gap:16px;align-items:center}
.avatar{width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,var(--azul),var(--azul-2));color:#fff;display:grid;place-items:center;font-weight:700;font-size:22px;flex:0 0 auto}
.pessoa h3{margin:0;font-size:18px;color:var(--azul-escuro)}.pessoa p{margin:2px 0 0;color:var(--suave);font-size:15px}
.info{display:grid;gap:16px}
.info div{display:flex;gap:12px}.info b{display:block;color:var(--azul-escuro)}
.mapa{border:0;width:100%;height:360px;border-radius:var(--raio)}
.cta{background:linear-gradient(135deg,var(--azul-escuro),var(--azul));color:#fff;border-radius:24px;padding:42px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px}
.cta h2{color:#fff;margin:0}.cta p{margin:6px 0 0;opacity:.9}
footer{background:var(--azul-escuro);color:#c9d8e6;padding:44px 0 90px;font-size:15px}
footer .cols{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:28px}
footer a{color:#fff}footer h4{color:#fff;margin:0 0 10px;font-size:16px}
footer .rt{margin-top:28px;padding-top:18px;border-top:1px solid rgba(255,255,255,.15);font-size:14px}
.flutuante{position:fixed;right:18px;bottom:18px;z-index:30;box-shadow:0 8px 24px rgba(0,0,0,.2)}
.estrelas{color:#f5b301;letter-spacing:2px}
@media (max-width:860px){nav.menu a:not(.btn){display:none}.dois{grid-template-columns:1fr}footer .cols{grid-template-columns:1fr}.cta{padding:28px}section{padding:48px 0}}
"""

WA_ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9s-.5-.1-.7.1-.8.9-.9 1.1-.3.2-.6.1a7.9 7.9 0 0 1-2.3-1.4 8.8 8.8 0 0 1-1.6-2c-.2-.3 0-.4.1-.6l.4-.5.3-.5a.6.6 0 0 0 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1.1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.5 13.5 0 0 0 5.2 4.6c.7.3 1.3.5 1.7.6a4.2 4.2 0 0 0 1.9.1 3.2 3.2 0 0 0 2.1-1.5 2.6 2.6 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.8 17.8L.1 24l6.4-1.7A11.8 11.8 0 0 0 12 23.7 11.8 11.8 0 0 0 20.4 3.6z"/></svg>'


# Google Ads: tag do Google + conversão "Clique no WhatsApp (site)" em todo link wa.me
ADS_ID = "AW-879347338"
ADS_WHATSAPP_SEND_TO = "AW-879347338/qQsXCN74-M8dEIqNp6MD"
ADS_TAG = f"""<script async src="https://www.googletagmanager.com/gtag/js?id={ADS_ID}"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('js',new Date());gtag('config','{ADS_ID}');
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href*="wa.me/"]');if(a){{gtag('event','conversion',{{'send_to':'{ADS_WHATSAPP_SEND_TO}','value':1.0,'currency':'BRL'}});}}}},true);
</script>"""


def head(title: str, desc: str, path: str, extra: str = "") -> str:
    url = DOMAIN + path
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/img/icone-512.png">
<meta name="theme-color" content="#0f6fb4">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/estilo.css">
{extra}
{ADS_TAG}
</head>
<body>
<header class="topo"><div class="wrap">
  <a class="logo" href="/" aria-label="Clínica Oralmax – início"><img src="/img/logo-azul.png" alt="Oralmax odontologia" width="148" height="34"></a>
  <nav class="menu">
    <a href="/#tratamentos">Tratamentos</a>
    <a href="/#equipe">Equipe</a>
    <a href="/#localizacao">Como chegar</a>
    <a class="btn btn-whats btn-pq" href="{wa('Olá! Gostaria de agendar uma avaliação na Clínica Oralmax.')}" target="_blank" rel="noopener">{WA_ICON} Agendar</a>
  </nav>
</div></header>
"""


def footer() -> str:
    links = "".join(f'<li><a href="/tratamentos/{t["slug"]}/">{t["name"]}</a></li>' for t in TREATMENTS)
    return f"""
<footer><div class="wrap">
  <div class="cols">
    <div>
      <img src="/img/logo-branca.png" alt="Oralmax odontologia" width="160" height="37" style="height:37px;width:auto;margin-bottom:14px">
      <p>Clínica odontológica no Centro de Piripiri (PI).</p>
      <p>{ADDRESS}<br>WhatsApp: <a href="{wa('Olá! Vim pelo site da Oralmax.')}" target="_blank" rel="noopener">{PHONE_DISPLAY}</a></p>
      <p><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @oralmaxpiripiri</a> · <a href="{MAPS_URL}" target="_blank" rel="noopener">Google Maps</a></p>
    </div>
    <div><h4>Tratamentos</h4><ul style="list-style:none;padding:0;margin:0;display:grid;gap:6px">{links}</ul></div>
    <div><h4>Horário</h4><p>Segunda a sexta: 8h30 às 19h<br>Sábado: 9h às 12h<br>Domingo: fechado</p>
      <p><a href="{REVIEW_URL}" target="_blank" rel="noopener">⭐ Avalie a clínica no Google</a></p></div>
  </div>
  <div class="rt">Oralmax Odontologia · Responsável técnico: {RT}. As informações deste site são educativas e não substituem a avaliação presencial. A indicação de cada tratamento depende de consulta com o cirurgião-dentista.<br>Este site usa a tag do Google Ads (cookies) apenas para medir visitas e contatos pelo WhatsApp vindos de anúncios; nenhum dado de saúde é enviado.</div>
</div></footer>
<a class="btn btn-whats flutuante" href="{wa('Olá! Vim pelo site da Oralmax e gostaria de agendar uma avaliação.')}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">{WA_ICON} WhatsApp</a>
</body>
</html>
"""


def local_business_ld() -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "Dentist",
        "name": "Oralmax Odontologia",
        "alternateName": "OralMax Dentistas",
        "url": DOMAIN + "/",
        "logo": DOMAIN + "/img/icone-512.png",
        "image": DOMAIN + "/img/icone-512.png",
        "telephone": "+55 86 99455-6183",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Av. Dr. Pádua Mendes, 101",
            "addressLocality": "Piripiri",
            "addressRegion": "PI",
            "postalCode": "64260-000",
            "addressCountry": "BR",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": -4.2686127, "longitude": -41.7770264},
        "hasMap": MAPS_URL,
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:30", "closes": "19:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "12:00"},
        ],
        "sameAs": [INSTAGRAM],
        "areaServed": ["Piripiri", "Pedro II", "Capitão de Campos", "Brasileira", "Domingos Mourão", "Piracuruca", "Cocal de Telha"],
        "availableService": [{"@type": "MedicalProcedure", "name": t["name"], "url": f"{DOMAIN}/tratamentos/{t['slug']}/"} for t in TREATMENTS],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def home() -> str:
    cards = "".join(
        f'<a class="card" href="/tratamentos/{t["slug"]}/"><span class="ico">{t["icon"]}</span><h3>{t["name"]}</h3><p>{t["short"]}</p><span class="mais">Saiba mais →</span></a>'
        for t in TREATMENTS
    )
    return head(
        "Dentista em Piripiri (PI) | Clínica Oralmax Odontologia",
        "Clínica odontológica no Centro de Piripiri (PI): implantes, prótese protocolo, ortodontia, canal, clareamento, lentes e facetas. Agende sua avaliação pelo WhatsApp.",
        "/",
        local_business_ld(),
    ) + f"""
<main>
<section class="hero"><div class="wrap">
  <h1>Clínica odontológica no Centro de Piripiri</h1>
  <p class="lead">Implantes, prótese protocolo, ortodontia, tratamento de canal, clareamento, lentes e facetas, com avaliação e planejamento explicados antes de começar.</p>
  <div class="acoes">
    <a class="btn btn-whats" href="{wa('Olá! Gostaria de agendar uma avaliação na Clínica Oralmax.')}" target="_blank" rel="noopener">{WA_ICON} Agendar avaliação</a>
    <a class="btn btn-claro" href="#localizacao">Como chegar</a>
  </div>
  <div class="selos">
    <span><span class="estrelas">★★★★★</span> 5,0 no Google</span>
    <span>📍 Av. Dr. Pádua Mendes, 101 – Centro</span>
    <span>🕒 Seg a sex 8h30–19h · Sáb 9h–12h</span>
  </div>
</div></section>

<section id="tratamentos"><div class="wrap">
  <h2>Tratamentos</h2>
  <p class="sub">Cada tratamento começa com avaliação. Explicamos o que você precisa, as opções e o orçamento antes de iniciar.</p>
  <div class="grade">{cards}</div>
</div></section>

<section class="cinza"><div class="wrap dois">
  <div>
    <h2>Como funciona o atendimento</h2>
    <p class="sub">Do primeiro contato ao acompanhamento depois do tratamento.</p>
    <ol class="passos">
      <li><strong>Agendamento pelo WhatsApp</strong>Escolha o melhor dia e horário com a recepção.</li>
      <li><strong>Avaliação</strong>Consulta para entender sua queixa, examinar e, se preciso, pedir exames de imagem.</li>
      <li><strong>Plano de tratamento</strong>Você recebe as opções, as etapas, os prazos e o orçamento por escrito.</li>
      <li><strong>Tratamento e acompanhamento</strong>Orientações de cuidados, retornos e manutenções quando indicados.</li>
    </ol>
  </div>
  <div>
    <h2>Por que a Oralmax</h2>
    <ul class="lista" style="margin-top:20px">
      <li>No Centro de Piripiri, de fácil acesso</li>
      <li>Atendimento de segunda a sábado</li>
      <li>Planejamento com exames de imagem quando o caso pede</li>
      <li>Laboratório de prótese próprio</li>
      <li>Orçamento explicado antes de começar</li>
      <li>Acessibilidade para cadeirantes</li>
    </ul>
  </div>
</div></section>

<section id="equipe"><div class="wrap">
  <h2>Equipe</h2>
  <p class="sub">Cirurgiões-dentistas registrados no Conselho Regional de Odontologia do Piauí.</p>
  <div class="equipe">
    <div class="pessoa"><div class="avatar">VM</div><div><h3>Dr. Valdeir Mendes</h3><p>Cirurgião-dentista · CRO-PI 3437<br>Responsável técnico</p></div></div>
    <div class="pessoa"><div class="avatar">AT</div><div><h3>Dra. Amanda Tafysa</h3><p>Cirurgiã-dentista · CRO-PI 3871</p></div></div>
  </div>
</div></section>

<section id="localizacao" class="cinza"><div class="wrap dois">
  <div>
    <h2>Como chegar</h2>
    <p class="sub">Atendemos pacientes de Piripiri e região: Pedro II, Capitão de Campos, Brasileira, Domingos Mourão, Piracuruca e Cocal de Telha.</p>
    <div class="info">
      <div><span>📍</span><span><b>Endereço</b>{ADDRESS}</span></div>
      <div><span>🕒</span><span><b>Horário</b>Segunda a sexta, 8h30 às 19h · Sábado, 9h às 12h</span></div>
      <div><span>💬</span><span><b>WhatsApp</b><a href="{wa('Olá! Gostaria de agendar uma avaliação na Clínica Oralmax.')}" target="_blank" rel="noopener">{PHONE_DISPLAY}</a></span></div>
    </div>
    <p style="margin-top:22px;display:flex;flex-wrap:wrap;gap:10px">
      <a class="btn btn-borda" href="{MAPS_URL}" target="_blank" rel="noopener">Abrir no Google Maps</a>
      <a class="btn btn-borda" href="{REVIEW_URL}" target="_blank" rel="noopener">⭐ Avaliar no Google</a>
    </p>
  </div>
  <iframe class="mapa" src="{MAPS_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mapa da Clínica Oralmax em Piripiri"></iframe>
</div></section>

<section><div class="wrap">
  <div class="cta">
    <div><h2>Agende sua avaliação</h2><p>Fale com a recepção pelo WhatsApp e escolha o melhor horário.</p></div>
    <a class="btn btn-whats" href="{wa('Olá! Gostaria de agendar uma avaliação na Clínica Oralmax.')}" target="_blank" rel="noopener">{WA_ICON} Chamar no WhatsApp</a>
  </div>
</div></section>
</main>
""" + footer()


def treatment_page(t: dict) -> str:
    path = f"/tratamentos/{t['slug']}/"
    msg = f"Olá! Gostaria de agendar uma avaliação para {t['name'].lower()} na Clínica Oralmax."
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    steps_html = "".join(f"<li><strong>{s}</strong>{d}</li>" for s, d in t["steps"])
    for_html = "".join(f"<li>{x}</li>" for x in t["for"])
    others = "".join(
        f'<a class="card" href="/tratamentos/{o["slug"]}/"><span class="ico">{o["icon"]}</span><h3>{o["name"]}</h3><p>{o["short"]}</p></a>'
        for o in TREATMENTS if o["slug"] != t["slug"]
    )
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "MedicalWebPage", "name": t["title"], "url": DOMAIN + path, "about": {"@type": "MedicalProcedure", "name": t["name"]},
             "provider": {"@type": "Dentist", "name": "Oralmax Odontologia", "url": DOMAIN + "/"}},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMAIN + "/"},
                {"@type": "ListItem", "position": 2, "name": t["name"], "item": DOMAIN + path},
            ]},
        ],
    }
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    desc = f"{t['intro'][:150].rsplit(' ', 1)[0]}… Clínica Oralmax, Centro de Piripiri (PI)."
    return head(f"{t['title']} | Clínica Oralmax", desc, path, extra) + f"""
<main>
<section class="hero"><div class="wrap">
  <div class="migalha"><a href="/">Início</a> › <a href="/#tratamentos">Tratamentos</a> › {t['name']}</div>
  <h1>{t['title']}</h1>
  <p class="lead">{t['intro']}</p>
  <div class="acoes">
    <a class="btn btn-whats" href="{wa(msg)}" target="_blank" rel="noopener">{WA_ICON} Agendar avaliação</a>
    <a class="btn btn-claro" href="#como-funciona">Como funciona</a>
  </div>
</div></section>

<section class="cinza"><div class="wrap dois">
  <div>
    <h2>Para quem é indicado</h2>
    <p class="sub">A indicação final é feita na avaliação, depois do exame clínico.</p>
    <ul class="lista">{for_html}</ul>
  </div>
  <div id="como-funciona">
    <h2>Como funciona</h2>
    <p class="sub">Etapas mais comuns. O plano de cada paciente é personalizado.</p>
    <ol class="passos">{steps_html}</ol>
  </div>
</div></section>

<section><div class="wrap" style="max-width:820px">
  <h2>Perguntas frequentes</h2>
  <p class="sub">Dúvidas que costumamos ouvir no consultório.</p>
  {faq_html}
</div></section>

<section class="cinza"><div class="wrap">
  <div class="cta">
    <div><h2>Agende sua avaliação</h2><p>Atendimento no Centro de Piripiri, de segunda a sábado.</p></div>
    <a class="btn btn-whats" href="{wa(msg)}" target="_blank" rel="noopener">{WA_ICON} Chamar no WhatsApp</a>
  </div>
</div></section>

<section><div class="wrap">
  <h2>Outros tratamentos</h2>
  <p class="sub">Conheça os demais tratamentos da Oralmax.</p>
  <div class="grade">{others}</div>
</div></section>
</main>
""" + footer()


def not_found() -> str:
    return head("Página não encontrada | Clínica Oralmax", "Página não encontrada.", "/404.html") + f"""
<main><section><div class="wrap" style="text-align:center">
  <h2>Página não encontrada</h2>
  <p class="sub" style="margin:0 auto 24px">O endereço pode ter mudado.</p>
  <a class="btn btn-borda" href="/">Voltar ao início</a>
</div></section></main>
""" + footer()


def main() -> None:
    (OUT / "css").mkdir(parents=True, exist_ok=True)
    (OUT / "css" / "estilo.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (OUT / "index.html").write_text(home(), encoding="utf-8")
    (OUT / "404.html").write_text(not_found(), encoding="utf-8")
    tdir = OUT / "tratamentos"
    if tdir.exists():
        shutil.rmtree(tdir)
    for t in TREATMENTS:
        d = tdir / t["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(treatment_page(t), encoding="utf-8")
    urls = ["/"] + [f"/tratamentos/{t['slug']}/" for t in TREATMENTS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{DOMAIN}{u}</loc><lastmod>2026-12-15</lastmod></url>\n" for u in urls) + "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sm, encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    (OUT / "CNAME").write_text("oralmaxpiripiri.com.br\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "README.md").write_text("# Site da Clínica Oralmax – Piripiri (PI)\n\nSite estático publicado pelo GitHub Pages em https://oralmaxpiripiri.com.br\n", encoding="utf-8")
    print("ok", len(urls), "páginas")


if __name__ == "__main__":
    main()
