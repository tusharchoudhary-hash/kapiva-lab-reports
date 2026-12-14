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
("How do I see the lab report for my product?","Find the batch number printed on your pack and enter it in the box at the top of this page. You can view the lab report for that batch or download it as a PDF.",
 'Find the batch number printed on your pack and <a href="#batch-lookup" data-focus-batch>enter it in the box at the top of this page</a>. You can view the lab report for that batch or download it as a PDF. To browse every product, see <a href="lab-reports-library.html">all reports</a>.'),
("Where is the batch number on my Kapiva pack?","The batch number is printed on the pack along with the manufacturing date, expiry date and MRP. It is a mix of letters and numbers, for example KAGC-138.",
 'The batch number is printed on the pack along with the manufacturing date, expiry date and MRP. It is a mix of letters and numbers, for example KAGC-138. <a href="#find-batch">See where to look</a>.'),
("Who issues these reports?","Each report is issued by the testing laboratory named on it. The lab's name, its accreditation details where applicable and the report number are printed in the PDF.",None),
("What is each batch tested for?","It depends on the product and the batch. Reports can cover microbial safety, heavy metals, aflatoxins, pesticide residues and the level of key active compounds. The PDF lists exactly which tests were done for your batch, with the results and limits.",None),
("Why do you show the PDF instead of a summary?","So that what you see is exactly what the lab issued. Nothing is retyped or summarised, and the PDF is the single source for every test, result and limit.",None),
("How do I read my lab report?","Each test is listed with its result, and usually the method and the permitted limit. For contaminants, a lower result is better. BLQ means below the limit of quantification: the lab could not detect a measurable amount.",None),
("Why is my batch number showing as not found?","Check that you have entered the code exactly as printed. Reports may not yet be available for older batches or batches still being tested. If it is still not found, contact us on 1800-274-2575 or info@kapiva.in with a photo of your pack.",None)]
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
hc=hc.replace('<a href="lab-reports.html" {{CUR_LOOKUP}}>','<a href="#batch-lookup" id="seg-lookup">').replace('<a href="lab-reports-library.html" {{CUR_LIB}}>','<a href="#/library" id="seg-lib">')
fc=footer.replace('href="lab-reports.html"','href="#batch-lookup"')
s=open(SRC/'combined.src.html').read()
for k,v in [('{{REFINE_CSS}}',refine),('{{SHARED_CSS}}',css),('{{HEADER}}',hc),('{{FOOTER}}',fc),('{{DATA_JS}}',data),('{{FAQS}}',faqjs),('{{JSONLD}}',jsonld)]:
    s=s.replace(k,v)
s=s.replace('url("{{BANNER}}")','var(--leaf)').replace('<style>','<style>\n:root{--leaf:url("'+B+'")}',1).replace('{{BANNER}}',B).replace('{{ICON}}',I)
s=s.replace('lab-reports-library.html','#/library').replace('href="lab-reports.html"','href="#batch-lookup"')
assert '{{' not in s and 'lab-reports.html' not in s and 'lab-reports-library.html' not in s, 'leftover'
open(ROOT/'index.html','w').write(s); print('combined',len(s))
