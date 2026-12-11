/* ---------- Prototype data ----------
   Real data: window.KAPIVA_SNAPSHOT (src/catalog.js), a snapshot of Kapiva's public lab-reports API
   (https://dashboard.kapiva.tech/kapiva/lab-reports?productId=<UC code>, read-only, the endpoint
   kapivalife.com uses) for every SKU in "D2C skus.xlsx". Rebuild it with scripts/build_catalog.py.
   Categories are kapiva.in's concern categories; SKUs are placed by keywords in their names.
   Test dates are placeholders: the API returns none. */
window.KAPIVA_LAB = (function(){
  const LAB = {name:"NAWaL Analytical Labs India Pvt. Ltd., Hosur", short:"NAWaL Analytical Labs", cert:"TC-17375"};
  const OTHER_LAB = {name:"NABL-accredited lab (named in the PDF)", short:"See PDF", cert:"see PDF"};
  const SNAP =window.KAPIVA_SNAPSHOT || {categories:[]};
  const CATALOG = SNAP.categories;
  const FALLBACK_IMG = "assets/brand/favicon.png";
  const base = new Date(2026,3,14);
  const fmt = d => d.toLocaleDateString("en-IN",{day:"numeric",month:"short",year:"numeric"});
  const files = [];
  CATALOG.forEach(c=>c.products.forEach(p=>{
    const n = p.batches.length;
    p.batches.forEach((b,i)=>{
      const d = new Date(base); d.setDate(base.getDate() - (n-1-i));
      files.push({batch:b, productId:p.id, product:p.name, categoryId:c.id, category:c.name, tests:p.tests, date:d, dateLabel:"Date on PDF",
        lab: p.id==="CAP114" ? LAB : OTHER_LAB, sample:false, live:true, img:p.img||FALLBACK_IMG, url:p.url, pdf:p.pdfs[b], fileName:`${b} · ${p.name}.pdf`});
    });
  }));
  // A batch can be shared by several SKUs (pack sizes, combos): keep the SKU with the most batches.
  const byBatch = {}, byKey = {};
  const keyOf = b => String(b).toUpperCase().replace(/[^A-Z0-9]/g,"");
  files.sort((a,b)=>b.date-a.date);
  files.forEach(f=>{ if(!byBatch[f.batch]) byBatch[f.batch]=f; const k=keyOf(f.batch); if(!byKey[k]) byKey[k]=f; });
  const findBatch = code => byKey[keyOf(code)] || null;
  const ready = Promise.resolve(true);
  return {LAB, CATALOG, files, byBatch, findBatch, fmt, ready, snapshotDate: SNAP.date};
})();
