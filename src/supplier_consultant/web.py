"""Trilingual page for ARA 1246 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1246 — Supplier Consultant</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#7c2d12,transparent),radial-gradient(820px 520px at 112% 112%,#431407,transparent),#170d05;color:#fff7ed}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ffedd5;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fdba74,#fb923c);color:#431407}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#fed7aa;max-width:760px;line-height:1.55}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:20px}
.kpi{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:16px;backdrop-filter:blur(14px);min-width:0}
.kpi b{font-size:clamp(24px,4vw,34px);display:block;overflow-wrap:anywhere}.kpi span{color:#fdba74;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.grid{display:grid;grid-template-columns:1fr 1.15fr;gap:18px;margin-top:18px}@media(max-width:900px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.thermo{padding:13px 15px;border-radius:18px;background:rgba(255,255,255,.06);margin-top:10px;cursor:pointer;border:1px solid transparent}
.thermo.sel{border-color:#fdba74;box-shadow:0 0 0 1px #fdba74 inset}
.thermo .row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;align-items:baseline}
.tube{position:relative;height:18px;border-radius:999px;margin-top:10px;background:linear-gradient(90deg,#3f6212 0 25%,#a16207 25% 45%,#c2410c 45% 65%,#991b1b 65% 100%);opacity:.95}
.tube i{position:absolute;left:0;top:0;bottom:0;border-radius:999px;background:linear-gradient(90deg,#ffedd5,#fdba74,#fb923c);box-shadow:0 0 14px #fb923c88}
.tube i::after{content:"";position:absolute;right:-11px;top:50%;width:24px;height:24px;transform:translateY(-50%);border-radius:50%;background:#fdba74;border:2px solid #fff7ed}
.sev{border-radius:999px;padding:4px 12px;font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;background:#431407;color:#fdba74;border:1px solid #fb923c}
.sev.critical{background:#7f1d1d;color:#fecaca;border-color:#f87171}.sev.high{background:#7c2d12;color:#fed7aa}
.sev.watch{background:#713f12;color:#fde68a;border-color:#facc15}.sev.low{background:#365314;color:#d9f99d;border-color:#a3e635}
.gauges{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between;margin-top:8px}
.gauge{flex:1 1 86px;max-width:130px;text-align:center}
.gauge .vtube{position:relative;width:34px;height:180px;margin:8px auto;border-radius:999px;background:linear-gradient(0deg,#3f6212 0 25%,#a16207 25% 45%,#c2410c 45% 65%,#991b1b 65% 100%);border:1px solid rgba(255,255,255,.25);overflow:hidden}
.gauge .vtube i{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(0deg,#f97316,#fdba74);box-shadow:0 0 16px #fb923caa}
.gauge b{font-size:24px}.gauge span{display:block;color:#fed7aa;font-size:12px;line-height:1.3;overflow-wrap:anywhere}
.cause{margin-top:16px;padding:15px;border-radius:18px;background:rgba(251,146,60,.12);border:1px solid rgba(253,186,116,.45);line-height:1.55}
.action{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:11px 13px;border-radius:15px;background:rgba(255,255,255,.06);margin-top:8px;line-height:1.45}
.pri{border-radius:999px;padding:3px 10px;font-weight:900;font-size:12px;background:#fb923c;color:#431407}
.pri.P2{background:#fdba74}.pri.P3{background:#ffedd5}
.meta{color:#fdba74;font-size:13px}
.sliders{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin-top:12px}
.sliders label{display:block;color:#fed7aa;font-size:13px;line-height:1.4}
.sliders output{color:#fff7ed;font-weight:800}
input[type=range]{width:100%;accent-color:#fb923c}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#1c0f04;color:#fff7ed;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#fdba74,#fb923c);color:#431407;cursor:pointer;margin-top:12px}
.note{color:#fdba74;font-size:14px;line-height:1.55;margin-top:14px}
h2{margin:4px 0 10px}.big{font-size:clamp(24px,4vw,36px);margin:0}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1246</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="k_suppliers"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="k_avg"></span><b id="k-avg">–</b></div>
<div class="kpi"><span data-i18n="k_critical"></span><b id="k-crit">–</b></div>
<div class="kpi"><span data-i18n="k_worst"></span><b id="k-worst">–</b></div></div>
<div class="grid">
<section class="card"><h2 data-i18n="thermometers"></h2><p class="note" data-i18n="therm_hint"></p><div id="list"></div></section>
<section class="card"><h2 data-i18n="diagnosis"></h2>
<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between">
<p class="big" id="d-name">–</p><span class="sev" id="d-sev">–</span></div>
<p class="meta" id="d-meta"></p>
<div class="gauges" id="gauges"></div>
<div class="cause"><strong data-i18n="cause_label"></strong> <span id="d-cause"></span></div>
<h2 style="margin-top:18px" data-i18n="actions_label"></h2><div id="d-actions"></div>
</section></div>
<section class="card" style="margin-top:18px"><h2 data-i18n="portfolio_actions"></h2><div id="top-actions"></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="whatif"></h2><p class="note" data-i18n="whatif_hint"></p>
<div class="sliders" id="sliders"></div>
<button class="btn" id="recalc" data-i18n="recalc"></button></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="diagnose_btn"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Supplier Consultant",subtitle:"A bottleneck thermometer for your suppliers — delay, defects, cost, communication and dependency scored 0–100, with a probable cause and prioritized improvement actions. Local and private.",k_suppliers:"Suppliers",k_avg:"Average risk",k_critical:"Critical",k_worst:"Hottest supplier",thermometers:"Bottleneck thermometers",therm_hint:"Click a supplier to open its diagnosis. The bulb marks the overall risk.",diagnosis:"Diagnosis",cause_label:"Probable cause:",actions_label:"Prioritized improvements",horizon:"horizon",days:"days",impact:"impact",whatif:"What-if lab",whatif_hint:"Drag the sliders for the selected supplier and re-diagnose the whole portfolio locally.",f_delay:"Average delay (days)",f_late:"Late deliveries (%)",f_defect:"Defective items (%)",f_premium:"Price vs market (%)",f_response:"Response time (hours)",f_dependency:"Dependency / share (%)",recalc:"Re-diagnose",try:"Diagnose your suppliers",tryhint:"Paste JSON like the example ({\\"suppliers\\":[...]}) and diagnose locally.",diagnose_btn:"Diagnose",limits:"Honest limits: this is an orientative diagnosis from the numbers you provide. It does not replace a professional audit or consultancy, nor a contractual decision — confirm causes with the supplier before acting.",ok:"Diagnosis updated.",err:"Invalid JSON or suppliers.",dim_delay:"Delay",dim_defects:"Defects",dim_cost:"Cost",dim_communication:"Communication",dim_dependency:"Dependency",dim_none:"—",sev_critical:"critical",sev_high:"high",sev_watch:"watch",sev_low:"low",cause_healthy:"No relevant bottleneck: keep monitoring and renew on schedule.",cause_delay:"Delivery planning or capacity at the supplier is not keeping up with demand.",cause_defects:"Quality control at origin is letting defective items through.",cause_cost:"Price above the market benchmark, likely without a recent tender or renegotiation.",cause_communication:"No clear contact, response SLA or shared visibility channel.",cause_dependency:"Too much critical volume concentrated in a single source.",cause_combo_delay_comm:"Delays plus slow answers: weak planning and no shared visibility of orders.",cause_combo_lockin:"High dependency with above-market price: classic lock-in, few alternatives on the table.",act_delay_sla:"Agree a delivery SLA with bonus/penalty and weekly on-time review",act_delay_forecast:"Share a rolling forecast and reserve capacity / safety stock",act_defect_8d:"Open a corrective action plan (8D) with root cause and deadline",act_defect_inspection:"Start incoming inspection (AQL sampling) until defects drop",act_cost_benchmark:"Benchmark the price against the market and renegotiate",act_cost_tender:"Run a competitive tender with at least two alternatives",act_comm_sla:"Name a single contact and agree a response-time SLA",act_comm_channel:"Open a shared channel/dashboard for orders and issues",act_dep_second:"Qualify a second source for the critical items",act_dep_split:"Split volume (e.g. 70/30) and write an exit plan",act_monitor:"Keep monitoring quarterly; no action needed now",bottlenecks_label:"Bottlenecks",no_bottleneck:"none above the threshold",risk_label:"risk",portfolio_actions:"Top portfolio actions"},
pt:{title:"Consultor de Fornecedores",subtitle:"Um termômetro de gargalos dos seus fornecedores — atraso, defeitos, custo, comunicação e dependência pontuados de 0 a 100, com causa provável e melhorias priorizadas. Local e privado.",k_suppliers:"Fornecedores",k_avg:"Risco médio",k_critical:"Críticos",k_worst:"Fornecedor mais quente",thermometers:"Termômetros de gargalo",therm_hint:"Clique num fornecedor para abrir o diagnóstico. O bulbo marca o risco geral.",diagnosis:"Diagnóstico",cause_label:"Causa provável:",actions_label:"Melhorias priorizadas",horizon:"horizonte",days:"dias",impact:"impacto",whatif:"Laboratório e-se",whatif_hint:"Arraste os controles do fornecedor selecionado e rediagnostique a carteira inteira localmente.",f_delay:"Atraso médio (dias)",f_late:"Entregas atrasadas (%)",f_defect:"Itens defeituosos (%)",f_premium:"Preço vs mercado (%)",f_response:"Tempo de resposta (horas)",f_dependency:"Dependência / participação (%)",recalc:"Rediagnosticar",try:"Diagnostique seus fornecedores",tryhint:"Cole JSON como o exemplo ({\\"suppliers\\":[...]}) e diagnostique localmente.",diagnose_btn:"Diagnosticar",limits:"Limites honestos: é um diagnóstico orientativo a partir dos números que você fornece. Não substitui auditoria ou consultoria profissional nem decisão contratual — confirme as causas com o fornecedor antes de agir.",ok:"Diagnóstico atualizado.",err:"JSON ou fornecedores inválidos.",dim_delay:"Atraso",dim_defects:"Defeitos",dim_cost:"Custo",dim_communication:"Comunicação",dim_dependency:"Dependência",dim_none:"—",sev_critical:"crítico",sev_high:"alto",sev_watch:"atenção",sev_low:"baixo",cause_healthy:"Sem gargalo relevante: siga monitorando e renove no prazo.",cause_delay:"O planejamento de entregas ou a capacidade do fornecedor não acompanha a demanda.",cause_defects:"O controle de qualidade na origem está deixando itens defeituosos passarem.",cause_cost:"Preço acima da referência de mercado, provavelmente sem cotação ou renegociação recente.",cause_communication:"Sem contato claro, SLA de resposta ou canal de visibilidade compartilhado.",cause_dependency:"Volume crítico demais concentrado numa única fonte.",cause_combo_delay_comm:"Atrasos somados a respostas lentas: planejamento fraco e sem visibilidade compartilhada dos pedidos.",cause_combo_lockin:"Dependência alta com preço acima do mercado: aprisionamento clássico, poucas alternativas na mesa.",act_delay_sla:"Combinar SLA de entrega com bônus/penalidade e revisão semanal de pontualidade",act_delay_forecast:"Compartilhar previsão móvel e reservar capacidade / estoque de segurança",act_defect_8d:"Abrir plano de ação corretiva (8D) com causa raiz e prazo",act_defect_inspection:"Iniciar inspeção de recebimento (amostragem AQL) até os defeitos caírem",act_cost_benchmark:"Comparar o preço com o mercado e renegociar",act_cost_tender:"Fazer cotação competitiva com pelo menos duas alternativas",act_comm_sla:"Nomear um contato único e combinar SLA de tempo de resposta",act_comm_channel:"Abrir canal/painel compartilhado de pedidos e problemas",act_dep_second:"Qualificar uma segunda fonte para os itens críticos",act_dep_split:"Dividir o volume (ex.: 70/30) e escrever um plano de saída",act_monitor:"Seguir monitorando trimestralmente; nenhuma ação agora",bottlenecks_label:"Gargalos",no_bottleneck:"nenhum acima do limite",risk_label:"risco",portfolio_actions:"Principais ações da carteira"},
es:{title:"Consultor de Proveedores",subtitle:"Un termómetro de cuellos de botella de tus proveedores — retraso, defectos, coste, comunicación y dependencia puntuados de 0 a 100, con causa probable y mejoras priorizadas. Local y privado.",k_suppliers:"Proveedores",k_avg:"Riesgo medio",k_critical:"Críticos",k_worst:"Proveedor más caliente",thermometers:"Termómetros de cuello de botella",therm_hint:"Haz clic en un proveedor para abrir su diagnóstico. El bulbo marca el riesgo general.",diagnosis:"Diagnóstico",cause_label:"Causa probable:",actions_label:"Mejoras priorizadas",horizon:"horizonte",days:"días",impact:"impacto",whatif:"Laboratorio qué-pasaría-si",whatif_hint:"Arrastra los controles del proveedor seleccionado y vuelve a diagnosticar toda la cartera localmente.",f_delay:"Retraso medio (días)",f_late:"Entregas retrasadas (%)",f_defect:"Artículos defectuosos (%)",f_premium:"Precio vs mercado (%)",f_response:"Tiempo de respuesta (horas)",f_dependency:"Dependencia / participación (%)",recalc:"Volver a diagnosticar",try:"Diagnostica tus proveedores",tryhint:"Pega JSON como el ejemplo ({\\"suppliers\\":[...]}) y diagnostica localmente.",diagnose_btn:"Diagnosticar",limits:"Límites honestos: es un diagnóstico orientativo a partir de los números que aportas. No sustituye una auditoría o consultoría profesional ni una decisión contractual — confirma las causas con el proveedor antes de actuar.",ok:"Diagnóstico actualizado.",err:"JSON o proveedores no válidos.",dim_delay:"Retraso",dim_defects:"Defectos",dim_cost:"Coste",dim_communication:"Comunicación",dim_dependency:"Dependencia",dim_none:"—",sev_critical:"crítico",sev_high:"alto",sev_watch:"atención",sev_low:"bajo",cause_healthy:"Sin cuello de botella relevante: sigue monitorizando y renueva a tiempo.",cause_delay:"La planificación de entregas o la capacidad del proveedor no sigue la demanda.",cause_defects:"El control de calidad en origen está dejando pasar artículos defectuosos.",cause_cost:"Precio por encima de la referencia de mercado, probablemente sin licitación ni renegociación reciente.",cause_communication:"Sin contacto claro, SLA de respuesta ni canal de visibilidad compartido.",cause_dependency:"Demasiado volumen crítico concentrado en una única fuente.",cause_combo_delay_comm:"Retrasos más respuestas lentas: planificación débil y sin visibilidad compartida de los pedidos.",cause_combo_lockin:"Dependencia alta con precio sobre el mercado: cautividad clásica, pocas alternativas sobre la mesa.",act_delay_sla:"Acordar un SLA de entrega con bonus/penalización y revisión semanal de puntualidad",act_delay_forecast:"Compartir una previsión móvil y reservar capacidad / stock de seguridad",act_defect_8d:"Abrir un plan de acción correctiva (8D) con causa raíz y plazo",act_defect_inspection:"Iniciar inspección de recepción (muestreo AQL) hasta que bajen los defectos",act_cost_benchmark:"Comparar el precio con el mercado y renegociar",act_cost_tender:"Hacer una licitación competitiva con al menos dos alternativas",act_comm_sla:"Nombrar un contacto único y acordar un SLA de tiempo de respuesta",act_comm_channel:"Abrir un canal/panel compartido de pedidos y problemas",act_dep_second:"Calificar una segunda fuente para los artículos críticos",act_dep_split:"Dividir el volumen (ej.: 70/30) y escribir un plan de salida",act_monitor:"Seguir monitorizando trimestralmente; ninguna acción ahora",bottlenecks_label:"Cuellos de botella",no_bottleneck:"ninguno sobre el límite",risk_label:"riesgo",portfolio_actions:"Principales acciones de la cartera"}};
let lang=localStorage.getItem("ara1246-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
const DIMS=["delay","defects","cost","communication","dependency"];
const FIELDS=[["avg_delay_days","f_delay",0,15,0.1],["late_pct","f_late",0,100,1],["defect_pct","f_defect",0,10,0.1],["price_premium_pct","f_premium",-20,40,1],["response_hours","f_response",0,96,1],["dependency_pct","f_dependency",0,100,1]];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function actionRow(a,t,showSupplier){return '<div class="action"><span class="pri '+a.priority+'">'+a.priority+'</span><span>'+
 (showSupplier?"<strong>"+esc(a.supplier)+"</strong> · ":"")+esc(t[a.action])+'</span><span class="meta">'+
 esc(t["dim_"+a.dimension])+" · "+t.horizon+" "+a.horizon_days+" "+t.days+" · "+t.impact+" "+a.impact+"</span></div>";}
function render(){const d=data,t=I18N[lang]; if(sel>=d.suppliers.length)sel=0;
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-avg").textContent=d.avg_risk;
 document.getElementById("k-crit").textContent=d.severity_counts.critical;
 document.getElementById("k-worst").textContent=d.worst_supplier+" · "+d.worst_risk;
 document.getElementById("list").innerHTML=d.suppliers.map((s,i)=>
  '<div class="thermo'+(i===sel?" sel":"")+'" data-i="'+i+'"><div class="row"><strong>'+esc(s.name)+
  '</strong><span class="sev '+s.severity+'">'+esc(t["sev_"+s.severity])+" · "+s.risk+'</span></div>'+
  '<div class="tube"><i style="width:'+s.risk+'%"></i></div>'+
  '<div class="meta" style="margin-top:8px">'+esc(s.category)+" · "+t.bottlenecks_label+": "+
  (s.bottlenecks.length?s.bottlenecks.map(b=>esc(t["dim_"+b])).join(", "):esc(t.no_bottleneck))+"</div></div>").join("");
 const s=d.suppliers[sel];
 document.getElementById("d-name").textContent=s.name;
 const sev=document.getElementById("d-sev"); sev.textContent=t["sev_"+s.severity]+" · "+t.risk_label+" "+s.risk; sev.className="sev "+s.severity;
 document.getElementById("d-meta").textContent=s.category+" · "+t.bottlenecks_label+": "+
  (s.bottlenecks.length?s.bottlenecks.map(b=>t["dim_"+b]).join(", "):t.no_bottleneck);
 document.getElementById("gauges").innerHTML=DIMS.map(dim=>
  '<div class="gauge"><b>'+s.scores[dim]+'</b><div class="vtube"><i style="height:'+s.scores[dim]+'%"></i></div><span>'+esc(t["dim_"+dim])+"</span></div>").join("");
 document.getElementById("d-cause").textContent=t[s.cause];
 document.getElementById("d-actions").innerHTML=s.actions.map(a=>actionRow(a,t,false)).join("");
 document.getElementById("top-actions").innerHTML=d.top_actions.map(a=>actionRow(a,t,true)).join("");
 document.getElementById("sliders").innerHTML=FIELDS.map(f=>
  '<label>'+esc(t[f[1]])+' <output id="o-'+f[0]+'">'+s.inputs[f[0]]+'</output>'+
  '<input type="range" id="s-'+f[0]+'" min="'+f[2]+'" max="'+f[3]+'" step="'+f[4]+'" value="'+s.inputs[f[0]]+'"></label>').join("");
 FIELDS.forEach(f=>{const el=document.getElementById("s-"+f[0]);
  el.oninput=()=>document.getElementById("o-"+f[0]).textContent=el.value;});
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
async function post(payload){const r=await fetch("/api/diagnose",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
 if(!r.ok)throw 0; return r.json();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1246-lang",lang);apply();});
document.getElementById("recalc").onclick=async()=>{try{
 const name=data.suppliers[sel].name;
 const suppliers=data.suppliers.map((s,i)=>{const base={name:s.name,category:s.category,...s.inputs};
  if(i===sel)FIELDS.forEach(f=>base[f[0]]=parseFloat(document.getElementById("s-"+f[0]).value)); return base;});
 data=await post({suppliers}); sel=Math.max(0,data.suppliers.findIndex(s=>s.name===name)); render();
 document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("run").onclick=async()=>{try{
 data=await post(JSON.parse(document.getElementById("input").value)); sel=0; render();
 document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({suppliers:[{name:"Prisma Componentes",category:"electronics",avg_delay_days:9,late_pct:58,defect_pct:6.4,price_premium_pct:18,response_hours:72,dependency_pct:82}]},null,2);
apply();
</script></body></html>
"""
