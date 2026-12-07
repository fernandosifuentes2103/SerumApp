import html
E=html.escape
# ---------- questions: (id, topic, text, who) ----------
Q={}
A={}
def q(key,text,who):
    Q.setdefault(key,[]).append((text,who))
def a(key,text):
    A.setdefault(key,[]).append(text)
a('transito','Edgar lleva lo que falta llegar en un Excel y en Sisgeco queda como ingreso negativo.')
q('transito','¿Ventas pregunta antes de ofrecer algo de la compra del 30? ¿Cuántas veces al mes se vendió algo que aún no llegaba?','Charo')
a('kardex','El −5 kg puede ser una venta antes del ingreso o un error al ingresar.')
a('kardex','El registro de inventario se presenta a SUNAT todos los meses.')
q('kardex','¿Sale tal cual de Sisgeco o Rocío lo arma aparte? ¿Cuántos saldos negativos hubo en el año?','Rocío')
a('doble','Nubefact: S/ 750 al año; sí baja las ventas en lote.')
q('doble','¿Sisgeco puede importar ese Excel de Nubefact, para no digitar venta por venta?','Rocío')
a('espacio','Se venden 8 a 10 t por semana: 32 a 40 t al mes, casi lo mismo que se compra.')
a('espacio','En el almacén caben unas 70 t.')
q('espacio','¿Cuántas toneladas hay hoy en el almacén?','Edgar')
a('c1','Los camiones no tienen horario fijo; llegan mayormente al mediodía.')
q('c3','Los S/ 3,000 de la licencia: ¿qué incluyen? ¿Hay cotización escrita?','Tú (vas a preguntar)')
a('c3','Sisgeco está instalado en 2 PC de contabilidad.')
q('c8','Hornos y lentes: marca, modelo, cantidad, estado, costo y precio mínimo de remate. Fotos.','Edgar')
a('sistemas','La contabilidad todavía no está enlazada con Siscont.')
a('sistemas','Sisgeco está en 2 PC de contabilidad.')
q('web','¿Quién hizo la web y quién tiene el usuario y la clave del panel?','Tú (vas a preguntar)')
a('web','Hoy se usa el WhatsApp de Charo. Hay recojo en oficina y entrega al cliente.')
q('web','¿Se publican precios o "consultar"? ¿Aceptas tener LinkedIn y publicar?','Fernando')
a('roles','A Wilson lo cubren Edgar y Diego (Soldexa).')
q('roles','Estudio de tiempos con Edgar: cuánto recibe, despacha y registra al día.','Edgar, durante el piloto')
a('comu','El pedido le llega al almacén con la guía.')
a('comu','Hay correos de la empresa para quienes los necesitan.')
a('metas','No hay vendedores: venden Charo y Fernando.')
q('equipo','¿Cuántos despachos equivocados hubo el último mes y cuánto costó cada uno?','Tú (vas a preguntar)')
a('integ','Sí: en Sisgeco se puede buscar el artículo escaneando el código.')
q('piloto','¿Quién lleva el celular de la oficina durante el piloto y quién opera la app: Edgar o Faustino?','Lo conversamos')

def qbox(key,wide=False):
    items=Q.get(key,[]); ans=A.get(key,[])
    out=''
    if ans: out+='<div class="q ok"><b>Ya respondido</b><ul>'+''.join(f'<li>{E(t)}</li>' for t in ans)+'</ul></div>'
    if not items: return out
    lis=''.join(f'<li>{E(t)}<span class="who">{"Confirmar: ¿lo respondes tú?" if w=="Fernando" else (E(w) if (" " in w) else "Confirmar: ¿lo responde "+E(w)+", o tú?")}</span></li>' for t,w in items)
    qb=f'<div class="q"><b>Falta saber</b><ul>{lis}</ul></div>'
    return f'<div class="qrow">{out}{qb}</div>' if (wide and out) else out+qb

pages=[]
def page(body,cls=''):
    pages.append(f'<section class="pg {cls}">{body}<div class="num">{len(pages)+1}</div></section>')

# 1 portada
page('''<div class="stripe"></div>
<div style="margin-top:22mm"><p class="kick">Diciembre 2026 · para el gerente general</p>
<h1>El almacén, en simple</h1>
<p class="big">Dónde se traban las cosas y distintas formas de destrabarlas</p></div>
<div class="kpis"><div><b>~500</b><span>códigos propios</span></div><div><b>1</b><span>persona en almacén</span></div><div><b>4</b><span>revisiones a ojo antes de que salga un pedido</span></div><div><b>2–3</b><span>conteos físicos al año</span></div></div>
<p class="note" style="margin-top:auto">Primera parte: cómo funciona hoy, con flujos y gráficos. Segunda parte: cada cuello de botella con formas de mejorarlo, de la más barata a la más cara. Las preguntas que faltan están en amarillo, en la página de su tema.</p>''','cover')

# 2 flujo hoy
def box(x,y,w,h,t1,t2,pin=None):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="var(--bg)" stroke="var(--ink)" stroke-width="3"/>'
    s+=f'<text x="{x+18}" y="{y+46}" class="t1">{E(t1)}</text>'
    for k,l in enumerate(t2.split('|')): s+=f'<text x="{x+18}" y="{y+82+k*30}" class="t2">{E(l)}</text>'
    if pin: s+=f'<circle cx="{x+w-6}" cy="{y+6}" r="24" fill="var(--red)"/><text x="{x+w-6}" y="{y+15}" text-anchor="middle" class="pin">{pin}</text>'
    return s
