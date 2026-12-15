"""Builds dist/ (two standalone pages) and index.html (single-file app) from src/."""
from pathlib import Path
import builtins as _b
def open(f,m='r',*a,**k):
    if 'b' not in m: k.setdefault('encoding','utf-8')
    return _b.open(f,m,*a,**k)
ROOT=Path(__file__).resolve().parent.parent
SRC=ROOT/'src'
DIST=ROOT/'dist'
DIST.mkdir(exist_ok=True)
import base64, json, re
B='data:image/jpeg;base64,'+base64.b64encode(open(ROOT/'assets/hero/hero-herbs-portrait.jpg','rb').read()).decode()
I='data:image/png;base64,'+base64.b64encode(open(ROOT/'assets/brand/favicon.png','rb').read()).decode()
css=open(SRC/'shared.css').read()
refine=open(SRC/'refine.css').read()
parts=open(SRC/'partials.html').read()
header=parts.split('<!--HEADER-->')[1].split('<!--FOOTER-->')[0]
footer=parts.split('<!--FOOTER-->')[1].split('<!--END-->')[0]
data=open(SRC/'catalog.js').read()+chr(10)+open(SRC/'data.js').read()+chr(10)+open(SRC/'viewer.js').read()
FAQ=[
("Where is the batch number on a Kapiva pack?","Beside the MFG and EXP dates, marked \"B.No.\" or \"Batch No.\" On bottles, check the bottom of the back label. On cartons, the side or bottom panel.",None),
("Does Kapiva publish a lab report for every batch?","Yes. Kapiva publishes a lab report for every batch. Find the B.No. on the pack, type the code into the search box on this page, and the report for that exact batch opens. Can't find a batch? Check the code once more, or email a photo of the pack to info@kapiva.in.",None),
("Are Kapiva products tested by a third-party lab?","Yes. Every batch goes to an independent, third-party lab accredited by NABL. Kapiva chooses the lab but has no control over the testing or the results. Each report goes online exactly as the lab issued it.",None),
("Do Kapiva products contain heavy metals?","Every batch of every Kapiva product is tested for heavy metals: lead, arsenic, mercury and cadmium. If any result goes above the permitted limit set under AYUSH guidelines, that batch is discarded and never goes out for sale. The heavy metal results for every batch are printed in the PDF, so anyone can open the report and check the numbers.",None),
("What does BLQ mean on a lab report?","Below the limit of quantification. The lab found too little to measure, or none at all. ND, not detected, means much the same.",None),
("What are the safe limits for heavy metals in Ayurvedic products?","Under India's AYUSH Standard Mark scheme: lead 10 ppm, arsenic 3 ppm, mercury 1 ppm, cadmium 0.3 ppm.",None),
("Why show the PDF and not a summary?","Retyping invites mistakes. The original PDF keeps the lab's name, dates, methods and every result exactly as issued.",None),
("Can a lab report replace medical advice?","No. A report shows quality, not suitability. Check with a doctor before starting any supplement.",None),
]
faqjs=json.dumps([{"q":q,"a":a,**({"html":h} if h else {})} for q,a,h in FAQ],ensure_ascii=False)
jsonld=json.dumps({"@context":"https://schema.org","@graph":[
 {"@type":"Organization","name":"Kapiva","url":"https://www.kapiva.in","legalName":"Adret Retail Private Limited","telephone":"1800-274-2575","email":"info@kapiva.in"},
 {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://www.kapiva.in/"},{"@type":"ListItem","position":2,"name":"Lab Reports","item":"https://www.kapiva.in/lab-reports/"}]},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a,_ in FAQ]}]},ensure_ascii=False)
def build(src,out,crumbs,cur):
    h=header.replace('{{CRUMBS}}',crumbs).replace('{{CUR_LOOKUP}}','aria-current="page"' if cur=='l' else '').replace('{{CUR_LIB}}','aria-current="page"' if cur=='b' else '')
    s=open(SRC/src).read()
    for k,v in [('{{REFINE_CSS}}',refine),('{{SHARED_CSS}}',css),('{{HEADER}}',h),('{{FOOTER}}',footer),('{{DATA_JS}}',data),('{{FAQS}}',faqjs),('{{JSONLD}}',jsonld)]:
        s=s.replace(k,v)
    s=s.replace('url("{{BANNER}}")','var(--leaf)').replace('<style>','<style>\n:root{--leaf:url("'+B+'")}',1)
    s=s.replace('{{BANNER}}',B).replace('{{ICON}}',I)
    assert '{{' not in s, re.findall(r'\{\{\w+\}\}',s)
    open(out,'w').write(s); print(out,len(s))
build('lookup.src.html',str(DIST/'lab-reports.html'),'<a href="https://www.kapiva.in">Home</a><span class="sep">/</span><span aria-current="page">Lab Reports</span>','l')
build('library.src.html',str(DIST/'lab-reports-library.html'),'<a href="https://www.kapiva.in">Home</a><span class="sep">/</span><a href="lab-reports.html">Lab Reports</a><span class="sep">/</span><span aria-current="page">All reports</span>','b')
# Combined single-file app
hc=header.replace('{{CRUMBS}}','<a href="https://www.kapiva.in">Home</a><span class="sep">/</span><span id="crumb-tail"></span>')
hc=hc.replace('<a href="lab-reports.html" {{CUR_LOOKUP}}>','<a href="./" id="seg-lookup">').replace('<a href="lab-reports-library.html" {{CUR_LIB}}>','<a href="all/" id="seg-lib">')
fc=footer.replace('href="lab-reports.html"','href="./"')
s=open(SRC/'combined.src.html').read()
for k,v in [('{{REFINE_CSS}}',refine),('{{SHARED_CSS}}',css),('{{HEADER}}',hc),('{{FOOTER}}',fc),('{{DATA_JS}}',data),('{{FAQS}}',faqjs),('{{JSONLD}}',jsonld)]:
    s=s.replace(k,v)
s=s.replace('url("{{BANNER}}")','var(--leaf)').replace('<style>','<style>\n:root{--leaf:url("'+B+'")}',1).replace('{{BANNER}}',B).replace('{{ICON}}',I)
s=s.replace('lab-reports-library.html','all/').replace('href="lab-reports.html"','href="./"')
assert '{{' not in s and 'lab-reports.html' not in s and 'lab-reports-library.html' not in s, 'leftover'
open(ROOT/'index.html','w').write(s); print('combined',len(s))
# Clean URLs on static hosting: every library address gets a copy of the app with a relative <base> (so assets load from the site root)
import subprocess, shutil
routes=subprocess.run(['node','-e','global.window={};eval(require("fs").readFileSync(process.argv[1],"utf8"));const L=window.KAPIVA_LAB;window.LR_PATHS=true;const r=["all/"];L.catalog.forEach(c=>{r.push(L.libHref(c.id));c.products.forEach(p=>r.push(L.libHref(c.id,p.id)));});console.log(r.join("\\n"))',str(SRC/'_routes.js')] if (open(SRC/'_routes.js','w').write(data) or True) else [],capture_output=True,text=True,check=True).stdout.split()
(SRC/'_routes.js').unlink()
if (ROOT/'all').exists(): shutil.rmtree(ROOT/'all')
for r in routes:
    d=ROOT/r; d.mkdir(parents=True,exist_ok=True)
    up='../'*r.strip('/').count('/')+'../'
    open(d/'index.html','w').write(s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<base href="'+up+'">',1))
open(ROOT/'404.html','w').write(s)
print('routes',len(routes))
