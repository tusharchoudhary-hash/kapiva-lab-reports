"""Merges src/lookup.src.html + src/library.src.html into src/combined.src.html."""
from pathlib import Path
import builtins as _b
def open(f,m='r',*a,**k):
    if 'b' not in m: k.setdefault('encoding','utf-8')
    return _b.open(f,m,*a,**k)
ROOT=Path(__file__).resolve().parent.parent
SRC=ROOT/'src'
DIST=ROOT/'dist'
DIST.mkdir(exist_ok=True)
import re
L=open(SRC/'lookup.src.html').read(); B=open(SRC/'library.src.html').read()
def between(s,a,b,start=0):
    i=s.index(a,start)+len(a); return s[i:s.index(b,i)]
# CSS
l_css=between(L,'{{SHARED_CSS}}','</style>')
b_css=between(B,'{{SHARED_CSS}}','</style>')
l_css=l_css.replace('{{REFINE_CSS}}',''); b_css=b_css.replace('{{REFINE_CSS}}','')
# scope lookup table styles
l_css=l_css.replace('table{width:100%','.tbl-wrap table{width:100%').replace('\nth,td{','\n.tbl-wrap th,.tbl-wrap td{').replace('\nth{font','\n.tbl-wrap th{font').replace('\ntr:last-child td','\n.tbl-wrap tr:last-child td')
# mains
l_main=between(L,'{{HEADER}}','{{FOOTER}}').strip()
b_main=between(B,'{{HEADER}}','{{FOOTER}}').strip()
l_main=l_main.replace('<main class="wrap">','<main class="wrap" id="view-lookup">',1)
b_main=b_main.replace('<main class="wrap">','<main class="wrap" id="view-library" hidden>',1)
# move bulk bar inside library main
bulk_start=b_main.index('<div class="bulk"'); bulk_end=b_main.index('</div>',b_main.index('Download .zip',bulk_start))+6
bulk=b_main[bulk_start:bulk_end]; b_main=b_main[:bulk_start]+b_main[bulk_end:]
b_main=b_main.replace('</main>',bulk+'</main>',1)
# links
l_main=l_main.replace('href="lab-reports-library.html"','href="all/"')
b_main=b_main.replace('href="lab-reports.html"','href="./"')
# scripts
l_js=between(L,'<script>{{DATA_JS}}</script>\n<script>','</script>\n</body>')
b_js=between(B,'<script>{{DATA_JS}}</script>\n<script>','</script>\n</body>')
l_js=l_js.replace("const pb=$(\"#proto-btn\"), pp=$(\"#proto-panel\"); pb.onclick=()=>{ pp.hidden=!pp.hidden; pb.setAttribute(\"aria-expanded\",String(!pp.hidden)); };","window.kapivaLookup = code=>{ input.value=norm(code); const v=validate(); if(v) lookup(v); };")
b_js=b_js.replace("const pb=$(\"#proto-btn\"), pp=$(\"#proto-panel\"); pb.onclick=()=>{ pp.hidden=!pp.hidden; pb.setAttribute(\"aria-expanded\",String(!pp.hidden)); };","")
# the shell router owns navigation on the combined site
b_js=b_js.replace('window.addEventListener("hashchange",()=>{ readHash(); render(); });','')
assert 'lab-reports' not in b_js and 'lab-reports-library' not in l_js
router='''
(function(){
  const ROOT=window.LR_ROOT, LAB=window.KAPIVA_LAB;
  const vL=document.getElementById("view-lookup"), vB=document.getElementById("view-library");
  const segL=document.getElementById("seg-lookup"), segB=document.getElementById("seg-lib"), crumb=document.getElementById("crumb-tail");
  const META={
    lookup:["Kapiva Lab Reports by Batch Number: View and Download","Type the batch number from any Kapiva pack and open the original lab report for that batch. 1,223 reports for 38 products and packs. Updated 11 December 2026."],
    lib:["All Kapiva Lab Reports: 1,223 Batch PDFs in One Place","Browse every Kapiva lab report by health category and product. 1,223 original batch PDFs for 38 products and pack sizes. Updated 11 December 2026."]};
  const desc=document.querySelector('meta[name="description"]');
  /* Old #/library/... links move to clean paths */
  if(location.hash.indexOf("#/library")===0){ const [, , c, p]=location.hash.slice(1).split("/"); history.replaceState(null,"",ROOT+LAB.libHref(c||null,p||null)); }
  let cur=null;
  function route(){
    const h=location.hash, lib=LAB.libRoute().lib, next=lib?"lib":"lookup";
    vL.hidden=lib; vB.hidden=!lib; document.documentElement.classList.toggle("route-lib",lib);
    segL.removeAttribute("aria-current"); segB.removeAttribute("aria-current"); (lib?segB:segL).setAttribute("aria-current","page");
    crumb.innerHTML = lib ? '<a href="./">Lab Reports</a><span class="sep">/</span><span aria-current="page">All reports</span>' : '<span aria-current="page">Lab Reports</span>';
    document.title=META[next][0]; if(desc) desc.setAttribute("content",META[next][1]);
    if(h.indexOf("#check/")===0){ const code=decodeURIComponent(h.slice(7)); history.replaceState(null,"",ROOT+"#batch-lookup"); window.kapivaLookup(code); }
    else if(next!==cur){ const id=h.slice(1), el=!lib&&id&&document.getElementById(id);
      if(el) requestAnimationFrame(()=>el.scrollIntoView({behavior:"auto"})); else window.scrollTo(0,0); }
    if(!lib) document.getElementById("bulk").classList.remove("show");
    else if(window.kapivaLibRender) window.kapivaLibRender();
    cur=next;
  }
  window.LR_NAV=function(href){ const u=new URL(href,document.baseURI); if(u.href!==location.href) history.pushState(null,"",u); route(); };
  /* Links inside the lab-reports site change the view without a page load */
  document.addEventListener("click",e=>{
    if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey) return;
    const a=e.target.closest("a[href]"); if(!a||a.target||a.hasAttribute("download")) return;
    const u=new URL(a.href); if(u.origin!==location.origin||u.pathname.indexOf(ROOT)!==0) return;
    const rest=u.pathname.slice(ROOT.length);
    if(!(rest===""||rest==="index.html"||/^all(\\/|$)/.test(rest))) return;
    if(u.pathname===location.pathname && u.hash) return;   /* same page anchor: let the browser scroll */
    e.preventDefault(); history.pushState(null,"",u); route();
    if(u.hash.length>1){ const el=document.getElementById(u.hash.slice(1)); if(el) requestAnimationFrame(()=>el.scrollIntoView()); }
  });
  window.addEventListener("popstate",route); window.addEventListener("hashchange",route);
  route();
  const pb=document.getElementById("proto-btn"), pp=document.getElementById("proto-panel"); pb.onclick=()=>{ pp.hidden=!pp.hidden; pb.setAttribute("aria-expanded",String(!pp.hidden)); };
})();
'''
b_js=b_js.replace('  readHash(); render();\n','  window.kapivaLibRender=()=>{ readHash(); render(); };\n  readHash(); render();\n')
proto='''<div class="proto">
  <div class="proto-panel" id="proto-panel" hidden>
    <h4>Prototype notes</h4>
    <ul>
      <li>Real data: a snapshot of Kapiva's public lab-reports API for every SKU in D2C skus.xlsx: 38 SKUs, 1,223 batch PDFs. Categories are kapiva.in's concern categories, matched by SKU name.</li>
      <li>The page shows only product, batch and category. Results, tests, dates and lab details live in the PDF only: a review of 50 sample PDFs found they vary by batch.</li>
      <li>Try: <b>KAGC-138</b>, <b>KSGR-107</b>, <b>DF260301</b>, <b>VHKP26KJ008</b>, <b>KSGC-999</b> (not found), <b>ERR-10</b> (network error), <b>AB</b> (bad format).</li>
      <li>Certification marks need confirmation and usage rights. Bulk .zip download needs a backend endpoint.</li>
    </ul>
  </div>
  <button class="proto-btn" id="proto-btn" aria-expanded="false" aria-controls="proto-panel">Prototype notes</button>
</div>'''
l_main=re.sub(r'<div class="proto">.*?</div>\s*</div>\s*$','',l_main,flags=re.S) if '<div class="proto">' in l_main else l_main
b_main=re.sub(r'<div class="proto">.*?</button>\s*</div>','',b_main,flags=re.S)
head=L[:L.index('{{SHARED_CSS}}')]
out=head+'{{SHARED_CSS}}'+l_css+'\n/* ===== Library view ===== */'+b_css+'''
{{REFINE_CSS}}
/* Pick the view before first paint, so a refresh on All reports never flashes the batch page */
html.route-lib #view-lookup{display:none}
html.route-lib #view-library{display:block}
</style>

<script type="application/ld+json">{{JSONLD}}</script>
</head>
<body>
{{HEADER}}
'''+l_main+'\n'+b_main+'\n{{FOOTER}}\n'+proto+'\n<script>{{DATA_JS}}</script>\n<script>'+l_js+'</script>\n<script>'+b_js+'</script>\n<script>'+router+'</script>\n</body>\n</html>\n'
BASE_JS=r'''<script>/* Clean URLs: the site root is the folder above /all/; every relative link and asset resolves from it */
(function(){var b=document.querySelector("base"),p=location.pathname,i=p.search(/\/all(\/|$)/),root;
if(b){root=new URL(b.href).pathname}else{root=i>-1?p.slice(0,i+1):p.replace(/[^\/]*$/,"");document.write('<base href="'+root+'">');}
window.LR_ROOT=root;window.LR_PATHS=true;
if(i>-1||location.hash.indexOf("#/library")===0)document.documentElement.classList.add("route-lib");})();</script>'''
out=out.replace('<meta charset="utf-8">','<meta charset="utf-8">\n'+BASE_JS,1)
open(SRC/'combined.src.html','w').write(out)
print('proto in mains:', '<div class="proto">' in l_main, '<div class="proto">' in b_main)
