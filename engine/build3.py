#!/usr/bin/env python3
"""MakeRoom preview generator v2: spec JSON -> characterful single-page homepage preview.
Usage: python3 build2.py spec.json out_dir"""
import json, sys, html, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
def e(s): return html.escape(str(s))

# Each trade: palette, display face, hero illustration, service icons, motif.
T = {
 'heating': dict(bg='#F4F1EC', ink='#141B26', soft='#5A6270', a='#D2452B', a2='#F7DCD2', hi='#F2A93B', dk='#141B26',
                 font=('Archivo', 'archivo-latin-800-normal.woff2', 800), track='-.035em', upper=False),
 'electric': dict(bg='#F2F3F7', ink='#11152A', soft='#565C70', a='#2F5BEA', a2='#DCE4FD', hi='#F5C518', dk='#0E1226', st='#F5C518',
                 font=('Archivo', 'archivo-latin-800-normal.woff2', 800), track='-.035em', upper=False),
 'roofing': dict(bg='#F1EFEA', ink='#1B1C1E', soft='#5F5E5A', a='#C2410C', a2='#F2D8C8', hi='#3B4A5A', dk='#1F2429', st='#F5A57E',
                 font=('Barlow Condensed', 'barlow-condensed-latin-700-normal.woff2', 700), track='-.01em', upper=True),
 'builder': dict(bg='#F3F0E8', ink='#1E1C19', soft='#625C53', a='#E0A21B', a2='#F3E4BD', hi='#E0A21B', dk='#1E1C19',aon='#1E1C19',kick='#1E1C19',
                 font=('Oswald', 'oswald-latin-700-normal.woff2', 700), track='0', upper=True),
 'bathroom': dict(bg='#F2F6F5', ink='#10201E', soft='#53635F', a='#2F7D6D', a2='#D3E8E1', hi='#8FC7BA', dk='#10201E',
                  font=('DM Serif Display', 'dm-serif-display-latin-400-normal.woff2', 400), track='-.01em', upper=False),
 'kitchen': dict(bg='#F6F1EA', ink='#1E1A16', soft='#6B6259', a='#B5733C', a2='#EADBC8', hi='#6E7F5A', dk='#1E1A16', st='#E2BC8F',
                 font=('Fraunces', 'fraunces-latin-700-normal.woff2', 700), track='-.02em', upper=False),
}