svg=f'''<svg viewBox="0 0 1200 600" class="fig" role="img" aria-label="Flujo actual de un producto, con los puntos donde falla marcados en rojo">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--ink)"/></marker></defs>
{box(10,30,265,150,"Llega el camión","con la guía")}
{box(315,30,265,150,"Se cuentan cajas","no se revisa|código ni diámetro","1")}
{box(620,30,265,150,"Código a mano","de fábrica al|código propio","2")}
{box(925,30,265,150,"Se guarda","donde haya|espacio","4")}
{box(925,250,265,150,"Se vende","factura en|Nubefact")}
{box(620,250,265,150,"Se despacha","4 revisiones|a ojo","5")}
{box(315,250,265,150,"Cliente","a veces recibe|otro diámetro")}
<g stroke="var(--ink)" stroke-width="4" fill="none" marker-end="url(#ar)"><path d="M275,105H311"/><path d="M580,105H616"/><path d="M885,105H921"/><path d="M1057,180V246"/><path d="M925,325H889"/><path d="M620,325H584"/></g>
<rect x="10" y="450" width="1180" height="120" rx="14" fill="var(--redT)" stroke="var(--red)" stroke-width="3" stroke-dasharray="10 8"/>
<text x="40" y="500" class="t1">Sisgeco: Edgar escribe ingresos y salidas días después</text>
<text x="40" y="540" class="t2">las ventas ya estaban en Nubefact: se escriben dos veces</text>
<circle cx="1184" cy="456" r="24" fill="var(--red)"/><text x="1184" y="465" text-anchor="middle" class="pin">3</text>
<g stroke="var(--red)" stroke-width="3" fill="none" stroke-dasharray="8 6" marker-end="url(#ar)"><path d="M580,165C602,200 600,400 600,446"/><path d="M1057,400V446"/></g>
</svg>'''
page(f'<h2>Así camina hoy un producto</h2><p class="lead">Los círculos rojos son los puntos donde nacen los errores de diámetro y cantidad.</p>{svg}')

# 3 dos stocks
X0,X1,Y0,Y1=110,1150,430,70
dx=lambda d:X0+(X1-X0)*d/18
ty=lambda t:Y0-(Y0-Y1)*t/50
base=6;tot=40
days=[5,6,7,8,9,10,11,12,13,14,15,16]
lv=[base+tot*(i+1)/12 for i in range(12)]
sis=f"M{dx(0)},{ty(base)} H{dx(4)} V{ty(base+tot)} H{dx(18)}"
ph=f"M{dx(0)},{ty(base)} H{dx(5)}"+''.join(f" V{ty(lv[i]):.1f} H{(dx(days[i+1]) if i<11 else dx(18)):.1f}" for i in range(12))
pts=[(dx(16),ty(lv[11]))]
for i in range(11,-1,-1):
    pts.append((dx(days[i]),ty(lv[i])));pts.append((dx(days[i]),ty(lv[i-1] if i>0 else base)))
pts.append((dx(4),ty(base)))
gap=f"M{dx(4):.1f},{ty(base+tot):.1f} L{dx(16):.1f},{ty(base+tot):.1f} "+' '.join(f"L{x:.1f},{y:.1f}" for x,y in pts)+" Z"
ticks=''.join(f'<text x="{dx(d):.0f}" y="{Y0+40}" text-anchor="middle" class="t2">{l}</text>' for d,l in [(0,'26 ene'),(4,'30 ene'),(10,'5 feb'),(16,'11 feb')])
svg=f'''<svg viewBox="0 0 1200 490" class="fig" role="img" aria-label="Sisgeco suma la compra completa el 30; lo físico sube camión por camión durante 10 a 12 días; la diferencia es mercadería en tránsito">
<path d="{gap}" fill="var(--yelT)"/>
<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="var(--line)" stroke-width="3"/>{ticks}
<path d="{sis}" fill="none" stroke="var(--blu)" stroke-width="7"/><path d="{ph}" fill="none" stroke="var(--ink)" stroke-width="7"/>
<line x1="110" y1="22" x2="160" y2="22" stroke="var(--blu)" stroke-width="7"/><text x="172" y="32" class="t1" fill="var(--blu)">Sisgeco: suma toda la factura el 30</text>
<line x1="110" y1="66" x2="160" y2="66" stroke="var(--ink)" stroke-width="7"/><text x="172" y="76" class="t1">Lo que de verdad hay en el almacén</text>
<text x="{dx(5.4):.0f}" y="{ty(base+31):.0f}" class="t1" fill="#6b5000">En tránsito</text>
<text x="{dx(5.4):.0f}" y="{ty(base+31)+34:.0f}" class="t2">pagado, aún no llega</text>
<text x="{dx(5.2):.0f}" y="{ty(base)+34:.0f}" class="t2">cada escalón = un camión de 3 a 4 t</text>
</svg>'''
page(f'''<h2>Sisgeco mezcla dos stocks</h2><p class="lead">La compra a Soldexa (35 a 40 t) se factura el 30 y entra completa a Sisgeco. Pero llega en camiones durante 10 a 12 días. Ventas ve el número de arriba y a veces vende lo que aún no llega.</p>
<div class="row"><div style="flex:2.1">{svg}</div><div style="flex:1">{qbox('transito')}</div></div>''')

# 4 kardex waterfall
sc=lambda v:420-v*(360/9500)
bars=[('Inicio 1 ene',0,4795,'var(--mut)','4,795'),('Ventas 5–23 ene',4795,-5,'var(--red)','−4,800'),('Compra del 30',-5,8995,'var(--blu)','+9,000'),('Saldo 31 ene',0,8995,'var(--ink)','8,995')]
g=''
for k,(lab,a,b,c,val) in enumerate(bars):
    x=80+k*270;top=sc(max(a,b));bot=sc(min(a,b));h=max(bot-top,4)
    g+=f'<rect x="{x}" y="{top:.1f}" width="170" height="{h:.1f}" fill="{c}" rx="6"/><text x="{x+85}" y="{top-14:.1f}" text-anchor="middle" class="t1">{val}</text><text x="{x+85}" y="545" text-anchor="middle" class="t2">{lab}</text>'
