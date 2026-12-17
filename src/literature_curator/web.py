"""Trilingual page for ARA 1330 (EN default, PT, ES) — bordeaux classic shelf."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1330 — Literature Curator</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;background:radial-gradient(900px 520px at 8% -10%,#5b0f26,transparent),radial-gradient(820px 520px at 112% 112%,#3d0a1e,transparent),#16040b;color:#fdf2e3}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,235,220,.07);border:1px solid rgba(232,179,75,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#f3c6d3;font-weight:700;cursor:pointer;font-family:inherit}
.pill button.on{background:linear-gradient(90deg,#9f1239,#e8b34b);color:#2a060f}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;color:#fdf2e3}.sub{color:#e5b8c4;max-width:740px;line-height:1.6}
.grid{display:grid;grid-template-columns:1.3fr 1fr;gap:18px;margin-top:22px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,235,220,.055);border:1px solid rgba(232,179,75,.28);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
h2{color:#e8b34b;font-size:21px;margin:4px 0 14px}
.shelf{display:flex;align-items:flex-end;gap:5px;min-height:300px;padding:18px 10px 0;overflow-x:auto}
.spine{flex:1 0 34px;min-width:34px;border-radius:6px 6px 2px 2px;cursor:pointer;position:relative;border:2px solid rgba(0,0,0,.45);transition:transform .18s,box-shadow .18s;display:flex;align-items:flex-start;justify-content:center;padding-top:16px}
.spine:hover{transform:translateY(-8px)}
.spine.sel{border-color:#e8b34b;box-shadow:0 0 0 2px #e8b34b,0 14px 28px rgba(0,0,0,.55);transform:translateY(-10px)}
.spine.picked{outline:3px solid #fb7185;outline-offset:2px}
.spine span{writing-mode:vertical-rl;font-size:11px;letter-spacing:.06em;color:#fdf2e3;text-shadow:0 1px 2px #000;max-height:190px;overflow:hidden;white-space:nowrap}
.spine:before,.spine:after{content:"";position:absolute;left:0;right:0;height:4px;background:#e8b34b;opacity:.85}
.spine:before{top:9px}.spine:after{bottom:16px}
.plank{height:16px;border-radius:4px;background:linear-gradient(#6b3410,#3d1c07);box-shadow:0 10px 22px rgba(0,0,0,.6)}
.years{display:flex;gap:5px;padding:6px 10px 0}.years div{flex:1 0 34px;min-width:34px;text-align:center;font-size:11px;color:#e5b8c4;font-family:monospace}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:14px}
.kpi{background:rgba(255,235,220,.05);border:1px solid rgba(232,179,75,.25);border-radius:20px;padding:16px}
.kpi b{font-size:29px;display:block;color:#fdf2e3}.kpi span{color:#e5b8c4;font-size:11px;text-transform:uppercase;letter-spacing:.09em}
.ficha{display:flex;flex-wrap:wrap;gap:6px 10px;justify-content:space-between;padding:12px 15px;border-radius:15px;background:rgba(255,235,220,.05);margin-top:9px;cursor:pointer;border:1px solid transparent}
.ficha.sel{border-color:#e8b34b}.ficha em{color:#e8b34b;font-style:normal;font-weight:700}
.detail{margin-top:16px;padding:16px;border-radius:18px;background:linear-gradient(140deg,rgba(159,18,57,.35),rgba(232,179,75,.10));border:1px solid rgba(232,179,75,.4);line-height:1.6}
.detail h3{margin:0 0 4px;font-size:23px}.detail .meta{color:#f3c6d3}
.tag{display:inline-block;border:1px solid rgba(232,179,75,.55);color:#f6d488;border-radius:999px;padding:2px 10px;margin:3px 3px 0 0;font-size:12px}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(232,179,75,.35);background:#1d0510;color:#fdf2e3;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#9f1239,#e8b34b);color:#2a060f;cursor:pointer;margin-top:12px;font-family:inherit}
.note{color:#d8a3b2;font-size:14px;line-height:1.6;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px;color:#e8b34b">ARA 1330</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="shelf"></h2>
<div class="shelf" id="shelf"></div><div class="plank"></div><div class="years" id="years"></div>
<p class="note" data-i18n="shelfhint"></p>
<div class="detail" id="detail"></div></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="catalog"></span><b id="k-catalog">–</b></div>
<div class="kpi"><span data-i18n="selected"></span><b id="k-selected">–</b></div>
<div class="kpi"><span data-i18n="diversity"></span><b id="k-diversity">–</b></div>
<div class="kpi"><span data-i18n="pages"></span><b id="k-pages">–</b></div>
<div class="kpi"><span data-i18n="hours"></span><b id="k-hours">–</b></div>
<div class="kpi"><span data-i18n="avgscore"></span><b id="k-avg">–</b></div></div>
<h2 style="margin-top:22px" data-i18n="cards"></h2><div id="cards"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="curate"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Literature Curator",subtitle:"A bordeaux classic shelf that selects and contextualizes a literature collection — scored by theme, era and diversity, private and offline.",shelf:"The curated shelf",shelfhint:"Spine height is the score; gold outline marks the balanced selection. Click a spine or a card for its context card.",indicators:"Collection indicators",catalog:"In catalog",selected:"Selected",diversity:"Diversity index",pages:"Selected pages",hours:"Reading hours",avgscore:"Average score",cards:"Selection cards",try:"Curate your collection",tryhint:'Paste JSON like the example ({"works":[...],"themes":["memory"],"size":6}) and curate locally.',curate:"Curate",limits:"Honest limits: scores are a transparent heuristic over the data you provide (theme fit, your acclaim rating, length, diversity bonuses) — a curation aid, not literary criticism or a canon. Page counts vary by edition.",score:"score",reading:"reading hours",genre_novel:"novel",genre_novella:"novella",genre_poetry:"poetry",genre_drama:"drama",genre_short_stories:"short stories",genre_essay:"essay",genre_memoir:"memoir",era_early:"early classics",era_enlightenment:"Enlightenment",era_nineteenth:"19th century",era_modernist:"modernist era",era_contemporary:"contemporary",era_current:"21st century",reason_theme:"matches your themes",reason_acclaim:"highly acclaimed",reason_new_era:"opens a new era",reason_new_origin:"new origin",reason_new_genre:"new genre",reason_compact:"compact read",ok:"Shelf updated.",err:"Invalid JSON or works."},
pt:{title:"Curador de Literatura",subtitle:"Estante clássica bordô que seleciona e contextualiza um acervo de literatura — pontuação por tema, época e diversidade, privado e offline.",shelf:"A estante curada",shelfhint:"A altura da lombada é a pontuação; o contorno dourado marca a seleção equilibrada. Clique numa lombada ou cartão para ver a ficha de contexto.",indicators:"Indicadores do acervo",catalog:"No acervo",selected:"Selecionadas",diversity:"Índice de diversidade",pages:"Páginas selecionadas",hours:"Horas de leitura",avgscore:"Pontuação média",cards:"Fichas da seleção",try:"Faça a curadoria do seu acervo",tryhint:'Cole JSON como o exemplo ({"works":[...],"themes":["memory"],"size":6}) e faça a curadoria localmente.',curate:"Fazer curadoria",limits:"Limites honestos: a pontuação é uma heurística transparente sobre os dados que você fornece (tema, sua nota de aclamação, extensão, bônus de diversidade) — apoio à curadoria, não crítica literária nem cânone. Páginas variam por edição.",score:"pontos",reading:"horas de leitura",genre_novel:"romance",genre_novella:"novela",genre_poetry:"poesia",genre_drama:"teatro",genre_short_stories:"contos",genre_essay:"ensaio",genre_memoir:"memórias",era_early:"clássicos antigos",era_enlightenment:"Iluminismo",era_nineteenth:"século XIX",era_modernist:"era modernista",era_contemporary:"contemporânea",era_current:"século XXI",reason_theme:"combina com seus temas",reason_acclaim:"muito aclamada",reason_new_era:"abre uma nova época",reason_new_origin:"nova origem",reason_new_genre:"novo gênero",reason_compact:"leitura compacta",ok:"Estante atualizada.",err:"JSON ou obras inválidos."},
es:{title:"Curador de Literatura",subtitle:"Estantería clásica burdeos que selecciona y contextualiza una colección de literatura — puntuación por tema, época y diversidad, privado y sin conexión.",shelf:"La estantería curada",shelfhint:"La altura del lomo es la puntuación; el contorno dorado marca la selección equilibrada. Haz clic en un lomo o una ficha para ver su ficha de contexto.",indicators:"Indicadores de la colección",catalog:"En el catálogo",selected:"Seleccionadas",diversity:"Índice de diversidad",pages:"Páginas seleccionadas",hours:"Horas de lectura",avgscore:"Puntuación media",cards:"Fichas de la selección",try:"Cura tu colección",tryhint:'Pega JSON como el ejemplo ({"works":[...],"themes":["memory"],"size":6}) y cura localmente.',curate:"Curar",limits:"Límites honestos: la puntuación es una heurística transparente sobre los datos que aportas (tema, tu nota de aclamación, extensión, bonificaciones de diversidad) — apoyo a la curaduría, no crítica literaria ni canon. Las páginas varían por edición.",score:"puntos",reading:"horas de lectura",genre_novel:"novela",genre_novella:"novela corta",genre_poetry:"poesía",genre_drama:"teatro",genre_short_stories:"cuentos",genre_essay:"ensayo",genre_memoir:"memorias",era_early:"clásicos antiguos",era_enlightenment:"Ilustración",era_nineteenth:"siglo XIX",era_modernist:"era modernista",era_contemporary:"contemporánea",era_current:"siglo XXI",reason_theme:"coincide con tus temas",reason_acclaim:"muy aclamada",reason_new_era:"abre una nueva época",reason_new_origin:"nuevo origen",reason_new_genre:"nuevo género",reason_compact:"lectura compacta",ok:"Estantería actualizada.",err:"JSON u obras no válidos."}};
let lang=localStorage.getItem("ara1330-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,picked=null;
const COLORS=["#7f1d3a","#9f1239","#b45309","#5b2333","#881337","#a16207","#6d28d9","#7c2d12","#be123c","#854d0e","#701a3a","#93335c"];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-catalog").textContent=d.catalog_count;
 document.getElementById("k-selected").textContent=d.size;
 document.getElementById("k-diversity").textContent=d.diversity_index;
 document.getElementById("k-pages").textContent=d.total_pages;
 document.getElementById("k-hours").textContent=d.total_reading_hours;
 document.getElementById("k-avg").textContent=d.average_score;
 const chosen=new Set(d.selection.map(c=>c.title));
 const shelf=[...d.ranked].sort((a,b)=>a.year-b.year||a.title.localeCompare(b.title));
 if(!picked||!shelf.some(c=>c.title===picked))picked=d.selection[0].title;
 document.getElementById("shelf").innerHTML=shelf.map((c,i)=>
  '<div class="spine'+(chosen.has(c.title)?" sel":"")+(c.title===picked?" picked":"")+'" data-title="'+esc(c.title)+'" title="'+esc(c.title)+" — "+esc(c.author)+'" style="height:'+Math.round(120+c.score*1.7)+'px;background:linear-gradient(90deg,rgba(0,0,0,.45),'+COLORS[i%COLORS.length]+' 35%,'+COLORS[i%COLORS.length]+' 70%,rgba(0,0,0,.5))"><span>'+esc(c.title)+'</span></div>').join("");
 document.getElementById("years").innerHTML=shelf.map(c=>"<div>"+c.year+"</div>").join("");
 document.getElementById("cards").innerHTML=d.selection.map(c=>
  '<div class="ficha'+(c.title===picked?" sel":"")+'" data-title="'+esc(c.title)+'"><span><strong>'+esc(c.title)+'</strong> · '+esc(c.author)+'</span><em>'+c.score+" "+t.score+"</em><span>"+c.year+" · "+t["era_"+c.era]+" · "+t["genre_"+c.genre]+" · "+esc(c.origin)+"</span></div>").join("");
 const sel=d.selection.find(c=>c.title===picked);
 const c=sel||shelf.find(x=>x.title===picked);
 const reasons=sel?sel.reasons:[];
 document.getElementById("detail").innerHTML="<h3>"+esc(c.title)+"</h3>"+
  '<div class="meta">'+esc(c.author)+" · "+c.year+" · "+t["era_"+c.era]+" · "+t["genre_"+c.genre]+" · "+esc(c.origin)+" · "+c.pages+" p. · "+c.reading_hours+" "+t.reading+" · "+c.score+" "+t.score+"</div>"+
  "<div>"+c.themes.map(x=>'<span class="tag">'+esc(x)+"</span>").join("")+
  reasons.map(r=>'<span class="tag">'+esc(t["reason_"+r]||r)+"</span>").join("")+"</div>";
 document.querySelectorAll("[data-title]").forEach(e=>e.onclick=()=>{picked=e.dataset.title;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1330-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/curate",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); picked=null; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({"works":[{"title":"Dom Casmurro","author":"Machado de Assis",year:1899,genre:"novel",themes:["love","memory"],origin:"Brazil",pages:256,acclaim:9.4},{"title":"The Aleph","author":"Jorge Luis Borges",year:1949,genre:"short_stories",themes:["time","memory"],origin:"Argentina",pages:224,acclaim:9.4}],themes:["memory","identity"],size:2},null,2);
apply();
</script></body></html>
"""
