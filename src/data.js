/* ---------- Shared prototype data (replace with API) ----------
   verified:true  -> product + batch codes seen on kapivalife.com / lab PDFs
   sample:true    -> placeholder folder to show the library at scale        */
window.KAPIVA_LAB = (function(){
  const LAB = {name:"NAWaL Analytical Labs India Pvt. Ltd., Hosur", short:"NAWaL Analytical Labs", cert:"TC-17375"};
  const range = (p,a,b,skip=[]) => { const o=[]; for(let i=a;i<=b;i++) if(!skip.includes(i)) o.push(`${p}-${i}`); return o; };
  const CATALOG = [
    {id:"mens-health", name:"Men's Health", products:[
      {id:"CAP114", img:"assets/products/CAP114-front.jpg", url:"https://www.kapiva.in/mens-health/shilajit-gold-capsules-60-caps/", slug:"shilajit-gold-capsules", name:"Shilajit Gold Capsules", verified:true, tests:["Heavy metals","Microbiology"], batches:range("KSGC",130,142,[139])},
      {id:"MIS033", img:"assets/products/SHR20-front.jpg", url:"https://www.kapiva.in/mens-health/kapiva-himalayan-shilajit-resin-20g/", slug:"shilajit-gold-resin", name:"Shilajit Gold Resin 20g", sample:true, tests:["Heavy metals","Microbiology","Bioactives"], batches:range("KSHR",201,208)}
    ]},
    {id:"sugar-management", name:"Sugar Management", products:[
      {id:"JUI122", img:"assets/products/DFJ-front.jpg", url:"https://www.kapiva.in/kapiva-dia-free-juice-1-l/", slug:"dia-free-juice", name:"Dia Free Juice", verified:true, tests:["Microbiology"], batches:["KDFJ-268"]},
      {id:"JUI119", img:"assets/products/KJJ-front.jpg", url:"https://www.kapiva.in/diabetes-care/kapiva-karela-jamun-juice-1-l/", slug:"karela-jamun-juice", name:"Karela Jamun Juice", sample:true, tests:["Microbiology","Aflatoxins & pesticides"], batches:range("KKJJ",410,415)},
      {id:"CAP128", img:"assets/products/DFT-front.jpg", url:"https://www.kapiva.in/blood-sugar-chronic-care/dia-free-capsules-helps-manage-sugar-levels/", slug:"dia-free-tablets", name:"Dia Free 2X Tablets", sample:true, tests:["Heavy metals","Microbiology"], batches:range("KDFT",88,92)}
    ]}
  ];
  // Placeholder test dates: KSGC-130 = 14 Apr 2026 (real); others spaced for layout.
  const base = new Date(2026,3,14);
  const fmt = d => d.toLocaleDateString("en-IN",{day:"numeric",month:"short",year:"numeric"});
  const files = [];
  const makeFile = (c,p,b,i) => {
    const d = new Date(base); d.setDate(d.getDate() + i*11 + (p.sample?7:0));
    return {batch:b, productId:p.id, product:p.name, categoryId:c.id, category:c.name, tests:p.tests, date:d, dateLabel:fmt(d), lab:LAB, sample:!!p.sample, img:p.img, url:p.url,
      fileName:`${b} · ${p.tests.join(" & ")}.pdf`};
  };
  CATALOG.forEach(c=>c.products.forEach(p=>p.batches.forEach((b,i)=>files.push(makeFile(c,p,b,i)))));
  const byBatch = {}, byKey = {};
  const keyOf = b => String(b).toUpperCase().replace(/[^A-Z0-9]/g,"");
  const reindex = () => { files.sort((a,b)=>b.date-a.date); [byBatch,byKey].forEach(o=>Object.keys(o).forEach(k=>delete o[k])); files.forEach(f=>{ byBatch[f.batch]=f; byKey[keyOf(f.batch)]=f; }); };
  const findBatch = code => byKey[keyOf(code)] || null;
  reindex();

  /* ---------- Live data: Kapiva's public lab-reports API (read-only, same one kapivalife.com uses) ----------
     Only products whose real backend productId is confirmed are fetched; the rest stay sample data.
     If the API is unreachable, the sample data above is kept so the demo still works. */
  const API = "https://dashboard.kapiva.tech/kapiva/lab-reports";
  const LIVE_IDS = ["CAP114","MIS033","JUI122","JUI119"];  // UC codes from "D2C skus.xlsx"; CAP128 has no reports yet
  const getJson = (url, ms=8000) => { const ac = new AbortController(); const t = setTimeout(()=>ac.abort(), ms);
    return fetch(url, {signal:ac.signal}).then(r=>{ if(!r.ok) throw new Error(r.status); return r.json(); }).finally(()=>clearTimeout(t)); };
  const ready = Promise.all(LIVE_IDS.map(id => getJson(`${API}?productId=${encodeURIComponent(id)}`).then(j=>[id, j.data.batches || []])))
    .then(rows => {
      rows.forEach(([id, batches]) => {
        const c = CATALOG.find(c=>c.products.some(p=>p.id===id)); const p = c.products.find(p=>p.id===id);
        for (let i=files.length-1; i>=0; i--) if (files[i].productId===id) files.splice(i,1);
        p.batches = batches.map(b=>b.batchNumber); p.live = true; delete p.sample;
        batches.forEach((b,i)=>{ const f = makeFile(c,p,b.batchNumber,0); f.date = new Date(base); f.date.setDate(base.getDate() - (batches.length-1-i)); f.dateLabel = "Date on PDF"; f.pdf = b.reportLink; f.live = true; files.push(f); });
      });
      reindex(); return true;
    })
    .catch(e => { console.warn("Lab reports API unavailable, showing sample data", e); return false; });

  return {LAB, CATALOG, files, byBatch, findBatch, fmt, ready};
})();