svg=f'''<svg viewBox="0 0 1180 570" class="fig" role="img" aria-label="Kardex del artículo 1001 en enero: 4,795 kg iniciales, ventas por 4,800 kg dejan el saldo en menos 5 kg el 23 de enero, la compra del 30 suma 9,000 kg y el saldo final es 8,995 kg">
<line x1="60" y1="{sc(0)}" x2="1160" y2="{sc(0)}" stroke="var(--ink)" stroke-width="3"/>{g}
<circle cx="435" cy="{sc(0)+2:.0f}" r="30" fill="none" stroke="var(--ink)" stroke-width="5"/><text x="300" y="{sc(0)+70:.0f}" class="t1" fill="var(--red)">↑ saldo −5 kg el 23/01</text>
</svg>'''
page(f'''<h2>Lo que muestra el Kardex: Punto Azul 1/8 (código 1001), enero</h2><p class="lead">El saldo bajó a −5 kg: o se vendió antes de registrar el ingreso, o hubo un error al ingresar. Con la compra del 30 se tapó solo, y este registro va a SUNAT cada mes.</p>
<div class="row"><div style="flex:2">{svg}</div><div style="flex:1">{qbox('kardex')}</div></div>''')

# 5 doble digitación
page(f'''<h2>Las ventas se escriben dos veces</h2><p class="lead">Sisgeco solo emite facturas con Close 2 U o The Factory HKA. Como se factura en Nubefact, Edgar vuelve a escribir cada salida.</p>
<div class="cmp"><div class="bad"><h3>Hoy</h3><div class="flow"><span>Daniel factura en Nubefact</span><i>→</i><span>Edgar copia la factura a Sisgeco, días después</span><i>→</i><span>Kardex atrasado</span></div><p><b>2 veces</b> se escribe lo mismo</p></div>
<div class="good"><h3>Conectado</h3><div class="flow"><span>Se factura una vez</span><i>→</i><span>El stock baja solo</span><i>→</i><span>Kardex al día</span></div><p><b>1 vez</b> y nadie copia</p></div></div>
{qbox('doble',True)}''')

# 6 espacio / cobertura
svg=f'''<svg viewBox="0 0 1180 300" class="fig" role="img" aria-label="Código 1001: se vendieron 4,800 kg en enero y quedaron 8,995 kg al 31 de enero, casi dos meses de venta guardados">
<text x="0" y="60" class="t1">1001: venta enero</text><rect x="330" y="20" width="{4800/9000*780:.0f}" height="60" rx="8" fill="var(--mut)"/><text x="{340+4800/9000*780:.0f}" y="62" class="t1">4,800 kg</text>
<text x="0" y="170" class="t1">1001: stock 31 ene</text><rect x="330" y="130" width="{8995/9000*780:.0f}" height="60" rx="8" fill="var(--blu)"/><text x="1100" y="172" text-anchor="end" class="t1" fill="#fff">8,995 kg</text>
<line x1="{330+4800/9000*780:.0f}" y1="10" x2="{330+4800/9000*780:.0f}" y2="210" stroke="var(--red)" stroke-width="4" stroke-dasharray="10 8"/>
<text x="330" y="260" class="t1" fill="var(--red)">≈ 1.9 meses de venta guardados en este producto</text>
</svg>'''
cap=f'''<svg viewBox="0 0 1180 250" class="fig" role="img" aria-label="Capacidad del almacén 70 t; se compran 35 a 40 t y se venden 32 a 40 t al mes">
<text x="0" y="50" class="t1">Cabe en el almacén</text><rect x="330" y="15" width="780" height="54" rx="8" fill="none" stroke="var(--ink)" stroke-width="3"/><text x="1090" y="52" text-anchor="end" class="t1">70 t</text>
<text x="0" y="130" class="t1">Compra al mes</text><rect x="330" y="95" width="{35/70*780:.0f}" height="54" rx="8" fill="var(--blu)"/><rect x="{330+35/70*780:.0f}" y="95" width="{5/70*780:.0f}" height="54" fill="var(--blu)" opacity=".45"/><text x="{345+40/70*780:.0f}" y="132" class="t1">35–40 t</text>
<text x="0" y="210" class="t1">Venta al mes</text><rect x="330" y="175" width="{32/70*780:.0f}" height="54" rx="8" fill="var(--mut)"/><rect x="{330+32/70*780:.0f}" y="175" width="{8/70*780:.0f}" height="54" fill="var(--mut)" opacity=".45"/><text x="{345+40/70*780:.0f}" y="212" class="t1">32–40 t</text>
</svg>'''
page(f'''<h2>En total se vende lo que se compra; el problema es la mezcla</h2><p class="lead">Venta de 8 a 10 t por semana y compra de 35 a 40 t al mes van casi parejas. Pero el almacén cabe 70 t: unos dos meses de compra. Si un producto se acumula, como el 1001, quita espacio a otros.</p>
<div class="row"><div style="flex:2">{cap}{svg}</div><div style="flex:1">{qbox('espacio')}</div></div>''')


