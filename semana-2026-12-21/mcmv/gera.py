import re
from playwright.sync_api import sync_playwright
import os
R='/home/claude/posts-para-instagran/semana-2026-12-21/mcmv'
N='#01184a'; V='#fd0002'
def ig(sz,c=V): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2"><rect x="2" y="2" width="20" height="20" rx="5.5"/><circle cx="12" cy="12" r="4.6"/><circle cx="17.6" cy="6.4" r="1.4" fill="{c}" stroke="none"/></svg>'
def cta(k,t,extra):
    return f'<div class="k">{k}</div><h2>{t}</h2><div class="ig">{ig(84)}<span>@ghisielvis</span></div>{extra}'
def li(*a): return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def row(a,b): return f'<div class="row"><span>{a}</span><b>{b}</b></div>'


P1=[
('<div class="k">Minha Casa Minha Vida</div><h1>Juro menor: <em>R$ 137 a menos na 1ª parcela</em></h1><div class="lab" style="margin:30px 0 0">Exemplo: R$ 250 mil na Faixa 3</div><div class="pill">Aprovado, ainda sem data</div>',''),
('<div class="k">Aprovado em 17/12</div><h2>O que <em>mudou</em></h2>'+row('<span>Faixa 3<small>renda de R$ 5 mil a R$ 7,6 mil</small></span>','8,16% → <em>7,5%</em>')+row('<span>Classe média<small>renda até R$ 11,6 mil</small></span>','10% → <em>9%</em>')+row('<span>Teto do imóvel<small>Faixas 1 e 2, média nacional</small></span>','<em>+7%</em>')+'<div class="box">Ainda <b>não há data</b> para as novas regras começarem a valer. Falta a regulamentação.</div>','Juros ao ano. Fontes: Conselho Curador do FGTS / Ministério do Trabalho; Agência Brasil (17/12/2026).'),
('<div class="k">Faixa 3 · R$ 250 mil financiados</div><h2>Quanto muda <em>na parcela</em></h2>'+row('Hoje (8,16%)','R$ 2.295')+row('Nova taxa (7,5%)','<em>R$ 2.158</em>')+'<div class="big" style="margin-top:44px"><em>R$ 28,9 mil</em></div><div class="lab">a menos de juros em 35 anos</div>','Simulação própria da 1ª parcela: tabela SAC, 420 meses, sem seguros, tarifas e correção. O banco pode aprovar valores diferentes.'),
('<div class="k">Classe média · R$ 350 mil financiados</div><h2>Aqui a diferença <em>é maior</em></h2>'+row('Hoje (10%)','R$ 3.750')+row('Nova taxa (9%)','<em>R$ 3.458</em>')+'<div class="big" style="margin-top:44px"><em>R$ 61 mil</em></div><div class="lab">a menos de juros em 35 anos</div>','Simulação própria da 1ª parcela: tabela SAC, 420 meses, sem seguros, tarifas e correção. O banco pode aprovar valores diferentes.'),
('<div class="k">Em Francisco Beltrão</div><h2>Vai comprar? <em>Faça isto agora</em></h2>'+li('Simule com a taxa de hoje e veja se a parcela cabe na renda.','Antes de assinar, pergunte ao banco se o seu contrato já pega a taxa nova.','Na Faixa 3, o imóvel pode custar até <b>R$ 400 mil</b>.')+'<div class="box">O teto das Faixas 1 e 2 muda de cidade para cidade. Confirme o de Beltrão no banco.</div>',''),
(cta('Quer fazer a sua conta?','Comente <em>QUERO</em>','<p style="margin-top:44px">ou me chame no WhatsApp.<br>Eu ajudo a achar imóveis que cabem na sua renda.</p><div class="pill" style="margin-top:14px">Salve este post</div>'),''),
]
def ring(cx,cy,radii,uid):
    out=''
    for i,(r,op) in enumerate(zip(radii,(1,.5,.13))):
        fs=max(20,round(r*.125))
        L=2*3.14159*r
        unit='ELVIS GHISI • IMÓVEIS • '
        txt=unit*max(1,round(L/(len(unit)*fs*.66)))
        out+=f'<path id="{uid}{i}" d="M {cx-r} {cy} a {r} {r} 0 1 1 {2*r} 0 a {r} {r} 0 1 1 {-2*r} 0" fill="none"/><text font-size="{fs}" font-weight="300" fill="{N}" opacity="{op}" transform="rotate({i*11} {cx} {cy})"><textPath href="#{uid}{i}" textLength="{L-6:.0f}">{txt}</textPath></text>'
    return out
