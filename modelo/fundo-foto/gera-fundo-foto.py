# Padrao visual com foto de fundo (31/12/2026). Uso: python3 gera-fundo-foto.py <pasta-assets> <pasta-saida>
import sys,os,subprocess
from PIL import Image
A=os.path.abspath(sys.argv[1]);O=os.path.abspath(sys.argv[2]);os.makedirs(O,exist_ok=True)
N='#01184a';V='#fd0002'
def ig(s,c):return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2"><rect x="2" y="2" width="20" height="20" rx="5.5"/><circle cx="12" cy="12" r="4.6"/><circle cx="17.6" cy="6.4" r="1.4" fill="{c}" stroke="none"/></svg>'
def base(w,h,foto,pos,body,forca=1,top=70):
    return f'''<meta charset=utf8><style>
@font-face{{font-family:M;src:url(file://{A}/montserrat.woff2);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:#020a1f;color:#fff;font-family:M}}
.f{{position:absolute;inset:0;background:url(file://{A}/{foto}) {pos};background-size:cover;filter:brightness(1.12) saturate(.9)}}
.v{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(1,10,36,{.86*forca}) 0%,rgba(1,10,36,{.5*forca}) 50%,rgba(1,10,36,{.08*forca}) 100%),linear-gradient(180deg,rgba(1,10,36,.5) 0%,rgba(1,10,36,.05) 38%,rgba(1,8,28,.35) 65%,rgba(1,8,28,.97) 88%)}}
.t{{position:absolute;top:0;left:0;right:0;height:26px;background:linear-gradient(90deg,{N} 50%,{V} 50%)}}
.h{{position:absolute;top:{top}px;left:70px;display:flex;align-items:center;gap:16px;font-size:44px;font-weight:800;letter-spacing:-1px}}
.r{{position:absolute;left:70px;right:70px;bottom:36px;height:112px;border-top:2px solid rgba(255,255,255,.75);padding-top:14px;display:flex;justify-content:space-between;align-items:center;font-size:21px;line-height:1.4;font-weight:400}}
.r div:last-child{{text-align:right}}
.x{{position:absolute;left:70px}}
.k{{font-size:27px;font-weight:600;letter-spacing:4px;text-transform:uppercase;margin-bottom:22px}}
.l{{font-size:84px;font-weight:300;letter-spacing:-3.5px;line-height:1.04}} .l b{{font-weight:800}} em{{font-style:normal;color:{V};font-weight:800}}
.bar{{width:420px;height:10px;background:linear-gradient(90deg,{V} 50%,#fff 50%)}}
.c{{border:2.5px solid #fff;border-radius:44px;height:76px;width:300px;display:flex;align-items:center;padding-left:36px;font-size:32px;font-weight:600;margin-bottom:18px;background:rgba(1,14,48,.55)}}
.n{{position:absolute;right:70px;top:{top+8}px;font-size:24px;font-weight:600;opacity:.85}}
.e{{position:absolute;right:-70px}}
</style><div class=f></div><div class=v></div>{body}<div class=t></div>
<div class=h>{ig(50,V)}@ghisielvis</div>
<div class=r><div>COMPRA | VENDA |<br>AVALIAÇÃO DE IMÓVEIS</div>{ig(46,'#fff')}<div>CORRETOR DE IMÓVEIS<br>EM FRANCISCO BELTRÃO<br>CRECI F-28244</div></div>'''
def sai(nome,w,h,html):
    p=f'/tmp/_{nome}.html';open(p,'w').write(html);png=f'/tmp/_{nome}.png'
    subprocess.run(['google-chrome','--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars',f'--window-size={w},{h}','--virtual-time-budget=3000',f'--screenshot={png}','file://'+p],check=True,capture_output=True)
    Image.open(png).convert('RGB').crop((0,0,w,h)).save(f'{O}/{nome}.jpg',quality=93,subsampling=0)
chips=''.join(f'<div class=c>{t}</div>' for t in('Comprar','Vender','Alugar','Avaliar'))
sai('feed',1080,1350,base(1080,1350,'casa-noite.jpg','60% 30%',f'''
<div class=x style="top:172px"><div class=l>O ano começou.<br><b>Qual é o seu<br>plano para</b></div><div style="font-size:232px;font-weight:900;color:{V};letter-spacing:-5px;line-height:.98;margin-left:-8px">2027?</div></div>
<img class=e src="file://{A}/elvis.png" style="bottom:147px;width:700px">
<div class=x style="top:720px">{chips}</div>
<div class=x style="top:1118px;font-size:31px;font-weight:700">Me chame no WhatsApp.</div>'''))
sai('story-com-espaco-para-enquete',1080,1920,base(1080,1920,'casa-noite.jpg','60% 30%',f'''
<div class=x style="top:350px"><div class=l>O ano começou.<br><b>Qual é o seu<br>plano para</b></div><div style="font-size:250px;font-weight:900;color:{V};letter-spacing:-6px;line-height:.98;margin-left:-8px">2027?</div></div>
<img class=e src="file://{A}/elvis.png" style="bottom:147px;width:720px">
<div class=x style="top:1640px;font-size:36px;line-height:1.3"><b>Vote na enquete</b><br>e eu te chamo.</div>''',top=250))
sai('modelo-capa',1080,1350,base(1080,1350,'casa-jardim.jpg','75% 50%',f'''<div class=n>1/7</div>
<div class=x style="top:560px"><div class=k>Minha Casa Minha Vida · 2027</div><div class=l>R$ 250 a menos</div><div style="font-size:124px;font-weight:900;color:{V};letter-spacing:-5px;line-height:1.05">na 1ª parcela*</div>
<div class=bar style="margin-top:44px"></div><div style="font-size:34px;font-weight:500;margin-top:36px">Juro menor para a classe média</div></div>
<div class=x style="top:1108px;right:70px;font-size:19px;line-height:1.4;opacity:.8">*Simulação: financiamento de R$ 300 mil em 35 anos, tabela SAC, juro de 10% para 9% ao ano, sem seguros e tarifas.</div>''',forca=.8))
linhas=''.join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid rgba(255,255,255,.3);padding:26px 0;font-size:36px"><span>{a}</span><b style="font-size:58px;font-weight:800;color:{c}">{b}</b></div>' for a,b,c in(('Com juro de 10% ao ano','R$ 3.214','#fff'),('Com juro de 9% ao ano','R$ 2.964','#fff'),('Diferença por mês','R$ 250',V)))
sai('modelo-slide-interno',1080,1350,base(1080,1350,'casa-jardim.jpg','75% 50%',f'''<div style="position:absolute;inset:0;background:rgba(1,12,42,.66)"></div><div class=n>4/7</div>
<div class=x style="top:330px;right:70px"><div class=k>1ª parcela</div><div class=l style="font-size:74px">Quanto muda<br><b>no seu bolso</b></div><div class=bar style="margin:40px 0 30px"></div>{linhas}</div>
<div class=x style="top:1108px;right:70px;font-size:19px;line-height:1.4;opacity:.8">Simulação: financiamento de R$ 300 mil em 35 anos, tabela SAC, sem seguros e tarifas.</div>'''))