F=['Vende','Cobra','Factura','Recibe','Registra','Despacha','Maneja','Contab.','Admin']
P=[('Fernando','Gerente',['Vende'],'Vende; equivalencias solo en su memoria'),
('Charo','Comercial',['Vende','Cobra'],'Vende, cobra, WhatsApp personal = de la empresa'),
('Génesis','Asistente',['Vende'],''),
('Daniel','Facturación',['Factura'],''),
('Edgar','Inventario',['Recibe','Registra','Despacha','Maneja'],'Recibe, registra, despacha y cubre a Wilson'),
('Faustino','Almacén',['Despacha'],''),
('Rolo','Chofer',['Despacha','Maneja'],'Verifica su propia carga'),
('Wilson','No disponible',['Maneja'],'Lo cubren Edgar y Diego (Soldexa)'),
('Rocío','Contadora',['Contab.'],''),
('Rudy','Asistente contable',['Contab.','Admin'],'Tres funciones a la vez')]
hd=''.join(f'<th class="rc">{E(f)}</th>' for f in F)
body=''
for n,r,fs,warn in P:
    cells=''.join(f'<td class="rc">{"<i></i>" if f in fs else ""}</td>' for f in F)
    body+=f'<tr class="{"warn" if warn else ""}"><td><b>{E(n)}</b><small>{E(r)}</small></td>{cells}<td class="wn">{E(warn)}</td></tr>'
page(f"""<h2>Quién hace qué: roles mezclados</h2><p class="lead">Si la misma persona hace y controla, los errores no saltan. En rojo: funciones que conviene separar.</p>
<table class="rolesT"><colgroup><col style="width:38mm">{"".join("<col style='width:19.5mm'>" for _ in F)}<col></colgroup><thead><tr><th></th>{hd}<th>Por qué importa</th></tr></thead><tbody>{body}</tbody></table>""")

import math
nodes=[('Charo',0),('Génesis',1),('Daniel',2),('Edgar',3),('Faustino',4),('Rolo',5)]
def pos(cx,cy,r,i): a=-math.pi/2+i*2*math.pi/6; return cx+r*math.cos(a),cy+r*math.sin(a)
L=[(0,3,'c'),(0,4,'w'),(1,2,'p'),(1,4,'c'),(2,3,'p'),(2,5,'w'),(0,2,'w'),(3,5,'p'),(4,5,'w'),(1,3,'w'),(0,5,'p'),(2,4,'c')]
sty={'c':'stroke="var(--blu)" stroke-width="5"','p':'stroke="var(--red)" stroke-width="5" stroke-dasharray="14 9"','w':'stroke="var(--grn)" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round"'}
left=''.join(f'<line x1="{pos(260,300,190,a)[0]:.0f}" y1="{pos(260,300,190,a)[1]:.0f}" x2="{pos(260,300,190,b)[0]:.0f}" y2="{pos(260,300,190,b)[1]:.0f}" {sty[t]}/>' for a,b,t in L)
right=''.join(f'<line x1="900" y1="300" x2="{pos(900,300,190,i)[0]:.0f}" y2="{pos(900,300,190,i)[1]:.0f}" stroke="var(--ink)" stroke-width="5"/>' for _,i in nodes)
def nd(cx,cy):
    out=''
    for n,i in nodes:
        x,y=pos(cx,cy,190,i)
        out+=f'<rect x="{x-78:.0f}" y="{y-30:.0f}" width="156" height="60" rx="30" fill="var(--bg)" stroke="var(--ink)" stroke-width="3"/><text x="{x:.0f}" y="{y+10:.0f}" text-anchor="middle" class="t1">{n}</text>'
    return out
svg=f"""<svg viewBox="0 0 1180 560" class="fig" role="img" aria-label="Hoy: las personas se comunican por correo, en persona y por WhatsApp personal, con líneas cruzadas y sin registro. Ideal: todos conectados a un canal único con registro.">
{left}{right}<circle cx="900" cy="300" r="78" fill="var(--yel)" stroke="var(--ink)" stroke-width="3"/><text x="900" y="292" text-anchor="middle" class="t1" fill="#15181b">Canal</text><text x="900" y="324" text-anchor="middle" class="t1" fill="#15181b">único</text>
{nd(260,300)}{nd(900,300)}
<text x="260" y="40" text-anchor="middle" class="t1">Hoy</text><text x="900" y="40" text-anchor="middle" class="t1">Ordenado</text>
<g class="t2"><line x1="40" y1="540" x2="100" y2="540" {sty['c']}/><text x="110" y="548" class="t2">correo</text><line x1="230" y1="540" x2="290" y2="540" {sty['p']}/><text x="300" y="548" class="t2">subir y bajar en persona</text><line x1="700" y1="540" x2="760" y2="540" {sty['w']}/><text x="770" y="548" class="t2">WhatsApp personal</text></g>
</svg>"""
page(f"""<h2>Cómo se comunica hoy el equipo</h2><p class="lead">El pedido baja al almacén con la guía. Lo demás va por correo, en persona o por WhatsApp personal, y los clientes escriben al celular de Charo. No queda registro de quién pidió qué ni cuándo.</p>
<div class="row"><div style="flex:2.1">{svg}<div class="rec" style="font-size:15.5pt;padding:3mm 4mm"><b>¿Hace falta Slack?</b> Por ahora no: la mitad del equipo no está frente a una computadora y todos ya usan WhatsApp. Falta que cada pedido quede registrado con su estado. Slack Pro costaría unos US$ 870 a 1,050 al año para 10 personas.</div></div><div style="flex:1">{qbox('comu')}</div></div>""")

# 7 comparativa
rows=[('Recepción','Se cuentan cajas','Cada caja se escanea contra la guía'),('Código','Escrito a mano','Sticker con QR impreso'),('Ubicación','Hay que buscar','Cada producto tiene su lugar en la app'),('Despacho','4 revisiones a ojo','El celular avisa "ALTO" si no es el pedido'),('Stock','Días de atraso y mezcla lo que no llegó','Almacén y tránsito separados, al día'),('Conteo','2 a 3 veces al año','Productos clave cada semana'),('Comunicación','Correo, en persona, WhatsApp personal','Un canal por proceso, con registro')]
tr=''.join(f'<tr><td>{E(a)}</td><td class="x">✗ {E(b)}</td><td class="v">✓ {E(c)}</td></tr>' for a,b,c in rows)
page(f'<h2>Hoy y con el piloto, lado a lado</h2><table class="cmpT"><thead><tr><th></th><th>Hoy</th><th>Con el piloto</th></tr></thead><tbody>{tr}</tbody></table><p class="note">El piloto corre en paralelo: Sisgeco y el proceso oficial no cambian mientras se prueba.</p>')

