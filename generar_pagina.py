"""Genera Tablero_Convocatorias.html (autonomo) con buscador por organizacion."""
import json, os
from datetime import datetime, date

import os
BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "datos_convocatorias.json"), encoding="utf-8") as f:
    datos = json.load(f)

def estatus_real(c):
    try:
        d = datetime.strptime(c.get("fecha_limite",""), "%Y-%m-%d").date()
        return "Abierta" if d >= date.today() else "Cerrada"
    except ValueError:
        return c.get("estatus","")

def dias_restantes(c):
    try:
        d = datetime.strptime(c.get("fecha_limite",""), "%Y-%m-%d").date()
        return (d - date.today()).days
    except ValueError:
        return None

for c in datos:
    c["_estatus"] = estatus_real(c)
    c["_dias"] = dias_restantes(c)
    c.setdefault("criterios", {})

def clave(c):
    if c["_dias"] is not None and c["_dias"] >= 0:
        return (0, c["_dias"])
    if c["_dias"] is not None:
        return (2, -c["_dias"])
    return (1, 0)
datos.sort(key=clave)

data_json = json.dumps(datos, ensure_ascii=False)
hoy_txt = datetime.now().strftime("%d/%m/%Y")

ESTADOS = ["Aguascalientes","Baja California","Baja California Sur","Campeche","Chiapas",
"Chihuahua","Ciudad de México","Coahuila","Colima","Durango","Estado de México","Guanajuato",
"Guerrero","Hidalgo","Jalisco","Michoacán","Morelos","Nayarit","Nuevo León","Oaxaca","Puebla",
"Querétaro","Quintana Roo","San Luis Potosí","Sinaloa","Sonora","Tabasco","Tamaulipas",
"Tlaxcala","Veracruz","Yucatán","Zacatecas","Fuera de México"]
opts_estado = "".join("<option>%s</option>" % e for e in ESTADOS)

ODS = {1:"Fin de la pobreza",2:"Hambre cero",3:"Salud y bienestar",4:"Educación de calidad",
5:"Igualdad de género",6:"Agua limpia y saneamiento",7:"Energía asequible y no contaminante",
8:"Trabajo decente y crecimiento económico",9:"Industria, innovación e infraestructura",
10:"Reducción de las desigualdades",11:"Ciudades y comunidades sostenibles",
12:"Producción y consumo responsables",13:"Acción por el clima",14:"Vida submarina",
15:"Vida de ecosistemas terrestres",16:"Paz, justicia e instituciones sólidas",
17:"Alianzas para lograr los objetivos"}
chk_ods = "".join('<label class="chk"><input type="checkbox" class="ods-chk" value="%d"> %d. %s</label>' % (n,n,t) for n,t in ODS.items())

