import re
from playwright.sync_api import sync_playwright
import os
R='/home/claude/posts-para-instagran/semana-2026-12-14'
N='#01184a'; V='#fd0002'
def ig(sz,c=V): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2"><rect x="2" y="2" width="20" height="20" rx="5.5"/><circle cx="12" cy="12" r="4.6"/><circle cx="17.6" cy="6.4" r="1.4" fill="{c}" stroke="none"/></svg>'
def cta(k,t,extra):
    return f'<div class="k">{k}</div><h2>{t}</h2><div class="ig">{ig(84)}<span>@ghisielvis</span></div>{extra}'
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

S=[(2,'Vai vender um imóvel?','Nem sempre se paga','imposto sobre o lucro'),
   (1,'Balanço do imóvel · 2026','Juros e preços:','como o mercado fecha o ano')]
extra=".mid{top:250px;bottom:330px}.line{bottom:300px}.ft{bottom:200px}.top{height:30px}h1{font-size:86px}h1 em{font-size:104px}"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for n,k,a,c in S:
        rings=ring(-70,330,(230,285,345),'a')+ring(1170,1420,(215,265,320),'b')
        m=f'<div class="brand">{ig(72)}<span>@ghisielvis</span></div><div class="k">{k}</div><h1>{a} <em>{c}</em></h1><div class="pillw"><div class="pill">Veja o post completo no feed</div><div class="arr">↗</div></div><div class="bar"></div>'
        ft=f'<div class="line"></div><div class="ft"><div>Compra | Venda |<br>Avaliação de imóveis</div>{ig(52,N)}<div>Corretor de imóveis<br>em Francisco Beltrão</div></div>'
        pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{CSS.replace("height:1350px","height:1920px")}{extra}</style><svg class="rg" width="1080" height="1920">{rings}</svg><div class="top"></div><div class="mid">{m}</div>{ft}')
        pg.evaluate('document.fonts.ready')
        pg.screenshot(path=f'{R}/story-{n}.jpg',type='jpeg',quality=93)
    b.close()
from PIL import Image
W=Image.new('RGB',(1080,960),'#777')
for i,n in enumerate((2,1)):
    W.paste(Image.open(f'{R}/story-{n}.jpg').resize((540,960)),(i*540,0))
W.save('/tmp/claude-0/-home-claude-posts-para-instagran/ad175097-e01b-5fe2-bc7e-f86d53886c9e/scratchpad/previa stories.jpg',quality=92)
