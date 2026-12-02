"""Gera ../index.html a partir de src/template.html e das imagens em assets/.
Uso: python3 src/build.py"""
import base64, json, re, os, urllib.parse as u
R0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(R0, *a)
def uri(path, mime):
    return 'data:image/%s;base64,' % mime + base64.b64encode(open(path, 'rb').read()).decode()
# Endereço público das imagens de compartilhamento (precisa ser absoluto).
# Quando o site estiver no domínio próprio, troque para algo como https://www.reparalarbsb.com/assets
IMGBASE = 'https://raw.githubusercontent.com/KINGMAKERSOFICIAL/Repara_lar_Felipe/main/assets'
h = open(P('src', 'template.html'), encoding='utf-8').read()
h = h.replace('IMGBASE', IMGBASE)
h = h.replace('href="FAVICON"', 'href="' + uri(P('assets', 'favicon-48.png'), 'png') + '"')
h = h.replace('href="APPLEICON"', 'href="' + uri(P('assets', 'apple-touch-icon.png'), 'png') + '"')
items = [uri(P('assets', 'itens', 'item-%02d.webp' % i), 'webp') for i in range(1, 16)]
h = h.replace('"BOXC"', '"' + uri(P('assets', 'itens', 'maleta-fechada.webp'), 'webp') + '"')
h = h.replace('"BOXO"', '"' + uri(P('assets', 'itens', 'maleta-aberta.webp'), 'webp') + '"')
h = h.replace('__ITEMS__', json.dumps(items))
h = h.replace('"FELIPE"', '"' + uri(P('assets', 'felipe-maia.jpg'), 'jpeg') + '"')
def wa(t): return 'https://wa.me/5561984882026?text=' + u.quote(t)
R = {'"WA_ENC"': wa('Olá, ReparaLar! Vim pelo site e preciso de um encanador. Pode me passar um orçamento?'),
     '"WA_ELE"': wa('Olá, ReparaLar! Vim pelo site e preciso de um eletricista. Pode me passar um orçamento?'),
     '"WA_MON"': wa('Olá, ReparaLar! Vim pelo site e preciso de instalação/montagem. Pode me passar um orçamento?'),
     '"WA"': wa('Olá, ReparaLar! Vim pelo site e gostaria de um orçamento.'),
     '"LOGO"': uri(P('assets', 'logo.jpg'), 'jpeg'),
     '"REVIEW"': 'https://g.page/r/Cb62nt_qXfTCEBM/review',
     '"GMAPS"': 'https://www.google.com/maps/place/Repara+Lar-+Marido+de+aluguel+24h/@-15.7188516,-47.8848141,17z/data=!4m6!3m5!1s0x935a134951b7b5e7:0xc2f45deadf9eb6be!8m2!3d-15.7188516!4d-47.8848141'}
for k, v in R.items(): h = h.replace(k, '"' + v + '"')
# Gera os dados estruturados FAQPage a partir das perguntas da seção "Perguntas frequentes".
faq = re.findall(r'<details class="rv"><summary>(.*?)</summary><p>(.*?)</p></details>', h)
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
h = h.replace('</head>', '<script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False) + '</script>\n</head>', 1)
bad = re.findall(r'"(WA\w*|LOGO|REVIEW|GMAPS|BOX[CO]|FELIPE)"', h)
assert not bad, bad
open(P('index.html'), 'w', encoding='utf-8').write(h)
print('index.html gerado:', len(h), 'caracteres')