# Hero illustrations: drawn in the trade's colours (CSS variables), 480x420.
ART = {
 'heating': '''<svg viewBox="0 0 480 420" role="img" aria-label="A wall-mounted boiler and a warm radiator">
<rect x="0" y="0" width="480" height="420" rx="28" fill="var(--a2)"/>
<rect x="0" y="330" width="480" height="90" fill="var(--bg)" opacity=".55"/>
<g transform="translate(70 58)"><rect width="150" height="200" rx="18" fill="#fff" stroke="var(--ink)" stroke-width="5"/>
<rect x="22" y="24" width="106" height="44" rx="8" fill="var(--ink)"/><text x="75" y="54" text-anchor="middle" font-family="Manrope" font-weight="800" font-size="22" fill="var(--hi)">21.5°</text>
<circle cx="50" cy="118" r="18" fill="none" stroke="var(--ink)" stroke-width="5"/><line x1="50" y1="118" x2="60" y2="106" stroke="var(--a)" stroke-width="5" stroke-linecap="round"/>
<circle cx="100" cy="118" r="18" fill="none" stroke="var(--ink)" stroke-width="5"/><line x1="100" y1="118" x2="88" y2="108" stroke="var(--a)" stroke-width="5" stroke-linecap="round"/>
<path class="flame" d="M75 186c-16-10-14-28 0-42 2 12 10 14 12 24 3 12-4 18-12 18z" fill="var(--a)"/>
<line x1="40" y1="200" x2="40" y2="250" stroke="var(--ink)" stroke-width="7"/><line x1="110" y1="200" x2="110" y2="250" stroke="var(--ink)" stroke-width="7"/></g>
<g transform="translate(250 196)"><rect width="180" height="118" rx="14" fill="#fff" stroke="var(--ink)" stroke-width="5"/>
<g stroke="var(--ink)" stroke-width="5">''' + ''.join(f'<line x1="{20+i*28}" y1="14" x2="{20+i*28}" y2="104"/>' for i in range(6)) + '''</g></g>
<g class="heat" fill="none" stroke="var(--a)" stroke-width="5" stroke-linecap="round" opacity=".85">
<path d="M282 176c-10-14 10-22 0-36"/><path d="M340 176c-10-14 10-22 0-36"/><path d="M398 176c-10-14 10-22 0-36"/></g>
</svg>''',
 'electric': '''<svg viewBox="0 0 480 420" role="img" aria-label="A consumer unit with switches and a lightning bolt">
<rect width="480" height="420" rx="28" fill="var(--a2)"/>
<rect x="70" y="90" width="340" height="200" rx="18" fill="#fff" stroke="var(--ink)" stroke-width="6"/>
<rect x="96" y="128" width="288" height="96" rx="8" fill="var(--bg)" stroke="var(--ink)" stroke-width="4"/>
<g><rect x="110" y="146" width="30" height="60" rx="5" fill="#fff" stroke="var(--ink)" stroke-width="4"/><rect x="116" y="176" width="18" height="22" rx="3" fill="var(--hi)"/><rect x="154" y="146" width="30" height="60" rx="5" fill="#fff" stroke="var(--ink)" stroke-width="4"/><rect x="160" y="154" width="18" height="22" rx="3" fill="var(--a)"/><rect x="198" y="146" width="30" height="60" rx="5" fill="#fff" stroke="var(--ink)" stroke-width="4"/><rect x="204" y="154" width="18" height="22" rx="3" fill="var(--a)"/><rect x="242" y="146" width="30" height="60" rx="5" fill="#fff" stroke="var(--ink)" stroke-width="4"/><rect x="248" y="176" width="18" height="22" rx="3" fill="var(--hi)"/><rect x="286" y="146" width="30" height="60" rx="5" fill="#fff" stroke="var(--ink)" stroke-width="4"/><rect x="292" y="154" width="18" height="22" rx="3" fill="var(--a)"/><rect x="330" y="146" width="30" height="60" rx="5" fill="#fff" stroke="var(--ink)" stroke-width="4"/><rect x="336" y="154" width="18" height="22" rx="3" fill="var(--a)"/></g>
<rect x="96" y="240" width="120" height="26" rx="6" fill="var(--ink)"/><circle cx="360" cy="253" r="10" fill="var(--hi)"/>
<path class="bolt" d="M262 300 L224 372 L252 372 L236 420 L300 336 L270 336 L292 300 Z" fill="var(--hi)" stroke="var(--ink)" stroke-width="5" stroke-linejoin="round"/>
</svg>''',
 'roofing': '''<svg viewBox="0 0 480 420" role="img" aria-label="A slate roof with a chimney">
<rect width="480" height="420" rx="28" fill="var(--a2)"/>
<circle cx="390" cy="86" r="38" fill="#fff" opacity=".8"/>
<rect x="318" y="96" width="44" height="90" fill="var(--a)" stroke="var(--ink)" stroke-width="5"/><rect x="310" y="88" width="60" height="16" fill="var(--ink)"/>
<path d="M40 268 L240 110 L440 268 Z" fill="var(--hi)" stroke="var(--ink)" stroke-width="6" stroke-linejoin="round"/>
<clipPath id="rf"><path d="M40 268 L240 110 L440 268 Z"/></clipPath>
<g clip-path="url(#rf)" stroke="#fff" stroke-width="3" opacity=".55">''' + ''.join(f'<line x1="0" y1="{130+i*22}" x2="480" y2="{130+i*22}"/>' for i in range(7)) + ''.join(f'<line x1="{x}" y1="{130+r*22}" x2="{x}" y2="{152+r*22}"/>' for r in range(7) for x in range(20+(r%2)*22, 480, 44)) + '''</g>
<rect x="80" y="268" width="320" height="120" fill="#fff" stroke="var(--ink)" stroke-width="6"/>
<rect x="212" y="300" width="56" height="88" fill="var(--a)" stroke="var(--ink)" stroke-width="5"/>
<rect x="116" y="296" width="62" height="50" fill="var(--a2)" stroke="var(--ink)" stroke-width="5"/><rect x="302" y="296" width="62" height="50" fill="var(--a2)" stroke="var(--ink)" stroke-width="5"/>
<path d="M30 276 L240 108 L450 276" fill="none" stroke="var(--a)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',
 'builder': '''<svg viewBox="0 0 480 420" role="img" aria-label="A house with a new extension being built">
<rect width="480" height="420" rx="28" fill="var(--a2)"/>
<path d="M60 200 L170 120 L280 200 Z" fill="var(--ink)"/><rect x="76" y="200" width="188" height="170" fill="#fff" stroke="var(--ink)" stroke-width="6"/>
<rect x="148" y="290" width="44" height="80" fill="var(--a)" stroke="var(--ink)" stroke-width="5"/><rect x="100" y="226" width="48" height="44" fill="var(--a2)" stroke="var(--ink)" stroke-width="5"/><rect x="192" y="226" width="48" height="44" fill="var(--a2)" stroke="var(--ink)" stroke-width="5"/>
<g fill="none" stroke="var(--ink)" stroke-width="5" stroke-dasharray="14 10"><path d="M264 250 L420 250 L420 370 L264 370"/></g>
<g fill="var(--a)" stroke="var(--ink)" stroke-width="3">''' + ''.join(f'<rect x="{270+c*38+(r%2)*19}" y="{340-r*20}" width="36" height="18"/>' for r in range(3) for c in range(4 if r%2==0 else 3)) + '''</g>
<line x1="380" y1="60" x2="380" y2="250" stroke="var(--ink)" stroke-width="7"/><line x1="300" y1="70" x2="450" y2="70" stroke="var(--ink)" stroke-width="7"/>
<line x1="330" y1="70" x2="330" y2="130" stroke="var(--ink)" stroke-width="3"/><rect x="316" y="130" width="28" height="18" fill="var(--a)" stroke="var(--ink)" stroke-width="3"/>
<rect x="30" y="368" width="420" height="10" fill="var(--ink)"/>
</svg>''',
 'bathroom': '''<svg viewBox="0 0 480 420" role="img" aria-label="A tiled shower with water running">
<rect width="480" height="420" rx="28" fill="#fff"/>
<g stroke="var(--a2)" stroke-width="4">''' + ''.join(f'<line x1="0" y1="{i*52}" x2="480" y2="{i*52}"/>' for i in range(1, 9)) + ''.join(f'<line x1="{i*52}" y1="0" x2="{i*52}" y2="420"/>' for i in range(1, 10)) + '''</g>
<path d="M150 60 L150 110 Q150 130 190 130 L250 130" fill="none" stroke="var(--ink)" stroke-width="10" stroke-linecap="round"/>
<path d="M220 130 L300 130 Q310 130 310 140 L310 146 L210 146 L210 140 Q210 130 220 130Z" fill="var(--ink)"/>
<g class="drops" fill="var(--a)">''' + ''.join(f'<rect x="{220+i*12}" y="{170+(i%3)*24}" width="4" height="26" rx="2"/>' for i in range(8)) + ''.join(f'<rect x="{226+i*12}" y="{250+(i%3)*22}" width="4" height="22" rx="2" opacity=".6"/>' for i in range(7)) + '''</g>
<rect x="120" y="360" width="280" height="22" rx="11" fill="var(--a)"/>
<circle cx="380" cy="230" r="14" fill="none" stroke="var(--ink)" stroke-width="6"/>
</svg>''',
 'kitchen': '''<svg viewBox="0 0 480 420" role="img" aria-label="A fitted kitchen with a worktop and cabinets">
<rect width="480" height="420" rx="28" fill="var(--a2)"/>
<rect x="40" y="70" width="400" height="90" rx="6" fill="#fff" stroke="var(--ink)" stroke-width="5"/><line x1="173" y1="70" x2="173" y2="160" stroke="var(--ink)" stroke-width="4"/><line x1="306" y1="70" x2="306" y2="160" stroke="var(--ink)" stroke-width="4"/>
<rect x="30" y="236" width="420" height="18" fill="var(--ink)"/><rect x="40" y="254" width="400" height="120" fill="var(--a)" stroke="var(--ink)" stroke-width="5"/>
<line x1="173" y1="254" x2="173" y2="374" stroke="var(--ink)" stroke-width="4"/><line x1="306" y1="254" x2="306" y2="374" stroke="var(--ink)" stroke-width="4"/>
<path d="M320 236 L320 196 Q320 184 334 184 L352 184" fill="none" stroke="var(--ink)" stroke-width="7" stroke-linecap="round"/>
<circle cx="110" cy="216" r="16" fill="var(--hi)"/><rect x="96" y="212" width="28" height="24" rx="4" fill="#fff" stroke="var(--ink)" stroke-width="4"/>
</svg>''',
}

ICONS = {  # simple 32x32 line icons, one per service position
 'heating': ['M6 26h20M10 26V8h12v18M14 12h4', 'M16 4c-6 8-6 12 0 16 6-4 6-8 0-16zM10 28h12', 'M4 10h24v12H4zM10 10v12M16 10v12M22 10v12', 'M16 4v8M8 16h16l-4 12h-8z', 'M6 18h20v6H6zM10 18V8a4 4 0 0 1 8 0', 'M10 4h12v24H10zM16 10v6'],
 'electric': ['M18 4L8 18h8l-2 10 10-14h-8z', 'M6 6h20v20H6zM11 11h4v10h-4zM17 11h4v6h-4z', 'M16 4a8 8 0 0 0-5 14v4h10v-4a8 8 0 0 0-5-14zM12 26h8', 'M6 16h6l3-8 4 16 3-8h4', 'M10 4h12v12H10zM16 16v12M10 28h12', 'M16 4l10 6v8c0 6-4 9-10 10-6-1-10-4-10-10v-8z'],
 'roofing': ['M4 18L16 6l12 12M8 16v12h16V16', 'M16 4l3 8h8l-6 5 2 9-7-5-7 5 2-9-6-5h8z', 'M6 12h20v4H6zM10 16v10M22 16v10', 'M12 4h8v10h-8zM8 14h16v14H8z', 'M6 6h20v20H6zM6 16h20M16 6v20', 'M4 10h24M8 10v14a4 4 0 0 0 8 0'],
 'builder': ['M4 28h24M8 28V14l8-6 8 6v14', 'M6 26h20M10 26V10h12v16M6 10h20L16 4z', 'M8 8h16v16H8zM8 16h16', 'M6 8h20M16 8v20M10 28h12', 'M4 18L16 6l12 12', 'M4 24h24M8 24v-6h16v6M12 18v-6h8v6'],
 'bathroom': ['M6 16h20v6a6 6 0 0 1-6 6h-8a6 6 0 0 1-6-6zM8 16V6a3 3 0 0 1 6 0', 'M10 4v6h12V4M12 14v2M16 14v4M20 14v2', 'M16 6a6 6 0 0 1 6 6v14H10V12a6 6 0 0 1 6-6z', 'M6 6h20v20H6zM6 16h20', 'M4 8h24v16H4zM10 8v16M16 8v16M22 8v16', 'M8 20h16M8 14h16M12 8h8'],
 'kitchen': ['M4 14h24v14H4zM4 14l4-8h16l4 8', 'M8 4v24M14 4v8a3 3 0 0 1-6 0', 'M6 6h20v8H6zM6 18h20v10H6z', 'M10 4h12v24H10z', 'M4 20h24M8 20v8M24 20v8', 'M16 4a12 12 0 1 0 0 24 12 12 0 0 0 0-24z'],
}

def build(spec, out):
    t = T[spec['trade']]; name = spec['name']
    fam, ffile, fw = t['font']
    up = 'text-transform:uppercase;' if t['upper'] else ''
    icons = ICONS[spec['trade']]
    services = ''.join(
        f'<li><svg viewBox="0 0 32 32" aria-hidden="true"><path d="{icons[i % len(icons)]}"/></svg><h3>{e(s[0])}</h3><p>{e(s[1])}</p></li>'
        for i, s in enumerate(spec['services']))
    revs = spec.get('reviews', [])
    feat = revs[0] if revs else None
    rest = ''.join(f'<figure class="rv"><blockquote>“{e(r["text"])}”</blockquote><figcaption>{e(r["by"])}</figcaption></figure>' for r in revs[1:3])
    src = spec.get('review_source', 'Google')
    stats = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in spec.get('stats', []))
    steps = ''.join(f'<li><h3>{e(s[0])}</h3><p>{e(s[1])}</p></li>' for s in spec['steps'])
    areas = ''.join(f'<li>{e(a)}</li>' for a in spec['areas'])
    trust = ''.join(f'<li>{e(x)}</li>' for x in spec['trust'])
    urgent = spec.get('urgent')
    email_html = (f'<p class="sm">Or email</p><a class="em" href="mailto:{e(spec["email"])}">{e(spec["email"])}</a>' if spec.get('email') else '')
    if feat:
        review_block = f'''<section class="revs"><div class="w split"><div><p class="eyebrow">Reviews</p><h2>{e(spec['reviews_title'])}</h2>
<p class="score"><b>{e(spec['rating'])}</b><span><span class="st" aria-hidden="true">★★★★★</span><br>from {e(spec['review_count'])} reviews on {e(src)}</span></p></div>
<div><figure class="feat"><blockquote>“{e(feat['text'])}”</blockquote><figcaption>{e(feat['by'])}</figcaption></figure>
<div class="rvs">{rest}</div></div></div></section>'''
    else:
        review_block = f'''<section class="revs"><div class="w split"><div><p class="eyebrow">Reviews</p><h2>{e(spec['reviews_title'])}</h2></div>
<div><p class="score" style="margin-top:0"><b>{e(spec['rating'])}</b><span><span class="st" aria-hidden="true">★★★★★</span><br>from {e(spec['review_count'])} reviews on {e(src)}</span></p>
<p class="note" style="margin-top:20px">Your best customer reviews go here, word for word, with the customer's permission.</p></div></div></section>'''
    trustline = ''.join(f'<li>{e(x)}</li>' for x in spec['trust'][:3])
    doc = f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{e(name)} | Website preview by MakeRoom</title>
<link rel="preload" href="{ffile}" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:Manrope;src:url(manrope.woff2) format("woff2");font-weight:400;font-display:swap}}
@font-face{{font-family:Manrope;src:url(manrope-bold.woff2) format("woff2");font-weight:700 800;font-display:swap}}
@font-face{{font-family:"{fam}";src:url({ffile}) format("woff2");font-weight:{fw};font-display:swap}}
:root{{--bg:{t['bg']};--ink:{t['ink']};--soft:{t['soft']};--a:{t['a']};--a2:{t['a2']};--hi:{t['hi']};--dk:{t['dk']};--aon:{t.get('aon','#fff')};--stc:{t.get('st',t['hi'])};--disp:"{fam}",Georgia,serif}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.65 Manrope,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
h1,h2,h3,p,ul,ol,blockquote,figure{{margin:0;padding:0}}a{{color:inherit}}
.mr{{background:#17142B;color:#EDE8FF;font-size:13px;text-align:center;padding:8px 14px}}.mr b{{color:#C7B7FF}}
.w{{max-width:1200px;margin:0 auto;padding:0 28px}}
.urg{{background:var(--a);color:var(--aon);font-weight:700;font-size:15px;text-align:center;padding:9px 14px}}.urg a{{color:var(--aon)}}
.top{{background:var(--dk);color:#fff;position:relative;overflow:hidden}}
.top:after{{content:"";position:absolute;right:-10%;top:-30%;width:60%;height:160%;background:radial-gradient(closest-side,color-mix(in srgb,var(--a) 38%,transparent),transparent);pointer-events:none}}
.nav{{display:flex;align-items:center;gap:28px;padding:24px 28px;max-width:1200px;margin:0 auto;position:relative;z-index:2}}
.logo{{font-family:var(--disp);font-weight:{fw};font-size:30px;letter-spacing:{t['track']};{up}text-decoration:none;line-height:1;color:#fff}}.logo span{{color:var(--a)}}
.nav ul{{display:flex;gap:28px;list-style:none;margin-left:auto;font-size:15px;font-weight:700;color:rgba(255,255,255,.72)}}
.call{{background:var(--a);color:var(--aon);text-decoration:none;font-weight:800;font-size:15px;padding:12px 22px;border-radius:999px;white-space:nowrap}}
.hero{{display:grid;grid-template-columns:1.1fr .9fr;gap:64px;align-items:center;padding-top:40px;padding-bottom:96px;position:relative;z-index:1}}
.kick{{display:flex;align-items:center;gap:12px;font-size:14px;font-weight:800;color:var(--stc);letter-spacing:.01em}}.kick:before{{content:"";width:34px;height:3px;background:var(--a);border-radius:3px}}
h1{{font-family:var(--disp);font-weight:{fw};{up}font-size:clamp(46px,6.4vw,92px);line-height:.96;letter-spacing:{t['track']};margin:22px 0 26px;color:#fff;text-wrap:balance}}
.lead{{font-size:19px;color:rgba(255,255,255,.78);max-width:31em}}
.ctas{{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}}
.b1,.b2{{display:inline-flex;align-items:center;min-height:56px;padding:0 28px;border-radius:999px;font-weight:800;text-decoration:none;font-size:17px;transition:transform .15s,background .15s}}
.b1{{background:var(--a);color:var(--aon)}}.b2{{box-shadow:inset 0 0 0 2px rgba(255,255,255,.4);color:#fff}}.b1:hover,.b2:hover{{transform:translateY(-2px)}}.b2:hover{{background:rgba(255,255,255,.08)}}
.trustline{{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:34px;font-size:14.5px;color:rgba(255,255,255,.7);list-style:none}}.trustline li:before{{content:"✓";color:var(--a);font-weight:800;margin-right:8px}}
.art{{position:relative}}.art svg{{display:block;width:100%;height:auto;border-radius:32px;transform:rotate(-1.5deg);box-shadow:0 40px 80px -30px rgba(0,0,0,.6)}}
.badge{{position:absolute;background:#fff;color:var(--soft);border-radius:18px;padding:14px 18px;box-shadow:0 20px 40px -16px rgba(0,0,0,.5);font-size:14px;line-height:1.3}}
.badge b{{display:block;font-family:var(--disp);font-weight:{fw};font-size:32px;color:var(--ink);{up}line-height:1}}
.b-a{{left:-26px;bottom:34px}}.b-b{{right:-18px;top:30px}}.st{{color:#E5A50A;letter-spacing:.06em}}
.stats{{border-top:1px solid rgba(255,255,255,.12);position:relative;z-index:1}}.stats ul{{list-style:none;display:grid;grid-template-columns:repeat(3,1fr)}}
.stats li{{padding:30px 0 34px;border-right:1px solid rgba(255,255,255,.12);padding-left:28px}}.stats li:first-child{{padding-left:0}}.stats li:last-child{{border:0}}
.stats b{{display:block;font-family:var(--disp);font-weight:{fw};{up}font-size:clamp(40px,5vw,64px);line-height:1;color:var(--stc)}}.stats span{{color:rgba(255,255,255,.7);font-size:15px}}
section{{padding:104px 0}}
.eyebrow{{font-size:14px;font-weight:800;color:var(--a)}}
h2{{font-family:var(--disp);font-weight:{fw};{up}font-size:clamp(36px,4.4vw,58px);line-height:1;letter-spacing:{t['track']};max-width:14em;margin-top:10px;text-wrap:balance}}
.sub{{color:var(--soft);max-width:34em;margin-top:16px;font-size:18px}}
.split{{display:grid;grid-template-columns:.8fr 1.2fr;gap:64px;align-items:start}}
.svc{{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:0 40px}}
.svc li{{display:grid;grid-template-columns:52px 1fr;gap:0 18px;padding:26px 0;border-top:1px solid color-mix(in srgb,var(--ink) 14%,transparent)}}
.svc svg{{grid-row:span 2;width:52px;height:52px;fill:none;stroke:var(--a);stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;background:var(--a2);border-radius:16px;padding:10px}}
.svc h3{{font-size:19px;line-height:1.3}}.svc p{{color:var(--soft);margin-top:4px;font-size:15.5px}}
.revs{{background:var(--a2);position:relative;overflow:hidden}}
.score{{display:flex;align-items:center;gap:12px;font-size:15px;color:var(--soft);margin-top:22px}}.score b{{font-family:var(--disp);font-weight:{fw};font-size:52px;color:var(--ink);line-height:1}}
.feat{{position:relative}}.feat:before{{content:"“";position:absolute;left:-6px;top:-70px;font-family:var(--disp);font-size:200px;line-height:1;color:var(--a);opacity:.35}}
.feat blockquote{{font-family:var(--disp);font-weight:{fw};{up}font-size:clamp(28px,3.4vw,46px);line-height:1.1;letter-spacing:{t['track']};position:relative;text-wrap:balance}}
.feat figcaption{{margin-top:20px;font-size:15px;font-weight:800;color:var(--soft)}}
.rvs{{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:48px;padding-top:32px;border-top:1px solid color-mix(in srgb,var(--ink) 16%,transparent)}}
.rv blockquote{{font-size:17px}}.rv figcaption{{margin-top:10px;font-size:14px;font-weight:800;color:var(--soft)}}
.note{{color:var(--soft);font-size:18px}}
.steps{{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:32px;margin-top:56px;counter-reset:s;position:relative}}
.steps:before{{content:"";position:absolute;left:28px;right:28px;top:28px;height:2px;background:repeating-linear-gradient(90deg,var(--a) 0 10px,transparent 10px 18px)}}
.steps li{{counter-increment:s;position:relative}}.steps li:before{{content:counter(s);display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--a);color:var(--aon);font-family:var(--disp);font-weight:{fw};font-size:26px;box-shadow:0 0 0 8px var(--bg)}}
.steps h3{{font-size:20px;margin-top:22px}}.steps p{{color:var(--soft);font-size:15.5px;margin-top:6px}}
.trust{{list-style:none;display:flex;flex-wrap:wrap;gap:10px;margin-top:40px}}.trust li{{border:2px solid var(--ink);border-radius:999px;padding:7px 16px;font-weight:800;font-size:14.5px}}
.cta{{background:var(--a);color:var(--aon);padding:96px 0}}.cta .w{{display:grid;grid-template-columns:1.2fr 1fr;gap:56px;align-items:center}}
.cta h2{{color:var(--aon);margin:0}}.areas{{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}}.areas li{{background:color-mix(in srgb,var(--aon) 14%,transparent);border-radius:999px;padding:6px 14px;font-size:14.5px;font-weight:700}}
.box{{background:#fff;color:var(--ink);border-radius:28px;padding:34px;box-shadow:0 30px 60px -30px rgba(0,0,0,.45)}}.box .big{{display:block;font-family:var(--disp);font-weight:{fw};font-size:clamp(34px,4vw,46px);text-decoration:none;line-height:1.05;margin-top:4px}}
.sm{{color:var(--soft);font-size:14px;margin-top:18px}}.sm:first-child{{margin-top:0}}.em{{display:block;font-weight:800;overflow-wrap:anywhere;text-decoration:none;font-size:17px}}
.box .b1{{margin-top:22px;width:100%;justify-content:center}}
footer{{background:var(--dk);color:rgba(255,255,255,.65);padding:48px 0 110px;font-size:14px}}footer .w{{display:flex;flex-wrap:wrap;gap:12px 32px;justify-content:space-between;align-items:center}}footer .logo{{font-size:24px}}
.bar{{display:none}}
.flame{{transform-origin:75px 186px;animation:fl 1.6s ease-in-out infinite alternate}}@keyframes fl{{to{{transform:scale(1.08,1.14)}}}}
.heat path{{animation:hw 2.4s ease-in-out infinite}}@keyframes hw{{50%{{opacity:.35;transform:translateY(-6px)}}}}
.bolt{{transform-origin:262px 360px;animation:bz 2.2s ease-in-out infinite}}@keyframes bz{{0%,86%,100%{{opacity:1}}90%{{opacity:.35}}94%{{opacity:1}}}}
.drops rect{{animation:dr 1.2s linear infinite}}@keyframes dr{{to{{transform:translateY(16px);opacity:.2}}}}
.rise{{animation:ri .8s cubic-bezier(.2,.7,.2,1) both}}.art.rise{{animation-delay:.15s}}@keyframes ri{{from{{opacity:0;transform:translateY(22px)}}}}
@media(max-width:960px){{.hero,.split,.cta .w{{grid-template-columns:1fr}}.hero{{gap:48px;padding-bottom:72px}}.nav ul{{display:none}}.svc,.rvs{{grid-template-columns:1fr}}section,.cta{{padding:72px 0}}.b-a{{left:8px}}.b-b{{right:8px}}.steps{{grid-template-columns:1fr;gap:28px}}.steps:before{{display:none}}
.bar{{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:9;gap:8px}}.bar a{{flex:1;text-align:center;padding:15px;border-radius:999px;font-weight:800;text-decoration:none;box-shadow:0 10px 30px -8px rgba(0,0,0,.45)}}.bar .c1{{background:var(--a);color:var(--aon)}}.bar .c2{{background:var(--ink);color:#fff}}}}
@media(max-width:560px){{.stats ul{{grid-template-columns:1fr}}.stats li{{border-right:0;border-bottom:1px solid rgba(255,255,255,.12);padding:20px 0}}.call{{display:none}}.w,.nav{{padding-left:22px;padding-right:22px}}}}
@media(prefers-reduced-motion:reduce){{*,*:before,*:after{{animation:none!important;transition:none!important}}}}
</style></head><body>
<div class="mr">Website preview made for <b>{e(name)}</b> by MakeRoom. Not the live site.</div>
{f'<div class="urg">{e(urgent)} <a href="tel:{e(spec["tel"])}">Call {e(spec["tel_display"])}</a></div>' if urgent else ''}
<div class="top">
<header class="nav"><a class="logo" href="#">{e(spec['logo'][0])}<span>{e(spec['logo'][1])}</span></a>
<ul><li>Services</li><li>Reviews</li><li>Areas</li><li>Contact</li></ul><a class="call" href="tel:{e(spec['tel'])}">{e(spec['tel_display'])}</a></header>
<div class="w hero"><div class="rise"><p class="kick">{e(spec['kicker'])}</p>
<h1>{e(spec['headline'])}</h1><p class="lead">{e(spec['lead'])}</p>
<div class="ctas"><a class="b1" href="#contact">{e(spec['cta'])}</a><a class="b2" href="tel:{e(spec['tel'])}">Call {e(spec['tel_display'])}</a></div>
<ul class="trustline">{trustline}</ul></div>
<div class="art rise">{ART[spec['trade']]}
<div class="badge b-a"><b>{e(spec['rating'])} <span class="st">★</span></b>{e(spec['review_count'])} reviews</div>
{f'<div class="badge b-b"><b>{e(spec["since"])}</b>trading since</div>' if spec.get('since') else ''}</div></div>
{f'<div class="stats"><div class="w"><ul>{stats}</ul></div></div>' if stats else ''}
</div>
<main>
<section id="services"><div class="w split"><div><p class="eyebrow">Services</p><h2>{e(spec['services_title'])}</h2><p class="sub">{e(spec['services_sub'])}</p></div><ul class="svc">{services}</ul></div></section>
{review_block}
<section><div class="w"><p class="eyebrow">Getting started</p><h2>{e(spec['steps_title'])}</h2><ol class="steps">{steps}</ol><ul class="trust">{trust}</ul></div></section>
<div class="cta" id="contact"><div class="w"><div><h2>{e(spec['cta_title'])}</h2><ul class="areas">{areas}</ul></div>
<div class="box"><p class="sm">Call us</p><a class="big" href="tel:{e(spec['tel'])}">{e(spec['tel_display'])}</a>{email_html}<a class="b1" href="tel:{e(spec['tel'])}">{e(spec['cta'])}</a></div></div></div>
</main>
<footer><div class="w"><a class="logo" href="#">{e(spec['logo'][0])}<span>{e(spec['logo'][1])}</span></a><span>© {e(spec['legal'])}</span><span>{e(spec['address'])}</span></div></footer>
<div class="bar"><a class="c1" href="tel:{e(spec['tel'])}">Call now</a><a class="c2" href="#contact">Get a quote</a></div>
</body></html>'''
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f.endswith('.ttf'): os.remove(os.path.join(out, f))
    open(os.path.join(out, 'index.html'), 'w').write(doc)
    for f in ('manrope.woff2', 'manrope-bold.woff2', ffile):
        shutil.copy(os.path.join(HERE, 'fonts', f), out)

if __name__ == '__main__':
    build(json.load(open(sys.argv[1])), sys.argv[2])
