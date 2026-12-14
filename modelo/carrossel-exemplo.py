import re
from playwright.sync_api import sync_playwright
import os
R='/home/claude/posts-para-instagran/semana-2026-12-14'
N='#01184a'; V='#fd0002'
def ig(sz,c=V): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2"><rect x="2" y="2" width="20" height="20" rx="5.5"/><circle cx="12" cy="12" r="4.6"/><circle cx="17.6" cy="6.4" r="1.4" fill="{c}" stroke="none"/></svg>'
def cta(k,t,extra):
    return f'<div class="k">{k}</div><h2>{t}</h2><div class="ig">{ig(84)}<span>@ghisielvis</span></div>{extra}'
def li(*a): return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def row(a,b): return f'<div class="row"><span>{a}</span><b>{b}</b></div>'

P1=[
('<div class="k">Balanço do imóvel · 2026</div><h1>Juros e preços: <em>como o mercado fecha o ano</em></h1><div class="pill">Para quem vai comprar ou vender em 2027</div>',''),
('<div class="k">Juros</div><h2>A Selic caiu, mas <em>parou em 13,75%</em></h2><div class="big"><span style="color:#8a8a8a">15%</span> → <em>13,75%</em></div><div class="lab">ao ano: do início de 2026 até agora</div><p>Foram cinco cortes entre março e setembro. Em novembro e em 9 de dezembro, o Copom manteve a taxa.</p>','Fontes: Suno (09/12/2026) e Revista Empreende (10/12/2026).'),
('<div class="k">Preços de venda no Brasil</div><h2>Imóveis subiram <em>perto da inflação</em></h2>'+row('Imóveis (FipeZap)','<em>5,17%</em>')+row('Inflação (IPCA)','4,82%')+'<p style="margin-top:36px">Variação em 12 meses, até novembro. No mês, os imóveis subiram 0,32%, menos que em outubro (0,48%).</p>','Fontes: Índice FipeZap, venda residencial, nov/2026 (56 cidades, preços de anúncios); IBGE, IPCA de nov/2026.'),
('<div class="k">E no Paraná?</div><h2>Cada cidade anda <em>num ritmo</em></h2>'+row('São José dos Pinhais','<em>+10,67%</em>')+row('Londrina','<em>+5,23%</em>')+row('Curitiba','−1,06%')+'<div class="box">Francisco Beltrão não faz parte do índice. Aqui, o melhor caminho é comparar imóveis parecidos, no mesmo bairro.</div>','Preços de venda residencial em 12 meses, até novembro/2026. Fonte: Índice FipeZap.'),
('<div class="k">Financiamento</div><h2>A Caixa <em>estuda</em> subir os juros</h2>'+li('A informação é da vice-presidente de Habitação do banco, em 13 de novembro.','Na ocasião, não houve anúncio de percentual nem de data.','A Selic parada não garante que a taxa oferecida pelo banco continue igual.')+'<div class="box">Vai financiar? Confirme a taxa do dia antes de fechar negócio.</div>','Fonte: NC News (17/11/2026).'),
('<div class="k">Na prática, para 2027</div><h2>O que fazer <em>agora</em></h2><p><b>Vai comprar</b></p>'+li('Simule em mais de um banco.','Compare o custo total, não só a taxa de juros.')+'<p style="margin-top:30px"><b>Vai vender</b></p>'+li('Defina o preço com base em imóveis comparáveis.','Deixe a documentação em dia.'),''),
(cta('Vai comprar ou vender em 2027?','Vamos conversar sobre <em>o seu imóvel?</em>','<div class="pill">Siga e salve este post</div>'),''),
]
P2=[
('<div class="k">Vai vender um imóvel?</div><h1>Nem sempre se paga <em>imposto sobre o lucro</em></h1><div class="pill">Veja quando a lei dá isenção</div>',''),
('<div class="k">Entenda primeiro</div><h2>O que é <em>ganho de capital</em></h2><p>É o lucro na venda: a diferença entre o valor de venda e o custo de compra do imóvel.</p><div class="big" style="margin-top:30px"><em>15%</em></div><div class="lab">é o imposto sobre ganhos de até R$ 5 milhões.<br>Acima disso, a alíquota sobe até 22,5%.</div><p>Vale para pessoa física. E há isenções.</p>','Fontes: Lei 13.259/2016 e Receita Federal.'),
('<div class="k">Isenção 1</div><h2>Seu <em>único imóvel</em></h2><div class="big">até <em>R$ 440 mil</em></div><div class="lab">de valor de venda</div>'+li('Precisa ser o único imóvel que você tem.','Sem ter vendido outro imóvel nos últimos 5 anos.','Se há mais de um dono, o limite vale para a parte de cada um. Casal em comunhão tem regra própria.'),'Fonte: Receita Federal, operações não sujeitas ao imposto sobre ganho de capital.'),
('<div class="k">Isenção 2</div><h2>Vendeu e comprou <em>outra moradia</em></h2><div class="big"><em>180 dias</em></div><div class="lab">para aplicar o dinheiro em imóvel residencial no Brasil</div>'+li('Vale para a venda de imóvel residencial.','Também vale para quitar financiamento de moradia que você já tem.','Só pode ser usada uma vez a cada 5 anos.','Se usar só parte do dinheiro, o imposto é proporcional ao restante.'),'Fontes: Receita Federal; Lei 11.196/2005, art. 39; IN RFB 2.070/2022.'),
('<div class="k">Atenção</div><h2>Os 180 dias <em>não valem</em> para tudo</h2>'+li('Venda ou compra de <b>terreno</b>.','Usar o dinheiro para <b>construir</b> outro imóvel.','Usar o dinheiro em <b>reforma ou benfeitoria</b>.','Comprar somente <b>vaga de garagem</b> ou box.')+'<div class="box">O prazo conta a partir do contrato de venda. Planeje antes de assinar.</div>','Fonte: Receita Federal.'),
('<div class="k">Outros casos</div><h2>Também vale <em>saber</em></h2>'+li('Imóvel comprado <b>até 1969</b>: não há imposto sobre o ganho.','Venda de <b>até R$ 35 mil</b> no mês, somando bens do mesmo tipo: isenta.')+'<div class="box"><b>Deu imposto a pagar?</b><br>Calcule no programa GCAP, da Receita. Em regra, o pagamento vence no último dia útil do mês seguinte ao recebimento.</div>','Fonte: Receita Federal.'),
(cta('Antes de vender','Quer saber quanto vale <em>o seu imóvel?</em>','<p style="margin-top:40px">Conte com uma avaliação de mercado em Francisco Beltrão. Sobre o imposto, confirme o seu caso com um contador.</p><div class="pill" style="margin-top:14px">Siga e salve este post</div>'),''),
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
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for n,S in ((1,P1),(2,P2)):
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
from PIL import Image as I
for n in (1,2):
    W=I.new('RGB',(2160,1350),'#777')
    for i in range(7):
        W.paste(I.open(f'{R}/post-{n}/slide-{i+1:02}.jpg').resize((540,675)),((i%4)*540,(i//4)*675))
    W.save(os.path.dirname(os.path.abspath(__file__))+f'/sheet{n}.jpg',quality=90)
