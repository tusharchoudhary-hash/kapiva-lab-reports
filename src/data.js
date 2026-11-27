/* ---------- Shared prototype data (replace with API) ----------
   verified:true  -> product + batch codes seen on kapivalife.com / lab PDFs
   sample:true    -> placeholder folder to show the library at scale        */
window.KAPIVA_LAB = (function(){
  const LAB = {name:"NAWaL Analytical Labs India Pvt. Ltd., Hosur", short:"NAWaL Analytical Labs", cert:"TC-17375"};
  const range = (p,a,b,skip=[]) => { const o=[]; for(let i=a;i<=b;i++) if(!skip.includes(i)) o.push(`${p}-${i}`); return o; };
  const CATALOG = [
    {id:"mens-health", name:"Men's Health", products:[
      {id:"CAP114", img:"assets/products/CAP114-front.jpg", url:"https://www.kapiva.in/mens-health/shilajit-gold-capsules-60-caps/", slug:"shilajit-gold-capsules", name:"Shilajit Gold Capsules", verified:true, tests:["Heavy metals","Microbiology"], batches:range("KSGC",130,142,[139])},
      {id:"SHR20", img:"assets/products/SHR20-front.jpg", url:"https://www.kapiva.in/mens-health/kapiva-himalayan-shilajit-resin-20g/", slug:"himalayan-shilajit-resin", name:"Himalayan Shilajit Resin", sample:true, tests:["Heavy metals","Microbiology","Bioactives"], batches:range("KSHR",201,208)}
    ]},
    {id:"sugar-management", name:"Sugar Management", products:[
      {id:"DFJ", img:"assets/products/DFJ-front.jpg", url:"https://www.kapiva.in/kapiva-dia-free-juice-1-l/", slug:"dia-free-juice", name:"Dia Free Juice", verified:true, tests:["Microbiology"], batches:["KDFJ-268"]},
      {id:"KJJ", img:"assets/products/KJJ-front.jpg", url:"https://www.kapiva.in/diabetes-care/kapiva-karela-jamun-juice-1-l/", slug:"karela-jamun-juice", name:"Karela Jamun Juice", sample:true, tests:["Microbiology","Aflatoxins & pesticides"], batches:range("KKJJ",410,415)},
      {id:"DFT", img:"assets/products/DFT-front.jpg", url:"https://www.kapiva.in/blood-sugar-chronic-care/dia-free-capsules-helps-manage-sugar-levels/", slug:"dia-free-tablets", name:"Dia Free 2X Tablets", sample:true, tests:["Heavy metals","Microbiology"], batches:range("KDFT",88,92)}
    ]}
  ];
  // Placeholder test dates: KSGC-130 = 14 Apr 2026 (real); others spaced for layout.
  const base = new Date(2026,3,14);
  const fmt = d => d.toLocaleDateString("en-IN",{day:"numeric",month:"short",year:"numeric"});
  const files = [];
  CATALOG.forEach(c=>c.products.forEach(p=>p.batches.forEach((b,i)=>{
    const d = new Date(base); d.setDate(d.getDate() + i*11 + (p.sample?7:0));
    files.push({batch:b, productId:p.id, product:p.name, categoryId:c.id, category:c.name, tests:p.tests, date:d, dateLabel:fmt(d), lab:LAB, sample:!!p.sample, img:p.img, url:p.url,
      fileName:`${b} · ${p.tests.join(" & ")}.pdf`});
  })));
  files.sort((a,b)=>b.date-a.date);
  const byBatch = Object.fromEntries(files.map(f=>[f.batch,f]));
  return {LAB, CATALOG, files, byBatch, fmt};
})();
