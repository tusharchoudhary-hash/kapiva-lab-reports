/* ---------- Prototype data ----------
   Real data: window.KAPIVA_SNAPSHOT (src/catalog.js), a snapshot of Kapiva's public lab-reports API
   (https://dashboard.kapiva.tech/kapiva/lab-reports?productId=<UC code>, read-only, the endpoint
   kapivalife.com uses) for every SKU in "D2C skus.xlsx". Rebuild it with scripts/build_catalog.py.
   Categories are kapiva.in's concern categories; SKUs are placed by keywords in their names.
   Only product, batch and category are shown: tests, results, dates and lab details stay in each PDF.
   `date` is used only to keep API order; it is not a real test date. */
window.KAPIVA_LAB = (function(){
  const SNAP =window.KAPIVA_SNAPSHOT || {categories:[]};
  const CATALOG = SNAP.categories;
  /* Content fixes from the brand team (Dec 2026) */
  const RENAME = {"Himalaya Shilajit 40 Grams":"Himalayan Shilajit Resin (40 g)","Him Foods Shilajit Gold Resin - 20G":"Himalayan Shilajit Resin (20 g)"};
  const all = CATALOG.flatMap(c=>c.products);
  all.forEach(p=>{ if(RENAME[p.name]) p.name = RENAME[p.name]; });
  { // Karela Jamun batches filed under Dia Free Juice in the API
    const df=all.find(p=>p.id==="JUI122"), kj=all.find(p=>p.id==="JUI119");
    if(df&&kj) ["VHKP26KJ371","VHKP26KJ372"].forEach(b=>{ const i=df.batches.indexOf(b); if(i>-1){ df.batches.splice(i,1); kj.batches.push(b); kj.pdfs[b]=df.pdfs[b]; delete df.pdfs[b]; } });
  }
  CATALOG.forEach(c=>{ c.name = c.name.replace(" & "," and "); });
  const size = c=>c.products.reduce((n,p)=>n+p.batches.length,0);
  CATALOG.sort((a,b)=>size(b)-size(a));
  /* Readable URL slugs, unique within a category */
  const slugify = t => String(t).toLowerCase().replace(/&/g," and ").replace(/[^a-z0-9]+/g,"-").replace(/^-+|-+$/g,"");
  CATALOG.forEach(c=>{ const seen={}; c.products.forEach(p=>{ let s=slugify(p.name)||p.id.toLowerCase(); if(seen[s]) s+="-"+p.id.toLowerCase(); seen[s]=1; p.slug=s; }); });
  /* Library links: clean paths on the combined site (window.LR_PATHS), hash links on the standalone pages */
  function libHref(cat,prod){
    const c=CATALOG.find(x=>x.id===cat), p=c&&prod&&c.products.find(x=>x.id===prod);
    if(window.LR_PATHS) return "all/"+(c?c.id+"/"+(p?p.slug+"/":""):"");
    return "lab-reports-library.html#/"+(c?c.id+(p?"/"+p.id:""):"");
  }
  function libRoute(){
    if(window.LR_PATHS){
      const rest=decodeURIComponent(location.pathname.slice((window.LR_ROOT||"/").length));
      const m=rest.match(/^all(?:\/([^/]+))?(?:\/([^/]+))?\/?(?:index\.html)?$/); if(!m) return {lib:false};
      const c=CATALOG.find(x=>x.id===m[1]), p=c&&m[2]&&c.products.find(x=>x.slug===m[2]||x.id===m[2]);
      return {lib:true, cat:c?c.id:null, prod:p?p.id:null};
    }
    const [,c,p]=location.hash.replace(/^#/,"").split("/"); return {lib:true, cat:c||null, prod:p||null};
  }
  const uploadedAt = url => { const m=String(url||"").match(/\/(\d{13})-/); return m ? new Date(+m[1]) : null; };
  const FALLBACK_IMG = "assets/brand/favicon.png";
  const base = new Date(2026,3,14);
  const fmt = d => d.toLocaleDateString("en-IN",{day:"numeric",month:"short",year:"numeric"});
  const files = [];
  CATALOG.forEach(c=>c.products.forEach(p=>{
    const n = p.batches.length;
    p.batches.forEach((b,i)=>{
      const d = new Date(base); d.setDate(base.getDate() - (n-1-i));
      files.push({batch:b, productId:p.id, product:p.name, categoryId:c.id, category:c.name, tests:p.tests, date:d,
        sample:false, live:true, img:p.img||FALLBACK_IMG, url:p.url, pdf:p.pdfs[b], uploaded:uploadedAt(p.pdfs[b]), fileName:`${b} · ${p.name}.pdf`});
    });
  }));
  // A batch can be shared by several SKUs (pack sizes, combos): keep the SKU with the most batches.
  const byBatch = {}, byKey = {};
  const keyOf = b => String(b).toUpperCase().replace(/[^A-Z0-9]/g,"");
  files.sort((a,b)=>b.date-a.date);
  files.forEach(f=>{ if(!byBatch[f.batch]) byBatch[f.batch]=f; const k=keyOf(f.batch); if(!byKey[k]) byKey[k]=f; });
  const findBatch = code => byKey[keyOf(code)] || null;
  const ready = Promise.resolve(true);
  return {CATALOG, catalog:CATALOG, libHref, libRoute, files, byBatch, findBatch, fmt, ready, snapshotDate: SNAP.date};
})();