# 8 mapa
C=[('Recepción por cajas','No se revisa código ni diámetro'),('Código escrito a mano','De fábrica a propio, de memoria'),('Sisgeco tarde y doble','Se copia lo que ya está en Nubefact'),('Sin ubicaciones','Diámetros parecidos juntos'),('4 revisiones a ojo','Si uno se confía, todos fallan'),('Conteo 2–3 veces al año','Las diferencias aparecen meses después'),('Tránsito invisible','Se vende lo que no llegó'),('Compra grande, stock parado','Sin espacio; hornos y lentes quietos'),('Roles mezclados','Quien hace también controla'),('Sin canal interno','Correo, en persona, WhatsApp personal')]
cards=''.join(f'<div class="mc"><span class="p">{i+1}</span><b>{E(a)}</b><span>{E(b)}</span></div>' for i,(a,b) in enumerate(C))
page(f'<p class="kick">Segunda parte</p><h2>Los 10 cuellos de botella</h2><p class="lead">Cada uno tiene formas de mejorarlo sin gastar, con gasto bajo o con inversión. Se puede empezar por las que no cuestan.</p><div class="map">{cards}</div>')

# 9-12 cuellos 2 por página
D=[
('Recepción por cajas','Se cuentan cajas; no se revisa código ni diámetro de cada línea.',
 'Contar por línea con la guía en la mano: código, diámetro y cantidad. Anotar diferencias ese mismo día.',
 'Sticker QR al recibir y escanear con el celular contra la guía. Ya probado con la mini impresora.',
 'El XML del proveedor arma la recepción solo: nadie digita.','c1'),
('Código escrito a mano','El código de fábrica se traduce de memoria al código propio. Ahí nacen los cruces de diámetro.',
 'Tabla impresa de equivalencias (fábrica ↔ propio) pegada en recepción.',
 'La app guarda la equivalencia; el sticker lleva el código propio en QR.',
 'Usar el código de barras del fabricante cuando lo tenga.',None),
('Sisgeco tarde y doble digitación','Edgar escribe ingresos y salidas días después; las salidas ya existían en Nubefact.',
 'Regla: los productos clave se registran el mismo día.',
 'Convertir los XML de Nubefact y de proveedores a Excel e importarlos a Sisgeco, si lo permite.',
 'Que Sisgeco emita (cambiar Nubefact por un proveedor compatible) o un sistema nuevo.','c3'),
('Almacén sin ubicaciones','Se guarda donde hay espacio y los diámetros parecidos quedan juntos.',
 'Zonas por familia, diámetros separados, lo que más se vende cerca de la puerta.',
 'Rótulos de rack con QR y colores por diámetro.',
 'Estanterías nuevas cuando se conozca el espacio real.',None),
('Cuatro revisiones a ojo','Facturador, almacén, carga y chofer revisan a ojo. Si uno se confía, fallan todos.',
 'Lista de verificación con código y diámetro, firmada por quien despacha.',
 'Escanear cada bulto contra el pedido: el celular avisa "ALTO" si no corresponde.',
 'Lector de códigos fijo en la zona de despacho.',None),
('Conteo 2 a 3 veces al año','Las diferencias se descubren meses después y ya no se sabe la causa.',
 'Contar cada semana los 10 productos más importantes.',
 'Contar con la app: compara con el registro y guarda la causa de cada diferencia.',
 'Conteo rotativo de todo el almacén con escáner.',None),
('Tránsito invisible','La compra del 30 entra completa a Sisgeco pero llega en 10 a 12 días. Ventas no sabe qué falta.',
 'Edgar comparte cada semana con ventas la lista de lo que falta llegar.',
 'La app separa almacén y tránsito; cada camión se registra con su guía. Ya está hecho.',
 'Stock "disponible para vender" visible para ventas en el sistema.',None),
('Compra grande y stock parado','Soldexa exige 35 a 40 t al mes, falta espacio, y hornos y lentes no se mueven.',
 'Medir meses de cobertura por producto para negociar el mínimo con Soldexa.',
 'Rematar hornos y lentes por WhatsApp, la web y clientes mineros.',
 'Más espacio o almacén externo, solo si los números lo justifican.','c8'),
('Roles mezclados','Edgar recibe, registra, despacha y cubre a Wilson; Rolo carga y verifica su carga.',
 'Que cuente otra persona: el conteo semanal no lo hace quien recibe. Ordenar qué va primero en el día.',
 'La app guarda quién hizo cada movimiento; el despacho lo verifica alguien distinto a quien lo preparó.',
 'Un apoyo en almacén para que Edgar se dedique a registrar y controlar.','roles'),
('Sin canal interno','Pedidos por correo, en persona o WhatsApp personal: no queda registro.',
 'Un grupo de WhatsApp de la empresa para pedidos a almacén, con formato fijo: cliente, código, cantidad y fecha.',
 'WhatsApp Business de la empresa para clientes, y una cola de despacho en la app que ventas y almacén ven.',
 'Sistema integrado con avisos: pedido, preparado, despachado.','comu2'),
]
def blk(i,d):
    t,qp,a,b,c,qk=d
    return f'''<div class="blk"><div class="bh"><span class="p">{i+1}</span><h3>{E(t)}</h3></div><p class="qp">{E(qp)}</p>
<div class="opts"><div class="o g"><span>Sin gastar</span>{E(a)}</div><div class="o b"><span>Gasto bajo</span>{E(b)}</div><div class="o r"><span>Inversión</span>{E(c)}</div></div>{qbox(qk,True) if qk else ''}</div>'''
for k in range(0,10,2):
    page(f'<p class="kick">Formas de mejorar · {k+1} y {k+2} de 10</p>'+blk(k,D[k])+blk(k+1,D[k+1]),'two')

