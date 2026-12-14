/* Full-screen PDF viewer shared by both views: window.KAPIVA_VIEW(file).
   Desktop browsers with a built-in PDF viewer get an overlay; phones and browsers
   that can't show a PDF inline (Android Chrome, iOS iframes) open it in the native viewer. */
window.KAPIVA_VIEW = (function(){
  const css = `
.pv{position:fixed;inset:0;z-index:100;display:flex;flex-direction:column;background:rgba(20,20,20,.82)}
.pv[hidden]{display:none}
.pv-bar{display:flex;align-items:center;gap:12px;padding:10px 16px;background:#fff;box-shadow:0 1px 0 rgba(0,0,0,.08)}
.pv-t{flex:1;min-width:0}
.pv-t b{display:block;font:700 16px/1.3 var(--font-display,inherit);color:var(--ink-90,#1e1e1e);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pv-t span{font:13px/1.3 var(--font-body,inherit);color:var(--ink-70,#555)}
.pv-bar .btn{min-height:40px;padding:8px 16px}
.pv-x{width:40px;height:40px;border-radius:50%;border:none;background:var(--ink-06,#eee);display:grid;place-items:center;cursor:pointer;color:var(--ink-90,#1e1e1e)}
.pv-x:hover{background:var(--ink-12,#ddd)}
.pv-frame{flex:1;width:100%;border:0;background:#525659}
@media (max-width:767px){ .pv-bar .pv-tab{display:none} }
body.pv-open{overflow:hidden}`;
  let root, frame, title, sub, dl, tab, closeBtn, lastFocus;
  const inline = () => navigator.pdfViewerEnabled !== false && matchMedia("(min-width:768px) and (pointer:fine)").matches;
  function build(){
    const st=document.createElement("style"); st.textContent=css; document.head.appendChild(st);
    root=document.createElement("div"); root.className="pv"; root.hidden=true;
    root.setAttribute("role","dialog"); root.setAttribute("aria-modal","true"); root.setAttribute("aria-labelledby","pv-title");
    root.innerHTML=`<div class="pv-bar">
      <div class="pv-t"><b id="pv-title"></b><span id="pv-sub">Lab report PDF, as issued</span></div>
      <a class="btn btn-ghost btn-sm pv-tab" target="_blank" rel="noopener">Open in new tab</a>
      <a class="btn btn-primary btn-sm pv-dl" target="_blank" rel="noopener" download>Download PDF</a>
      <button class="pv-x" type="button" aria-label="Close report"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
    </div><iframe class="pv-frame" title="Lab report PDF"></iframe>`;
    document.body.appendChild(root);
    frame=root.querySelector("iframe"); title=root.querySelector("#pv-title"); sub=root.querySelector("#pv-sub");
    dl=root.querySelector(".pv-dl"); tab=root.querySelector(".pv-tab"); closeBtn=root.querySelector(".pv-x");
    closeBtn.onclick=close;
    root.addEventListener("keydown",e=>{
      if(e.key==="Escape"){ e.preventDefault(); close(); }
      if(e.key==="Tab"){ const f=[tab,dl,closeBtn,frame]; const i=f.indexOf(document.activeElement);
        if(e.shiftKey && i<=0){ e.preventDefault(); f[f.length-1].focus(); } else if(!e.shiftKey && i===f.length-1){ e.preventDefault(); f[0].focus(); } }
    });
  }
  function close(){ if(!root||root.hidden) return; root.hidden=true; frame.src="about:blank"; document.body.classList.remove("pv-open"); if(lastFocus&&lastFocus.focus) lastFocus.focus({preventScroll:true}); }
  /* Returns true if the report opened (overlay or new tab). */
  function open(f, opts){
    if(!f||!f.pdf) return false;
    const url=encodeURI(f.pdf);
    if(!inline()){ if(opts&&opts.noPopup) return false; window.open(url,"_blank","noopener"); return true; }
    if(!root) build();
    lastFocus=document.activeElement;
    title.textContent=`${f.product} · ${f.batch}`;
    sub.textContent=`Batch ${f.batch} · Lab report PDF, as issued`;
    dl.href=url; tab.href=url; dl.setAttribute("aria-label",`Download the lab report PDF for ${f.batch}`);
    frame.src=url+"#view=FitH";
    root.hidden=false; document.body.classList.add("pv-open"); closeBtn.focus();
    return true;
  }
  open.close=close; open.inline=inline;
  return open;
})();
