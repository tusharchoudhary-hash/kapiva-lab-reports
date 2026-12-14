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
bulk_start=b_main.index('<div class="bulk"'); bulk_end=b_main.index('</div>',b_main.index('Download .zip'))+6
bulk=b_main[bulk_start:bulk_end]; b_main=b_main[:bulk_start]+b_main[bulk_end:]
b_main=b_main.replace('</main>',bulk+'</main>',1)
# links
l_main=l_main.replace('href="lab-reports-library.html"','href="#/library"')
b_main=b_main.replace('href="lab-reports.html"','href="#batch-lookup"')
# scripts
l_js=between(L,'<script>{{DATA_JS}}</script>\n<script>','</script>\n</body>')
b_js=between(B,'<script>{{DATA_JS}}</script>\n<script>','</script>\n</body>')
l_js=l_js.replace('`lab-reports-library.html#/${d.categoryId}/${d.productId}`','`#/library/${d.categoryId}/${d.productId}`')
l_js=l_js.replace("const pb=$(\"#proto-btn\"), pp=$(\"#proto-panel\"); pb.onclick=()=>{ pp.hidden=!pp.hidden; pb.setAttribute(\"aria-expanded\",String(!pp.hidden)); };","window.kapivaLookup = code=>{ input.value=norm(code); const v=validate(); if(v) lookup(v); };")
b_js=b_js.replace("const pb=$(\"#proto-btn\"), pp=$(\"#proto-panel\"); pb.onclick=()=>{ pp.hidden=!pp.hidden; pb.setAttribute(\"aria-expanded\",String(!pp.hidden)); };","")
b_js=b_js.replace('const [,c,p] = location.hash','const [,lib,c,p] = location.hash')
b_js=b_js.replace('`#/${cat}${prod?"/"+prod:""}` : "#/"','`#/library/${cat}${prod?"/"+prod:""}` : "#/library"')
b_js=b_js.replace('href="#/"','href="#/library"').replace('`#/${','`#/library/${').replace('href="#/${','href="#/library/${')
b_js=b_js.replace('lab-reports.html?batch=${encodeURIComponent(f.batch)}','#check/${encodeURIComponent(f.batch)}')
b_js=b_js.replace('window.addEventListener("hashchange",()=>{ readHash(); render(); });','window.addEventListener("hashchange",()=>{ if(!location.hash.startsWith("#/library")) return; readHash(); render(); });')
assert 'lab-reports' not in b_js and 'lab-reports-library' not in l_js
router='''
(function(){
  const vL=document.getElementById("view-lookup"), vB=document.getElementById("view-library");
  const segL=document.getElementById("seg-lookup"), segB=document.getElementById("seg-lib"), crumb=document.getElementById("crumb-tail");
  let cur=null;
  function route(){
    const h=location.hash; const lib=h.startsWith("#/library");
    const next = lib?"lib":"lookup";
    vL.hidden=lib; vB.hidden=!lib; document.documentElement.classList.toggle("route-lib",lib);
    segL.toggleAttribute("aria-current",!lib); segB.toggleAttribute("aria-current",lib);
    if(!lib){ segL.setAttribute("aria-current","page"); } else { segB.setAttribute("aria-current","page"); }
    crumb.innerHTML = lib ? '<a href="#batch-lookup">Lab Reports</a><span class="sep">/</span><span aria-current="page">All reports</span>' : '<span aria-current="page">Lab Reports</span>';
    document.title = lib ? "All Lab Reports | Kapiva" : "Lab Reports by Batch Number | Kapiva";
    if(h.startsWith("#check/")){ const code=decodeURIComponent(h.slice(7)); history.replaceState(null,"","#batch-lookup"); window.kapivaLookup(code); }
    else if(next!==cur){
      const id=h.slice(1); const el = !lib && id && document.getElementById(id);
      if(el) requestAnimationFrame(()=>el.scrollIntoView({behavior:"auto"})); else window.scrollTo(0,0);
    }
    if(!lib) document.getElementById("bulk").classList.remove("show");
    else if(window.kapivaLibRender) window.kapivaLibRender();
    cur=next;
  }
  window.addEventListener("hashchange",route); route();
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
<script>if(location.hash.indexOf("#/library")===0)document.documentElement.classList.add("route-lib");</script>
<script type="application/ld+json">{{JSONLD}}</script>
</head>
<body>
{{HEADER}}
'''+l_main+'\n'+b_main+'\n{{FOOTER}}\n'+proto+'\n<script>{{DATA_JS}}</script>\n<script>'+l_js+'</script>\n<script>'+b_js+'</script>\n<script>'+router+'</script>\n</body>\n</html>\n'
open(SRC/'combined.src.html','w').write(out)
print('proto in mains:', '<div class="proto">' in l_main, '<div class="proto">' in b_main)