CSS=f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#f8f8f8;color:{N};font-family:Montserrat,sans-serif;position:relative;overflow:hidden;text-align:center}}
svg.rg{{position:absolute;left:0;top:0;font-family:Montserrat}}
.top{{position:absolute;top:0;left:0;right:0;height:26px;background:linear-gradient(90deg,{N} 50%,{V} 50%)}}
.hd{{position:absolute;top:74px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-size:34px;font-weight:700}}
.num{{position:absolute;top:1166px;right:90px;font-size:22px;color:#8a90a3;font-weight:500}}
.mid{{position:absolute;top:150px;bottom:235px;left:90px;right:90px;display:flex;flex-direction:column;justify-content:center;align-items:center}}
.brand{{display:flex;align-items:center;gap:20px;margin-bottom:44px;font-size:62px;font-weight:800;letter-spacing:-1.5px}}
.k{{font-weight:600;font-size:28px;text-transform:uppercase;letter-spacing:4px;margin-bottom:22px}}
h1{{font-size:88px;line-height:1.05;font-weight:400;letter-spacing:-3px}}
h1 em{{display:block;font-weight:800;font-size:100px;margin-top:8px;text-wrap:balance}}
h2{{font-size:62px;line-height:1.12;font-weight:500;letter-spacing:-2px;margin-bottom:34px;text-wrap:balance}}
em{{font-style:normal;color:{V};font-weight:800}}
p{{font-size:35px;line-height:1.42;margin-bottom:26px;text-wrap:balance}} b{{font-weight:700}}
.pillw{{display:flex;gap:14px;margin-top:46px}}
.pill,.arr{{border:2.5px solid {N};border-radius:50px;height:72px;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:500}}
.pill{{padding:0 44px}} .arr{{width:72px}}
.mid>.pill{{margin-top:40px;flex:none}}
.bar{{width:420px;height:10px;margin-top:40px;flex:none;background:linear-gradient(90deg,{N} 50%,{V} 50%)}}
ul{{list-style:none;width:100%}} li{{font-size:33px;line-height:1.4;margin-bottom:24px;text-wrap:balance}}
li+li:before{{content:'';display:block;width:56px;height:4px;background:{V};margin:0 auto 22px}}
.big{{font-size:96px;font-weight:800;letter-spacing:-3px;line-height:1.08}} .big em{{font-weight:800}}
.lab{{font-size:33px;font-weight:500;margin:6px 0 40px;line-height:1.35;text-wrap:balance}}
.row{{width:100%;display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #c9ceda;padding:26px 0;font-size:36px;font-weight:500;text-align:left}}
.row b{{font-size:58px;font-weight:800;letter-spacing:-1px}}
.box{{width:100%;border:2.5px solid {N};border-radius:28px;padding:28px 40px;font-size:30px;line-height:1.45;margin-top:30px;text-wrap:balance}}
.ig{{display:flex;align-items:center;gap:22px}} .ig span{{font-size:72px;font-weight:800;color:{V};letter-spacing:-2.5px}}
.src{{position:absolute;left:150px;right:150px;bottom:178px;color:#646b80;font-size:20px;line-height:1.35}}
.line{{position:absolute;left:90px;right:90px;bottom:142px;height:2px;background:{N}}}
.ft{{position:absolute;left:90px;right:90px;bottom:42px;display:grid;grid-template-columns:1fr 80px 1fr;align-items:center;font-size:21px;font-weight:400;line-height:1.4;text-transform:uppercase}}
.ft div:first-child{{text-align:left}} .ft div:last-child{{text-align:right}} .ft svg{{justify-self:center}}"""
CSS+=".row span{display:block} .row small{display:block;font-size:23px;color:#646b80;margin-top:6px} .row b{white-space:nowrap}"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for n,S in ((1,P1),):
        for i,(body,src) in enumerate(S,1):
            first,last=i==1,i==len(S)
            if first:
                body=body.replace('<div class="pill">','<div class="pillw"><div class="pill">').replace('</div><h1>','</div><h1>')
                body=re.sub(r'(<div class="pill">.*?</div>)',r'\1<div class="arr">↗</div></div>',body)+'<div class="bar"></div>'
                body=f'<div class="brand">{ig(72)}<span>@ghisielvis</span></div>'+body
                rings=ring(-80,180,(170,212,258),'a')+ring(1205,1030,(170,212,255),'b')
                hd=''
            elif last:
                body+='<div class="bar"></div>'
                rings=ring(-80,180,(170,212,258),'a')+ring(1205,1030,(170,212,255),'b'); hd=''
            else:
                rings=ring(1120,30,(150,190,230),'a')
                hd=f'<div class="hd">{ig(38)}<span>@ghisielvis</span></div>'
            ft=f'<div class="line"></div><div class="ft"><div>Compra | Venda |<br>Avaliação de imóveis</div>{ig(52,N)}<div>Corretor de imóveis<br>em Francisco Beltrão</div></div>'
            num='' if last else f'<div class="num">{i}/{len(S)} →</div>'
            src_html=f'<div class="src">{src}</div>'
            pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><svg class="rg" width="1080" height="1350">{rings}</svg><div class="top"></div>{hd}<div class="mid">{body}</div>{src_html}{num if not src else num.replace("num","num")}{ft}')
            pg.evaluate('document.fonts.ready')
            o=pg.evaluate('(()=>{const m=document.querySelector(".mid"),k=[...m.children];return [Math.round(k[0].getBoundingClientRect().top),Math.round(k.at(-1).getBoundingClientRect().bottom),document.documentElement.scrollWidth,Math.round(document.querySelector(".src").getBoundingClientRect().top)]})()')
            if o[0]<140 or o[1]>(o[3]-8 if src else 1130) or o[2]>1080: print('CHECK',n,i,o)
            pg.screenshot(path=f'{R}/post-{n}/slide-{i:02}.jpg',type='jpeg',quality=93)
    b.close()
