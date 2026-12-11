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
parts=open(SRC/'partials.html').read()
header=parts.split('<!--HEADER-->')[1].split('<!--FOOTER-->')[0]
footer=parts.split('<!--FOOTER-->')[1].split('<!--END-->')[0]
data=open(SRC/'catalog.js').read()+chr(10)+open(SRC/'data.js').read()
FAQ=[
("How do I see the lab report for my product?","Find the batch number printed on your pack and enter it in the box at the top of this page. You will see every lab report for that batch and can open or download each one as a PDF.",
 'Find the batch number printed on your pack and <a href="#batch-lookup" data-focus-batch>enter it in the box at the top of this page</a>. You will see every lab report for that batch and can open or download each one as a PDF. To browse every product, see <a href="lab-reports-library.html">all reports</a>.'),
("Where is the batch number on my Kapiva pack?","The batch number is printed on the pack along with the manufacturing date, expiry date and MRP. It usually starts with letters followed by numbers, for example KSGC-130.",
 'The batch number is printed on the pack along with the manufacturing date, expiry date and MRP. It usually starts with letters followed by numbers, for example KSGC-130. <a href="#find-batch">See where to look</a>.'),
("Are these reports from an independent lab?","Yes. Reports are issued by independent, NABL-accredited third-party laboratories. Each report carries the lab's accreditation number and a Unique Lab Report (ULR) number that you can check on the NABL website.",None),
("What is each batch tested for?","Depending on the product, batches are tested for microbial safety, heavy metals, aflatoxins, pesticide residues and the level of key bioactive compounds. The exact parameters, methods, limits and results are listed in each report.",None),
("Why does testing for heavy metals and microbes matter?","Herbs and natural resins can pick up heavy metals such as lead, arsenic, cadmium and mercury from soil and water, and microbes during handling. Testing every batch confirms these stay within the limits set by Indian and global standards.",None),
("How do I read my lab report?","Each report lists the test parameter, the method used, the result and the permitted limit. For contaminants, a lower result is better; BLQ means below the limit of quantification, so the lab could not detect a measurable amount. For bioactives, the result shows how much of the active compound is present.",None),
("Why is my batch number showing as not found?","Check that you have entered the code exactly as printed, including any hyphen. Reports may not yet be available for older batches or batches still under testing. If it still is not found, contact us on 1800-274-2575 or info@kapiva.in with a photo of your pack.",None),
("How often are tests done?","Every production batch is sent for testing before it is released, so each batch has its own report.",None)]
faqjs=json.dumps([{"q":q,"a":a,**({"html":h} if h else {})} for q,a,h in FAQ],ensure_ascii=False)
jsonld=json.dumps({"@context":"https://schema.org","@graph":[
 {"@type":"Organization","name":"Kapiva","url":"https://www.kapiva.in","legalName":"Adret Retail Private Limited","telephone":"1800-274-2575","email":"info@kapiva.in"},
 {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://www.kapiva.in/"},{"@type":"ListItem","position":2,"name":"Lab Reports","item":"https://www.kapiva.in/lab-reports/"}]},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a,_ in FAQ]}]},ensure_ascii=False)
def build(src,out,crumbs,cur):
    h=header.replace('{{CRUMBS}}',crumbs).replace('{{CUR_LOOKUP}}','aria-current="page"' if cur=='l' else '').replace('{{CUR_LIB}}','aria-current="page"' if cur=='b' else '')
    s=open(SRC/src).read()
    for k,v in [('{{SHARED_CSS}}',css),('{{HEADER}}',h),('{{FOOTER}}',footer),('{{DATA_JS}}',data),('{{FAQS}}',faqjs),('{{JSONLD}}',jsonld)]:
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
for k,v in [('{{SHARED_CSS}}',css),('{{HEADER}}',hc),('{{FOOTER}}',fc),('{{DATA_JS}}',data),('{{FAQS}}',faqjs),('{{JSONLD}}',jsonld)]:
    s=s.replace(k,v)
s=s.replace('url("{{BANNER}}")','var(--leaf)').replace('<style>','<style>\n:root{--leaf:url("'+B+'")}',1).replace('{{BANNER}}',B).replace('{{ICON}}',I)
s=s.replace('lab-reports-library.html','#/library').replace('href="lab-reports.html"','href="#batch-lookup"')
assert '{{' not in s and 'lab-reports.html' not in s and 'lab-reports-library.html' not in s, 'leftover'
open(ROOT/'index.html','w').write(s); print('combined',len(s))
