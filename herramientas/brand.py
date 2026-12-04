"""Versión de presentación con la marca de una clienta.
Uso: brand.py <brand.json> <index.html construido> <carpeta destino>
Cambia nombre, eslogan, contacto, logo, prefijos y quita la barra de demostración
(el personal entra desde el pie de página o con el enlace #personal)."""
import sys,json,re,os
B=json.load(open(sys.argv[1]));s=open(sys.argv[2]).read();out=sys.argv[3]
def rep(a,b,n=None):
    global s
    c=s.count(a)
    if c==0 or (n and c!=n): raise SystemExit(f'{a!r}: {c} coincidencias')
    s=s.replace(a,b)
seal=lambda size:(f'<svg width="{size}" height="{size}" viewBox="0 0 34 34" aria-hidden="true"><circle cx="17" cy="17" r="16" fill="#a3311f"/>'
  f'<circle cx="17" cy="17" r="13.2" fill="none" stroke="#efe3c6" stroke-width=".8"/><circle cx="17" cy="17" r="11.6" fill="none" stroke="#efe3c6" stroke-width=".4" stroke-dasharray="1 1.2"/>'
  f'<text x="17" y="21.2" text-anchor="middle" font-family="IM Fell English SC,Georgia,serif" font-size="12" fill="#efe3c6">{B["initials"]}</text></svg>')
# logo de la cabecera y favicon
s=re.sub(r'<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect width="34".*?</svg>',seal(34),s,count=1,flags=re.S)
s=re.sub(r'<link rel="icon" href="data:image/svg\+xml,[^"]*">','<link rel="icon" href="icons/icon-192.png">',s,count=1)
rep('Ruta Quisqueya',B['name'])
rep('Transporte turístico · República Dominicana',B['tagline_es'])
rep('Tourist transport · Dominican Republic',B['tagline_en'])
rep('+1 (809) 555-0142',B['whatsapp'])
rep('reservas@rutaquisqueya.example',B['email'])
s=re.sub(r"(?<![A-Za-z])RQ-",B['code_prefix'],s)
s=re.sub(r"localStorage\.(get|set)Item\('rq-",lambda m:f"localStorage.{m.group(1)}Item('{B['storage_prefix']}",s)
rep("const PAGE_URL='https://claude.ai/artifact/NKx2StG3tfGh3GdwXYRLpQ'",f"const PAGE_URL='{B['url']}'",1)
rep("f4:['Nombre, teléfonos, conductores y flota son datos de ejemplo. Los precios son orientativos.','Company name, phone numbers, drivers and fleet are sample data. Prices are indicative.']",
    "f4:['Versión de presentación: conductores, flota y precios de ejemplo.','Preview version: drivers, fleet and prices are sample data.']",1)
rep('<span data-i="f4">Nombre, teléfonos, conductores y flota son datos de ejemplo. Los precios son orientativos.</span>',
    '<span data-i="f4">Versión de presentación: conductores, flota y precios de ejemplo.</span>',1)
# sin barra de demostración: el selector pasa al pie como «Acceso del personal»
rep('<div class="strip demo" id="demo" hidden><div class="wrap"><span data-i="demoTxt">Modo demostración: los datos se guardan solo en este navegador.</span><span class="seg" id="roleSeg"><button data-role="cliente" data-i="asClient">Ver como cliente</button><button data-role="staff" data-i="asStaff">Ver como personal</button></span></div></div>',
    '<div id="demo" hidden></div>',1)
rep('<div><b data-i="f3h">Aeropuertos</b>',
    '<div><b data-i="staffH">Acceso del personal</b><span class="seg" id="roleSeg"><button data-role="cliente" data-i="asClient">Ver como cliente</button><button data-role="staff" data-i="asStaff">Ver como personal</button></span></div>\n  <div><b data-i="f3h">Aeropuertos</b>',1)
rep("const I18N={","const I18N={staffH:['Acceso del personal','Staff access'],",1)
rep('</style>','''.foot #roleSeg{display:inline-flex;gap:4px;margin-top:4px;background:transparent;border:0;padding:0}
.foot #roleSeg button{background:transparent;color:#e3d3b0;border:1px solid rgba(239,227,198,.35);border-radius:3px;padding:5px 10px;font:inherit;font-size:14px;cursor:pointer}
.foot #roleSeg button[aria-pressed=true]{background:#efe3c6;color:#2a1d12;box-shadow:none}
body.staffv .foot #roleSeg button{border-radius:8px}
</style>''',1)
# enlace directo al panel: …/presentacion/#personal
rep('</body>','''<script>(()=>{const go=()=>{if(location.hash==='#personal'){const b=document.querySelector('#roleSeg [data-role=staff]');if(b)b.click()}};addEventListener('load',()=>setTimeout(go,300));addEventListener('hashchange',go)})()</script>
</body>''',1)
# cabecera de la app instalada
rep('href="manifest.webmanifest"','href="manifest.webmanifest"',1)
assert 'Quisqueya' not in s.replace('quisqueya/presentacion','')  , [m.start() for m in re.finditer('Quisqueya',s)]
os.makedirs(out,exist_ok=True);open(os.path.join(out,'index.html'),'w').write(s)
json.dump({"name":B['name'],"short_name":B['name'],"description":"Reserva traslados de aeropuerto, excursiones y chófer privado en República Dominicana.","lang":"es","id":"./","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#2a1d12","theme_color":"#2a1d12","categories":["travel"],
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"icons/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}],
 "shortcuts":[{"name":"Mis viajes","url":"./#mis-viajes"},{"name":"Panel del personal","url":"./#personal"}]},open(os.path.join(out,'manifest.webmanifest'),'w'),ensure_ascii=False,indent=2)
open(os.path.join(out,'seal.svg'),'w').write(seal(34).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1))
print('ok')