FUENTES = [
 ("Buscadores internacionales de fondos (guía de las 8 plataformas)", [
   ("GrantStation","6,000+ fondos internacionales; lista inicial amplia. ~USD 119/año.","https://grantstation.com"),
   ("FundsForNGOs","Histórico de donaciones de fundaciones; sirve para validar al donante. ~USD 360/año.","https://www.fundsforngos.org"),
   ("Devex · Funding","Contratos de cooperación y convocatorias; rastreo diario. USD 240–1,500/año.","https://www.devex.com/funding"),
   ("Candid · Foundation Directory","Base mundial de fundaciones privadas y patrones de inversión. USD 419–1,499/año.","https://candid.org"),
   ("Portal UE · Funding & Tenders","Convocatorias de la Unión Europea (Horizon, LIFE, EUROCLIMA+). Gratis.","https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/home"),
   ("Banco Mundial · eConsultant2","Contratos de consultoría de USD 200k a 2M. Gratis con registro.","https://wbgeconsult2.worldbank.org"),
   ("Climate Funds Update","Finanzas climáticas (Fondo Verde, GEF) con flujos por país. Gratis.","https://climatefundsupdate.org"),
   ("TerraViva Grants Directory","Fondos ambientales, agrícolas y rurales para Latinoamérica. Gratis.","https://www.terravivagrants.org"),
 ]),
 ("Agregadores de convocatorias en América Latina", [
   ("Innpactia","25 mil+ organizaciones; subvenciones, premios y becas en español, ordenados por ODS.","https://innpactia.com"),
   ("Fondos y Convocatorias MX","Listado muy amplio en México (incluye gobierno y todos los sectores).","https://fondosyconvocatorias.com.mx/convocatorias/"),
   ("Rossel Consultores","Convocatorias y fondos para OSC y proyectos sociales.","https://www.rosselconsultores.org/convocatorias"),
   ("Difusión con Causa","Convocatorias de fondos y premios para OSC en México y la región.","https://difusionconcausa.com/convocatorias/"),
 ]),
 ("Inteligencia: cuánto dinero entra a México y quién lo entrega", [
   ("IATI Country Data · México","Datos abiertos de la cooperación que recibe México: montos, donantes y sectores.","https://countrydata.iatistandard.org/es/data/recipient-country-or-region/MX/"),
 ]),
 ("Plataformas de fondos en EE.UU. / en inglés (revisar elegibilidad internacional)", [
   ("Grants.gov","Portal oficial de subvenciones del gobierno de EE.UU. Algunas abiertas a organizaciones extranjeras. Gratis.","https://www.grants.gov"),
   ("Hello Alice","Plataforma para dueñas/os de pequeños negocios: grants y financiamiento. Enfoque EE.UU. Gratis con registro.","https://helloalice.com"),
   ("GrantWatch","Gran directorio de grants (EE.UU./Canadá y algunos internacionales). Suscripción de pago.","https://www.grantwatch.com"),
   ("The Grant Portal","Directorio de grants y fundaciones, enfoque EE.UU. Suscripción de pago.","https://www.thegrantportal.com"),
   ("USA Funding Applications","Agregador de grants y apoyos en EE.UU. Suscripción (verifica antes de pagar).","https://www.usafundingapplications.org"),
 ]),
]
_fb = ['<div class="cont"><div class="panel"><h2>🔎 Fuentes profesionales para encontrar más fondos</h2>'
       '<p class="sub">Estas son las plataformas y agregadores donde viven cientos de convocatorias. La búsqueda automática semanal ya las revisa; aquí las tienes a la mano para explorar por tu cuenta.</p>']
for titulo, items in FUENTES:
    _fb.append('<div class="sec-titulo">%s</div><div class="grid">' % titulo)
    for nom, desc, url in items:
        _fb.append('<div class="card"><h3 style="font-size:15px">%s</h3>'
                   '<p class="desc">%s</p>'
                   '<div class="pie"><span></span><a class="lnk" href="%s" target="_blank" rel="noopener">Abrir →</a></div></div>' % (nom, desc, url))
    _fb.append('</div>')
_fb.append('</div></div>')
fuentes_html = "".join(_fb)


html = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Convocatorias y Premios ODS — México</title>
<style>
  :root{ --azul:#1F4E5F; --azul2:#2C6E7F; --verde:#2E7D32; --rojo:#C0392B; --ambar:#B7791F;
         --gris:#7F8C8D; --bg:#F4F7F8; --card:#FFFFFF; --linea:#E2E8EA; }
  *{box-sizing:border-box}
  body{margin:0;font-family:'Segoe UI',Arial,sans-serif;background:var(--bg);color:#1f2933}
  header{background:linear-gradient(135deg,var(--azul),var(--azul2));color:#fff;padding:18px 24px;position:sticky;top:0;z-index:100;box-shadow:0 2px 10px rgba(0,0,0,.18)}
  header h1{margin:0 0 6px;font-size:24px}
  header p{margin:0;opacity:.9;font-size:14px}
  .barra{max-width:1200px;margin:0 auto}
  .stats{display:flex;gap:14px;flex-wrap:wrap;margin-top:16px}
  .stat{background:rgba(255,255,255,.15);border-radius:10px;padding:10px 16px;font-size:14px}
  .stat b{font-size:20px;display:block}
  .cont{max-width:1200px;margin:0 auto;padding:22px 24px}
  .panel{background:var(--card);border:1px solid var(--linea);border-radius:14px;padding:20px;margin-bottom:22px;box-shadow:0 1px 3px rgba(0,0,0,.04)}
  .panel h2{margin:0 0 4px;font-size:19px;color:var(--azul)}
  .panel .sub{margin:0 0 16px;font-size:13px;color:var(--gris)}
  .form-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
  .campo label{display:block;font-size:13px;font-weight:600;margin-bottom:5px;color:#334155}
  .campo select,.campo input{width:100%;padding:9px 11px;border:1px solid var(--linea);border-radius:8px;font-size:14px;background:#fff}
  .ods-box{margin-top:14px}
  .ods-box>label{font-size:13px;font-weight:600;color:#334155;display:block;margin-bottom:8px}
  .ods-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:6px;max-height:160px;overflow:auto;border:1px solid var(--linea);border-radius:8px;padding:10px;background:#FBFCFC}
  .chk{font-size:12.5px;display:flex;align-items:center;gap:6px;cursor:pointer}
  .lider{display:flex;gap:20px;flex-wrap:wrap;margin-top:14px}
  .acciones{display:flex;gap:10px;margin-top:16px;flex-wrap:wrap}
  .btn{background:var(--azul);color:#fff;text-decoration:none;border:none;cursor:pointer;padding:11px 18px;border-radius:8px;font-size:14px;font-weight:600}
  .btn:hover{background:var(--azul2)}
  .btn.sec{background:#EDF0F1;color:#334155}
  .resumen{margin:18px 0 4px;font-size:15px;font-weight:600;color:var(--azul);display:none}
  .filtros{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-bottom:18px}
  .filtros input,.filtros select{padding:10px 12px;border:1px solid var(--linea);border-radius:8px;font-size:14px;background:#fff}
  .filtros input{flex:1;min-width:200px}
  .sec-titulo{font-size:16px;color:var(--azul);margin:6px 0 14px;font-weight:700}
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:18px}
  .card{background:var(--card);border:1px solid var(--linea);border-radius:14px;padding:18px;display:flex;flex-direction:column;box-shadow:0 1px 3px rgba(0,0,0,.04)}
  .card.match-si{border-left:5px solid var(--verde)}
  .card.match-cerrada{border-left:5px solid var(--ambar)}
  .card.match-no{border-left:5px solid var(--rojo);opacity:.85}
  .card h3{margin:0 0 10px;font-size:17px;line-height:1.3;color:var(--azul)}
  .tags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px}
  .tag{font-size:11px;padding:3px 9px;border-radius:20px;font-weight:600}
  .t-abierta{background:#E3F4E5;color:var(--verde)}
  .t-cerrada{background:#FBE6E4;color:var(--rojo)}
  .t-otro{background:#EDF0F1;color:var(--gris)}
  .t-tipo{background:#E4EEF2;color:var(--azul)}
  .desc{font-size:13px;color:#475569;line-height:1.5;margin:0 0 12px}
  .meta{font-size:13px;margin:4px 0;color:#334155}
  .meta b{color:#0f172a}
  .ods{font-size:12px;color:var(--azul2);font-style:italic;margin-bottom:12px}
  .razones{font-size:12.5px;border-radius:8px;padding:9px 11px;margin:2px 0 12px;line-height:1.5}
  .razones.ok{background:#EAF6EB}
  .razones.bad{background:#FBEDEC}
  .razones .ico{font-weight:700}
  .pie{margin-top:auto;display:flex;justify-content:space-between;align-items:center;gap:10px;padding-top:12px;border-top:1px solid var(--linea)}
  .dias{font-size:12px;font-weight:700}
  .lnk{background:var(--azul);color:#fff;text-decoration:none;padding:9px 14px;border-radius:8px;font-size:13px;font-weight:600;white-space:nowrap}
  .lnk:hover{background:var(--azul2)}
  .vacio{text-align:center;color:var(--gris);padding:30px;grid-column:1/-1}
  footer{text-align:center;color:var(--gris);font-size:12px;padding:24px}
</style>
</head>
<body>
<header><div class="barra">
  <h1>Convocatorias, Premios y Grants alineados a los ODS</h1>
  <p>Organizaciones, emprendimientos y proyectos socioambientales en México y el mundo</p>
  <div class="stats">
    <div class="stat"><b id="s-total">0</b>convocatorias en seguimiento</div>
    <div class="stat"><b id="s-abiertas">0</b>abiertas ahora</div>
    <div class="stat" style="background:rgba(255,255,255,.28)"><b id="s-monto">—</b>disponible en abiertas (estimado)</div>
    <div class="stat"><b>__ACT__</b>última actualización</div>
  </div>
</div></header>
<div class="cont">

  <div class="panel">
    <h2>🎯 Encuentra tus convocatorias</h2>
    <p class="sub">Captura el perfil de tu organización y te mostramos a cuáles puedes aplicar y por qué. Todo se calcula en tu navegador; nada se envía a internet.</p>
    <div class="form-grid">
      <div class="campo">
        <label>Tipo de organización</label>
        <select id="o-tipo">
          <option value="">Selecciona...</option>
          <option value="osc">OSC / asociación civil legalmente constituida</option>
          <option value="empresa">Empresa / microempresa establecida</option>
          <option value="emprendimiento_operacion">Emprendimiento en operación (etapa temprana)</option>
          <option value="emprendimiento_idea">Proyecto en etapa de idea</option>
          <option value="persona_fisica">Persona física / profesionista independiente</option>
          <option value="academia">Equipo de investigación / academia</option>
          <option value="comunidad_indigena">Comunidad o grupo indígena</option>
        </select>
      </div>
      <div class="campo">
        <label>Ubicación (estado)</label>
        <select id="o-estado"><option value="">Selecciona...</option>__ESTADOS__</select>
      </div>
      <div class="campo">
        <label>Años de operación</label>
        <input id="o-anios" type="number" min="0" placeholder="Ej. 3">
      </div>
      <div class="campo">
        <label>Edad del responsable/líder</label>
        <input id="o-edad" type="number" min="0" placeholder="Ej. 35">
      </div>
    </div>
    <div class="ods-box">
      <label>Temas / ODS de tu proyecto (opcional, marca los que apliquen)</label>
      <div class="ods-list">__ODS__</div>
    </div>
    <div class="lider">
      <label class="chk"><input type="checkbox" id="o-mujeres"> Proyecto liderado por mujeres</label>
      <label class="chk"><input type="checkbox" id="o-indigenas"> Liderado por mujeres indígenas / comunidad indígena</label>
    </div>
    <div class="acciones">
      <button class="btn" id="btn-buscar">Buscar mis convocatorias</button>
      <button class="btn sec" id="btn-limpiar">Limpiar</button>
    </div>
    <div class="resumen" id="resumen"></div>
  </div>

  <div id="vista-perfil" style="display:none">
    <div id="grupo-elegibles"></div>
    <div id="grupo-no"></div>
    <div class="acciones"><button class="btn sec" id="btn-catalogo">↩ Ver todo el catálogo</button></div>
  </div>

  <div id="vista-catalogo">
    <div class="filtros">
      <input id="busca" placeholder="Buscar por nombre, tema, ODS...">
      <select id="f-estatus"><option value="">Todos los estatus</option><option>Abierta</option><option>Cerrada</option></select>
      <select id="f-tipo"><option value="">Todos los tipos</option></select>
      <select id="f-ambito"><option value="">Todos los ámbitos</option></select>
    </div>
    <div id="grid" class="grid"></div>
  </div>

</div>
__FUENTES__
<footer>Generado automáticamente · El resultado es una guía orientativa. Verifica siempre los requisitos completos en la liga oficial de cada convocatoria.</footer>
<script>
const DATOS = __DATA__;
const TIPO_LBL = {osc:"OSC / asociaciones civiles", empresa:"empresas o microempresas",
 emprendimiento_operacion:"emprendimientos en operación", emprendimiento_idea:"proyectos en etapa de idea",
 persona_fisica:"personas físicas / profesionistas", academia:"equipos de investigación / academia",
 comunidad_indigena:"comunidades o grupos indígenas"};
document.getElementById('s-total').textContent=DATOS.length;
document.getElementById('s-abiertas').textContent=DATOS.filter(c=>c._estatus==='Abierta').length;
(function(){
  function fmt(v){ if(v>=1e6) return (v/1e6).toFixed(2).replace(/\.00$/,'').replace(/(\.\d)0$/,'$1')+' M'; if(v>=1e3) return Math.round(v/1e3)+' k'; return ''+v; }
  var usd=0,mxn=0;
  DATOS.forEach(function(c){
    if(!(c._estatus||'').slice(0,7).startsWith('Abierta')) return;
    var s=c.monto||''; var low=s.toLowerCase();
    var re=/(\d[\d.,]*)\s*(millones|millón|mill)?/g, m, vals=[];
    while((m=re.exec(s))){ var num=parseFloat(m[1].replace(/,/g,'')); if(isNaN(num)) continue; if(m[2]) num*=1e6; if(num<1000) continue; vals.push(num); }
    if(!vals.length) return; var val=Math.max.apply(null,vals);
    var isMXN=low.indexOf('mxn')>=0||low.indexOf('peso')>=0;
    var isUSD=low.indexOf('usd')>=0||low.indexOf('dólar')>=0||low.indexOf('dolar')>=0||low.indexOf('us$')>=0;
    if(isMXN&&!isUSD) mxn+=val; else usd+=val;
  });
  var parts=[]; if(usd) parts.push('≈ '+fmt(usd)+' USD'); if(mxn) parts.push(fmt(mxn)+' MXN');
  document.getElementById('s-monto').textContent = parts.join(' · ') || '—';
})();
const grid=document.getElementById('grid');
const busca=document.getElementById('busca');
const fE=document.getElementById('f-estatus'),fT=document.getElementById('f-tipo'),fA=document.getElementById('f-ambito');
[...new Set(DATOS.map(c=>c.tipo))].sort().forEach(t=>fT.add(new Option(t,t)));
[...new Set(DATOS.map(c=>c.ambito))].sort().forEach(a=>fA.add(new Option(a,a)));
function clase(e){return e==='Abierta'?'t-abierta':e==='Cerrada'?'t-cerrada':'t-otro'}
function diasTxt(c){
  if(c._dias===null) return {txt:'Fecha por confirmar',col:'var(--gris)'};
  if(c._dias<0) return {txt:'Cerrada',col:'var(--rojo)'};
  if(c._dias===0) return {txt:'¡Cierra hoy!',col:'var(--rojo)'};
  if(c._dias<=14) return {txt:'Cierra en '+c._dias+' días',col:'var(--rojo)'};
  return {txt:'Cierra en '+c._dias+' días',col:'var(--verde)'};
}
function tarjeta(c, extraClase, razonesHTML){
  const d=diasTxt(c);
  return `<div class="card ${extraClase||''}">
    <div class="tags"><span class="tag ${clase(c._estatus)}">${c._estatus||'—'}</span><span class="tag t-tipo">${c.tipo}</span></div>
    <h3>${c.convocatoria}</h3>
    <div class="ods">${c.ods}</div>
    ${razonesHTML||''}
    <p class="desc">${c.descripcion}</p>
    <div class="meta"><b>Requisitos:</b> ${c.requisitos}</div>
    <div class="meta"><b>Monto:</b> ${c.monto}</div>
    <div class="meta"><b>Fecha límite:</b> ${c.fecha_limite} · ${c.ambito}</div>
    <div class="pie"><span class="dias" style="color:${d.col}">${d.txt}</span>
      <a class="lnk" href="${c.liga}" target="_blank" rel="noopener">Ver convocatoria →</a></div>
  </div>`;
}
function renderCatalogo(){
  const q=busca.value.toLowerCase(),e=fE.value,t=fT.value,a=fA.value;
  const fil=DATOS.filter(c=>{
    const txt=(c.convocatoria+' '+c.descripcion+' '+c.ods+' '+c.requisitos+' '+c.tipo+' '+c.ambito).toLowerCase();
    return (!q||txt.includes(q))&&(!e||c._estatus===e)&&(!t||c.tipo===t)&&(!a||c.ambito===a);
  });
  grid.innerHTML = fil.length ? fil.map(c=>tarjeta(c)).join('')
    : '<div class="vacio">No hay convocatorias que coincidan con tu búsqueda.</div>';
}
[busca,fE,fT,fA].forEach(el=>el.addEventListener('input',renderCatalogo));
renderCatalogo();
function evalua(c, perfil){
  const cr=c.criterios||{}; const no=[]; const si=[];
  if(cr.alcance_geo==='estatal'){
    if(perfil.estado && cr.estado && perfil.estado!==cr.estado) no.push('Solo para el estado de '+cr.estado);
    else if(cr.estado) si.push('Disponible en '+cr.estado);
  } else if(cr.alcance_geo==='mexico'){
    if(perfil.estado==='Fuera de México') no.push('Solo para organizaciones en México');
    else si.push('Abierta a organizaciones en México');
  } else if(cr.alcance_geo==='internacional'){
    si.push('Convocatoria internacional (México incluido)');
  }
  if(Array.isArray(cr.tipos_elegibles)&&cr.tipos_elegibles.length){
    if(perfil.tipo && !cr.tipos_elegibles.includes(perfil.tipo))
      no.push('Dirigida a: '+cr.tipos_elegibles.map(t=>TIPO_LBL[t]||t).join(', '));
    else if(perfil.tipo) si.push('Aplica a tu tipo de organización');
  }
  if(cr.edad_max!=null && perfil.edad!=null && perfil.edad>cr.edad_max) no.push('Edad máxima del responsable: '+cr.edad_max+' años');
  if(cr.edad_min!=null && perfil.edad!=null && perfil.edad<cr.edad_min) no.push('Edad mínima del responsable: '+cr.edad_min+' años');
  if(cr.anios_min_operacion!=null && perfil.anios!=null && perfil.anios<cr.anios_min_operacion) no.push('Requiere al menos '+cr.anios_min_operacion+' años de operación');
  if(cr.anios_max_operacion!=null && perfil.anios!=null && perfil.anios>cr.anios_max_operacion) no.push('Para proyectos con máximo '+cr.anios_max_operacion+' años de operación');
  if(cr.liderazgo==='mujeres_indigenas' && !perfil.indigenas) no.push('Exclusiva para mujeres/comunidades indígenas');
  if(cr.liderazgo==='mujeres' && !perfil.mujeres && !perfil.indigenas) no.push('Dirigida a proyectos liderados por mujeres');
  let odsMatch=0;
  if(perfil.ods.length && Array.isArray(cr.ods_num) && cr.ods_num.length){
    const inter=cr.ods_num.filter(n=>perfil.ods.includes(n));
    odsMatch=inter.length;
    if(inter.length) si.push('Coincide en ODS '+inter.join(', '));
  }
  return {elegible: no.length===0, no, si, odsMatch};
}
function buscar(){
  const tipo=document.getElementById('o-tipo').value;
  const estado=document.getElementById('o-estado').value;
  const aniosV=document.getElementById('o-anios').value;
  const edadV=document.getElementById('o-edad').value;
  const perfil={ tipo, estado,
    anios: aniosV===''?null:Number(aniosV),
    edad: edadV===''?null:Number(edadV),
    ods: [...document.querySelectorAll('.ods-chk:checked')].map(x=>Number(x.value)),
    mujeres: document.getElementById('o-mujeres').checked,
    indigenas: document.getElementById('o-indigenas').checked };
  if(!perfil.tipo && !perfil.estado){ alert('Indica al menos el tipo de organización y/o la ubicación.'); return; }
  const evaluadas=DATOS.map(c=>({c, r:evalua(c, perfil)}));
  const elegibles=evaluadas.filter(x=>x.r.elegible)
    .sort((a,b)=> (a.c._estatus==='Abierta'?0:1)-(b.c._estatus==='Abierta'?0:1)
      || b.r.odsMatch-a.r.odsMatch || ((a.c._dias??999)-(b.c._dias??999)) );
  const noElegibles=evaluadas.filter(x=>!x.r.elegible);
  const abiertasEleg=elegibles.filter(x=>x.c._estatus==='Abierta').length;
  const res=document.getElementById('resumen');
  res.style.display='block';
  res.textContent=`Tu organización es elegible para ${elegibles.length} convocatoria(s); ${abiertasEleg} está(n) abierta(s) ahora.`;
  const gEl=document.getElementById('grupo-elegibles');
  const gNo=document.getElementById('grupo-no');
  if(elegibles.length){
    gEl.innerHTML='<div class="sec-titulo">✅ Convocatorias para las que eres elegible</div><div class="grid">'+
      elegibles.map(x=>{ const cls = x.c._estatus==='Abierta'?'match-si':'match-cerrada';
        const rh='<div class="razones ok"><span class="ico">Por qué aplicas:</span> '+x.r.si.join(' · ')+'</div>';
        return tarjeta(x.c, cls, rh); }).join('')+'</div>';
  } else {
    gEl.innerHTML='<div class="sec-titulo">Sin coincidencias exactas</div><div class="vacio">No encontramos convocatorias que cumplas al 100%. Revisa los requisitos abajo o ajusta el perfil.</div>';
  }
  if(noElegibles.length){
    gNo.innerHTML='<div class="sec-titulo">⚠️ No elegibles por ahora (con el motivo)</div><div class="grid">'+
      noElegibles.map(x=>{ const rh='<div class="razones bad"><span class="ico">No cumples:</span> '+x.r.no.join(' · ')+'</div>';
        return tarjeta(x.c, 'match-no', rh); }).join('')+'</div>';
  } else { gNo.innerHTML=''; }
  document.getElementById('vista-catalogo').style.display='none';
  document.getElementById('vista-perfil').style.display='block';
  document.getElementById('vista-perfil').scrollIntoView({behavior:'smooth'});
}
document.getElementById('btn-buscar').addEventListener('click', buscar);
document.getElementById('btn-catalogo').addEventListener('click', ()=>{
  document.getElementById('vista-perfil').style.display='none';
  document.getElementById('vista-catalogo').style.display='block';
});
document.getElementById('btn-limpiar').addEventListener('click', ()=>{
  document.getElementById('o-tipo').value=''; document.getElementById('o-estado').value='';
  document.getElementById('o-anios').value=''; document.getElementById('o-edad').value='';
  document.getElementById('o-mujeres').checked=false; document.getElementById('o-indigenas').checked=false;
  document.querySelectorAll('.ods-chk:checked').forEach(x=>x.checked=false);
  document.getElementById('resumen').style.display='none';
});
</script>
</body>
</html>"""

html = (html.replace("__DATA__", data_json).replace("__ACT__", hoy_txt)
            .replace("__ESTADOS__", opts_estado).replace("__ODS__", chk_ods).replace("__FUENTES__", fuentes_html))
with open(os.path.join(BASE, "Tablero_Convocatorias.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("OK HTML:", len(html), "bytes")