# 13 sistemas
rows=[('A · Sisgeco actual + orden','Bajo','Orden, ubicaciones, conteo','Sigue la doble digitación'),
('B · Sisgeco multiusuario','S/ 7,670 + S/ 1,652 al año (lista, 10 usuarios)','Varias PC registrando','Solo deja de duplicar si Sisgeco emite: cambiar Nubefact'),
('C · Sistema nuevo en la nube','Por cotizar','Factura, stock y Kardex juntos','Migrar datos y entrenar'),
('D · App propia (la del piloto)','Sin licencia','Lee XML, escaneo, tránsito, ubicaciones','No emite facturas: siguen en Nubefact')]
tr=''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a,b,c,d in rows)
page(f'''<h2>Sistemas: cuatro caminos</h2><table class="cmpT sm"><thead><tr><th>Camino</th><th>Costo</th><th>Resuelve</th><th>Ojo</th></tr></thead><tbody>{tr}</tbody></table>
<div class="row" style="margin-top:6mm"><div class="rec" style="flex:1"><b>Recomendación:</b> A desde ya, D durante el piloto, y en enero elegir entre B y C con datos. Antes de pagar los S/ 3,000, ver qué incluyen.</div><div style="flex:1">{qbox('sistemas')}</div></div>''')


# metas
rows=[('Ventas','Toneladas y S/ por línea','Nubefact','Semanal'),('Meses de cobertura','Stock ÷ venta del mes','Sisgeco + Nubefact','Mensual'),('Stock parado','Sin venta en 6 meses','Sisgeco','Mensual'),('Exactitud','% contado donde físico = registro','App','Semanal'),('Atraso de registro','Días entre guía y Sisgeco','Sisgeco','Semanal'),('Errores de despacho','Diámetro o cantidad equivocados','App + reclamos','Semanal'),('Pedido a despacho','% entregado en la fecha prometida','App','Semanal')]
tr=''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a,b,c,d in rows)
page(f"""<h2>Cómo medir metas: una hoja por semana</h2><p class="lead">No hay vendedores (venden Charo y tú), así que las metas van por línea y por cliente, no por vendedor. Las primeras semanas del piloto dan el punto de partida.</p>
<div class="row"><div style="flex:2"><table class="cmpT sm"><thead><tr><th>Qué</th><th>Cómo se mide</th><th>De dónde sale</th><th>Cada cuánto</th></tr></thead><tbody>{tr}</tbody></table></div><div style="flex:1">{qbox('metas')}</div></div>""")
# impresora y lector
page(f"""<h2>¿Impresora grande y lector inalámbrico?</h2><p class="lead">Precios de referencia en tiendas peruanas, diciembre 2026. Se confirman al comprar.</p>
<div class="row"><div style="flex:1.3"><table class="cmpT sm"><thead><tr><th>Equipo</th><th>Para qué</th><th>Aprox.</th></tr></thead><tbody>
<tr><td>Impresora de escritorio (tipo Zebra ZD230)</td><td>Etiquetas más grandes que se leen de lejos</td><td style="white-space:nowrap">S/ 1,380–1,570</td></tr>
<tr><td>Lector inalámbrico 2D</td><td>Leer el QR sin celular. Tiene que ser 2D: el 1D no lee QR</td><td style="white-space:nowrap">S/ 220–350</td></tr>
<tr><td>Rollos</td><td>Consumible</td><td>por cotizar</td></tr>
<tr><td><b>Total</b></td><td></td><td style="white-space:nowrap"><b>≈ S/ 1,600–1,950</b></td></tr></tbody></table></div>
<div style="flex:1"><div class="rec" style="margin-top:0"><b>¿Se paga solo?</b> Beneficio al mes = despachos equivocados evitados × lo que cuesta cada uno, + horas de digitación ahorradas. El piloto mide cuántos errores hay con la mini impresora, que ya funciona. Si se compra algo antes, primero el lector: es lo que acelera recibir y despachar.</div>{qbox('equipo')}</div></div>""")
# integración
svg2="""<svg viewBox="0 0 1180 420" class="fig" role="img" aria-label="El sticker QR se lee con el lector; el lector escribe el código en la app o directo en Sisgeco, confirmado. Sisgeco exporta Excel a la app; de la app a Sisgeco depende de si Sisgeco importa.">
<defs><marker id="a3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--ink)"/></marker><marker id="a4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--grn)"/></marker><marker id="a5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--red)"/></marker></defs>
<g fill="var(--bg)" stroke="var(--ink)" stroke-width="3"><rect x="10" y="155" width="260" height="110" rx="14"/><rect x="320" y="155" width="270" height="110" rx="14"/><rect x="660" y="20" width="360" height="110" rx="14"/><rect x="660" y="290" width="360" height="110" rx="14"/></g>
<text x="30" y="203" class="t1">Sticker QR</text><text x="30" y="243" class="t2">código 1001</text>
<text x="340" y="203" class="t1">Lector</text><text x="340" y="243" class="t2">escribe el código</text>
<text x="680" y="68" class="t1">App del piloto</text><text x="680" y="108" class="t2">escaneo y conteo</text>
<text x="680" y="338" class="t1">Sisgeco</text><text x="680" y="378" class="t2">campo del artículo</text>
<g stroke="var(--ink)" stroke-width="4" fill="none" marker-end="url(#a3)"><path d="M270,210H316"/><path d="M590,195C630,195 620,75 656,75"/><path d="M590,225C630,225 620,345 656,345"/></g>
<path d="M740,288V136" stroke="var(--grn)" stroke-width="5" fill="none" marker-end="url(#a4)"/><text x="755" y="222" class="t2" fill="var(--grn)">Excel: sí</text>
<path d="M940,132V284" stroke="var(--red)" stroke-width="5" fill="none" stroke-dasharray="12 8" marker-end="url(#a5)"/><text x="955" y="222" class="t2" fill="var(--red)">¿importa?</text>
</svg>"""
page(f"""<h2>¿Se conecta con Sisgeco?</h2><p class="lead">El lector funciona como un teclado: escribe el código donde esté el cursor. Por eso sirve en la app y también directo en Sisgeco, si el QR lleva el código de Sisgeco (por ejemplo 1001).</p>
<div class="row"><div style="flex:1.8">{svg2}</div><div style="flex:1"><div class="rec" style="margin-top:0"><b>Confirmado:</b> Sisgeco busca el artículo al escanear el código. Evita elegir mal el diámetro al digitar. <b>No</b> evita registrar: alguien sigue ingresando la guía. Para que se registre solo, Sisgeco tiene que importar movimientos o emitir las facturas.</div>{qbox('integ')}</div></div>""")

# 14 ventas online
steps=['Web, WhatsApp, LinkedIn','Pedido único','Inventario al día','Factura sin copiar','Recojo en la fecha elegida']
fl=''.join(f'<span>{E(s)}</span>'+('<i>→</i>' if i<len(steps)-1 else '') for i,s in enumerate(steps))
page(f'''<h2>Vender por internet, conectado al almacén</h2><p class="lead">La web interempresas.com.pe ya existe, con unos 163 productos, pero sin precios, sin hornos ni lentes y desactualizada. El WhatsApp que se publica es el personal de Charo.</p>
<div class="flow wide">{fl}</div>
<div class="phase"><div><b>Enero · S/ 0</b>WhatsApp Business, Google, LinkedIn, liquidación</div><div><b>Feb–mar</b>Web en orden, recojo con fecha</div><div><b>Abr–jun</b>Pedidos conectados al inventario</div><div><b>2.° semestre</b>Todo conectado</div></div>
{qbox('web',True)}''')

# 15 piloto
page(f'''<h2>Antes de comprar la impresora grande</h2><p class="lead">La mini impresora ya imprime los stickers y el celular los lee. Primero hay que medir dónde está el problema; después se decide qué comprar.</p>
<div class="tl"><div><b>Jue 10 dic</b>Medio día en el almacén: ver, preguntar, fotos</div><div><b>14–18 dic</b>Elegir productos y preparar stickers</div><div><b>21 dic – 15 ene</b>Piloto en paralelo, conteo cada semana</div><div><b>18 ene</b>Decidir con números</div></div>
{qbox('piloto')}''')

css='''@page{size:A4 landscape;margin:0}
:root{--bg:#fff;--ink:#15181b;--mut:#4a5058;--line:#d9dce0;--pan:#f3f4f6;--yel:#ffcc00;--yelT:#fff4c2;--blu:#1f5eff;--bluT:#e6edff;--red:#d4361b;--redT:#fde9e4;--grn:#0f8a4f;--grnT:#e2f5ea}
*{box-sizing:border-box}
body{margin:0;background:#888;font:19pt/1.35 Barlow,system-ui,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:297mm;height:210mm;padding:12mm 16mm 12mm;background:#fff;position:relative;overflow:hidden;display:flex;flex-direction:column;break-after:page;margin:0 auto 6mm}
h1{font:700 58pt/1 "Barlow Condensed",sans-serif;margin:4mm 0}
h2{font:700 34pt/1.05 "Barlow Condensed",sans-serif;margin:0 0 3mm}
h3{font:700 24pt/1.1 "Barlow Condensed",sans-serif;margin:0}
p{margin:0 0 3mm}
.lead{font-size:19pt;color:var(--mut);max-width:250mm}
.big{font-size:26pt}
.kick{font:700 15pt Barlow;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin:0 0 1mm}
.note{font-size:15pt;color:var(--mut)}
.num{position:absolute;bottom:6mm;right:16mm;font-size:13pt;color:var(--mut)}
.stripe{height:7mm;margin:-12mm -16mm 0;background:repeating-linear-gradient(-45deg,var(--yel) 0 12mm,#15181b 12mm 24mm)}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:6mm;margin-top:12mm}
.kpis div{border-top:3mm solid var(--yel);padding-top:3mm}.kpis b{display:block;font:700 54pt/1 "Barlow Condensed"}.kpis span{font-size:17pt;color:var(--mut)}
.fig{width:100%;height:auto;display:block;font-family:Barlow,sans-serif}
.fig .t1{font:700 30px "Barlow Condensed",sans-serif;fill:var(--ink)}.fig .t2{font:500 25px Barlow,sans-serif;fill:var(--mut)}.fig .pin{font:700 28px Barlow;fill:#fff}
.row{display:flex;gap:8mm;align-items:flex-start}
.q{background:var(--yelT);border-left:3mm solid var(--yel);border-radius:3mm;padding:3mm 5mm;font-size:16pt;margin-top:3mm}
.qrow{display:flex;gap:4mm;align-items:stretch}.qrow>.q{flex:1}
.q.ok{background:var(--grnT);border-left-color:var(--grn)}
.q b{font:700 18pt "Barlow Condensed";text-transform:uppercase;letter-spacing:.05em}
.q ul{margin:1mm 0 0;padding-left:6mm}.q li{margin-bottom:2mm}
.q .who{display:block;font-weight:700;font-size:14pt;color:#6b5000}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:8mm;margin-top:2mm}
.cmp>div{border-radius:4mm;padding:5mm}.cmp .bad{background:var(--redT)}.cmp .good{background:var(--grnT)}
.cmp p{font-size:22pt;margin:3mm 0 0}
.flow{display:flex;align-items:center;gap:3mm;flex-wrap:wrap;margin-top:3mm}
.flow span{background:#fff;border:2px solid var(--ink);border-radius:3mm;padding:2mm 4mm;font-size:17pt;font-weight:600}
.flow i{font-style:normal;font-size:24pt;font-weight:700}
.flow.wide span{font-size:18pt}
.cmpT{border-collapse:collapse;width:100%;font-size:18pt;margin-top:2mm}
.cmpT th{text-align:left;font:700 22pt "Barlow Condensed";border-bottom:3px solid var(--ink);padding:2mm 3mm}
.cmpT td{border-bottom:1px solid var(--line);padding:2.5mm 3mm;vertical-align:top}
.cmpT.sm td{padding:1.6mm 3mm}
.cmpT td:first-child{font-weight:700}
.cmpT .x{color:var(--red)}.cmpT .v{color:var(--grn);font-weight:600}
.cmpT.sm{font-size:16pt}
.map{display:grid;grid-template-columns:repeat(5,1fr);gap:4mm;margin-top:4mm}
.mc{border:2px solid var(--ink);border-radius:4mm;padding:3.5mm;display:flex;flex-direction:column;gap:1mm;min-height:48mm}
.mc b{font:700 22pt/1.05 "Barlow Condensed"}.mc span:last-child{font-size:15pt;color:var(--mut)}
.p{display:inline-grid;place-items:center;width:12mm;height:12mm;border-radius:50%;background:var(--red);color:#fff;font:700 18pt Barlow;flex:none}
.blk{border-top:2px solid var(--line);padding-top:3mm;margin-top:2mm}
.bh{display:flex;align-items:center;gap:4mm}
.qp{font-size:17pt;margin:1.5mm 0 2mm}
.opts{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm}
.o{border-radius:3mm;padding:2.5mm 4mm;font-size:15.5pt;line-height:1.3}
.o span{display:block;font:700 14pt Barlow;text-transform:uppercase;letter-spacing:.05em;margin-bottom:1mm}
.o.g{background:var(--grnT)}.o.g span{color:var(--grn)}.o.b{background:var(--bluT)}.o.b span{color:var(--blu)}.o.r{background:var(--redT)}.o.r span{color:var(--red)}
.two .q{font-size:14.5pt;padding:2mm 4mm;margin-top:2mm}.two .q li{margin-bottom:1mm}.two .q .who{font-size:13pt;display:inline;margin-left:2mm}
.rec{background:var(--grnT);border-radius:4mm;padding:4mm 5mm;font-size:18pt;margin-top:3mm}
.phase,.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin-top:5mm}
.phase div,.tl div{border-top:3mm solid var(--blu);padding-top:2mm;font-size:16pt}
.tl div{border-color:var(--yel)}
.phase b,.tl b{display:block;font:700 22pt "Barlow Condensed"}

.rolesT{border-collapse:collapse;width:100%;font-size:14pt;table-layout:fixed}
.rolesT th{font:700 14pt/1.1 Barlow;text-align:left;padding:1.5mm 2mm;border-bottom:3px solid var(--ink);vertical-align:bottom}
.rolesT th.rc{text-align:center}
.rolesT td{border-bottom:1px solid var(--line);padding:0.6mm 2mm;vertical-align:middle;line-height:1.15}
.rolesT td small{display:block;font-size:11.5pt;color:var(--mut)}
.rolesT td.rc{text-align:center}.rolesT td.rc i{display:inline-block;width:6mm;height:6mm;border-radius:50%;background:var(--ink)}
.rolesT tr.warn td{background:var(--redT)}.rolesT tr.warn td.rc i{background:var(--red)}
.rolesT td.wn{font-size:13.5pt;line-height:1.2;color:var(--red);font-weight:600}
.rolesT th.rc{font-size:12pt;width:auto;padding:1.5mm 0}
.row .fig .t1{font-size:38px}.row .fig .t2{font-size:31px}
@media screen{body{padding:6mm 0}}
@media print{body{background:#fff}.pg{margin:0}}'''
doc=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>El almacén, en simple</title>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{''.join(pages)}</body></html>'''
open('/home/user/SerumApp/plan-almacen/papa/index.html','w').write(doc)
# whatsapp list
lines=['Preguntas que quedan pendientes (actualizado con tus respuestas)','']; n=1
titles={'transito':'Mercadería en tránsito','kardex':'Kardex y SUNAT','doble':'Facturación (Nubefact)','espacio':'Compras y espacio','c1':'Recepción','c3':'Sisgeco','c8':'Remate','sistemas':'Contabilidad','web':'Web y ventas por internet','piloto':'Piloto','roles':'Roles en el equipo','comu':'Comunicación interna','metas':'Metas','equipo':'Impresora y lector','integ':'Conexión con Sisgeco'}
for k in ['transito','kardex','doble','espacio','roles','comu','c1','c3','c8','sistemas','metas','equipo','integ','web','piloto']:
    if not Q.get(k): continue
    lines.append(f'*{titles[k]}*')
    for t,w in Q[k]:
        who='¿Lo respondes tú?' if w=='Fernando' else (w if ' ' in w else f'¿Lo responde {w}, o tú?')
        lines.append(f'{n}. {t} ({who})');n+=1
    lines.append('')
open('/home/user/SerumApp/plan-almacen/papa/preguntas_whatsapp.txt','w').write('\n'.join(lines))
print(len(pages),'pages',n-1,'questions')
