// Tampilan lebih simpel: header ringkas, ⓘ untuk keterangan, per-SF satu kartu + chip, sebaran dilipat, chip status di Outlet.
(function(){
  if(typeof R==='undefined')return;
  const css=document.createElement('style');css.textContent=`
  html body{font-size:15px;line-height:1.5}
  html body .top h1{font-size:clamp(18px,4.6vw,24px)!important;line-height:1.2!important}
  html body .top h1::before{display:none!important}
  html body .card h3,html body details.card>summary{font-size:15.5px!important;font-weight:650;margin:0 0 10px;letter-spacing:-.01em}
  html body .k .t{font-size:11px!important;letter-spacing:.06em}html body .k .v{font-size:28px!important;font-weight:700;line-height:1.15}html body .k .s{font-size:12.5px!important;line-height:1.4}
  html body table{font-size:13.5px} html body table th{font-size:11.5px;letter-spacing:.03em}
  html body .sub,html body .mu{font-size:12.5px}
  .infb{border:1px solid var(--bd);background:var(--soft);color:var(--mu);border-radius:50%;width:26px;height:26px;font-size:13px;line-height:1;cursor:pointer;padding:0;margin-left:8px;vertical-align:middle}
  #sub.hid{display:none}
  details.card{padding:14px 16px}details.card>summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;margin:0}
  details.card>summary::-webkit-details-marker{display:none}details.card>summary::after{content:"▾";color:var(--mu);transition:transform .2s}details.card[open]>summary::after{transform:rotate(180deg)}
  details.card[open]>summary{margin-bottom:10px}
  .sfc{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:0 0 12px}.sfc::-webkit-scrollbar{display:none}
  .sfc button,.chp button{flex:none;border:1px solid var(--bd);background:var(--card);color:var(--tx);font:inherit;font-size:13px;padding:7px 13px;border-radius:999px;cursor:pointer;white-space:nowrap}
  .sfc button.on,.chp button.on{background:var(--ac);color:#fff;border-color:var(--ac);font-weight:600}
  .chp{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:0 0 12px}.chp::-webkit-scrollbar{display:none}
  .chp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;overflow:visible;margin:0 0 12px}
  .chp button{min-height:46px;border-radius:12px;font-size:12px;font-weight:700;line-height:1.25;padding:6px 7px;white-space:normal;text-align:center}
  .chp button:nth-child(2),.chp button:nth-child(4){background:color-mix(in srgb,var(--negative) 10%,var(--card));border-color:color-mix(in srgb,var(--negative) 28%,var(--card));color:var(--negative)}
  .chp button:nth-child(3),.chp button:nth-child(5){background:color-mix(in srgb,var(--positive) 10%,var(--card));border-color:color-mix(in srgb,var(--positive) 26%,var(--card));color:var(--positive)}
  .chp button:nth-child(6){background:color-mix(in srgb,var(--warning) 12%,var(--card));border-color:color-mix(in srgb,var(--warning) 28%,var(--card));color:var(--warning)}
  .chp button.on{background:var(--ac);color:#fff;border-color:var(--ac)}
  html body .row #q{flex:1 1 100%!important;min-width:0!important}
  .otb{display:grid;gap:8px;margin:0 0 10px}.otk{display:grid;grid-template-columns:1fr 1fr;gap:8px;max-width:520px}.otf{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}
  @media(max-width:700px){.otf{grid-template-columns:1fr 1fr}}
  html body .otb button,html body .otb select{min-height:40px;width:100%;min-width:0;margin:0;font:600 12.5px/1.2 system-ui,sans-serif;border:1px solid var(--bd);border-radius:10px;background-color:var(--card);color:var(--tx);padding-top:6px;padding-bottom:6px;cursor:pointer;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  html body .otb button.on{background:var(--ac);color:#fff;border-color:var(--ac)}
  .more{display:block;width:100%;margin-top:10px;border:1px dashed var(--bd);background:none;color:var(--mu);border-radius:12px;padding:9px;font:inherit;font-size:13px;cursor:pointer}
  `;document.head.appendChild(css);
  // ⓘ untuk keterangan header
  const sub=document.getElementById('sub'),h1=document.querySelector('.top h1');
  if(sub&&h1){sub.classList.add('hid');const b=document.createElement('button');b.type='button';b.className='infb';b.textContent='ⓘ';b.setAttribute('aria-label','Keterangan data');b.onclick=e=>{e.stopPropagation();sub.classList.toggle('hid')};h1.appendChild(b)}
  let sfp='',sfall=false;
  document.addEventListener('click',e=>{
    const c=e.target.closest('[data-sfc]');if(c){sfp=c.dataset.sfc;draw();return}
    const m=e.target.closest('[data-sfall]');if(m){sfall=!sfall;draw();return}
    const p=e.target.closest('[data-pm]');if(p){window.__pm=p.dataset.pm;draw();return}
    if(e.target.closest('[data-kj]')){if(st.pjp===hariIni())st.pjp='';else{st.pjp=hariIni();st.ost='all';st.q=''}st.pg=0;draw();return}
    const g=e.target.closest('[data-kjg]');if(g)kirim(g);
  });
  const hariIni=()=>HARI[(new Date().getDay()+6)%7];
  document.addEventListener('change',e=>{const t=e.target,k=t.matches('[data-osf]')?'sf':t.matches('[data-ost2]')?'ost':t.matches('[data-ord]')?'ord':'';if(!k)return;st[k]=t.value;st.pg=0;draw()});
  // gambar daftar outlet sesuai filter, untuk dikirim ke SF
  async function kirim(tb){
    const v=window.OUTV||[];if(!v.length||!window.html2canvas)return;const asal=tb.textContent;tb.textContent='Membuat…';let k;
    try{
      const judul=(st.pjp?'PJP '+st.pjp+' · ':'')+'ST DIGIPOS'+(st.sf?' · '+st.sf:'');
      const byu=L.sb,un=UNL();
      const sel=(t,l)=>`<td style="border:1px solid #999;padding:5px 9px;white-space:nowrap;min-width:0;width:auto;color:#000;text-align:${l?'left':'right'}">${t}</td>`;
      const stat=o=>(isReg(o)?'OA':o.reg?'Kurang '+(L.ta-o.reg):'Belum');
      const th=['No','Outlet','ID Outlet'].concat(st.sf?[]:['SF'],['Hari','ST '+L.sa,'ST '+byu],un?['Unlimited']:[],['Status '+L.sa]);
      const rows=v.slice(0,150).map((o,i)=>'<tr>'+sel(i+1)+sel(esc(o.nm),1)+sel(o.id,1)+(st.sf?'':sel(esc(o.sf.split(' ')[0]),1))+sel(esc(o.pjp),1)+sel(f(o.reg||0))+sel(f(o.byu||0))+(un?sel(f(o.vu||0)):'')+sel(stat(o),1)+'</tr>').join('');
      k=document.createElement('div');k.setAttribute('style','position:absolute;left:-10000px;top:0;background:#fff;color:#000;padding:16px;width:max-content;text-size-adjust:100%;-webkit-text-size-adjust:100%;font:14px system-ui,sans-serif');
      k.innerHTML='<div style="font-weight:800;font-size:18px">'+esc(judul)+'</div><div style="margin:2px 0 10px;color:#444">'+esc(String(L.sub).replace(/&amp;/g,'&').split(' · ')[0])+'</div><table style="border-collapse:collapse;width:auto;color:#000"><tr>'+th.map(t=>'<th style="border:1px solid #999;padding:6px 9px;background:#ffd23f;color:#000;white-space:nowrap;text-align:center;min-width:0;position:static">'+esc(t)+'</th>').join('')+'</tr>'+rows+'</table>'+(v.length>150?'<div style="margin-top:8px">150 dari '+v.length+' outlet</div>':'');
      document.body.appendChild(k);
      const lb=Math.ceil(k.scrollWidth);k.style.width=lb+'px';
      const cv=await html2canvas(k,{scale:2,backgroundColor:'#fff',logging:false,width:lb,windowWidth:Math.max(1200,lb+40)});
      lihatGambar(await new Promise((ok,no)=>cv.toBlob(b=>b?ok(b):no(new Error('blob')),'image/png')));tb.textContent=asal;
    }catch(x){tb.textContent='Gagal, coba lagi'}
    finally{if(k)k.remove()}
  }
  const oR=R.ring;
  R.ring=function(){
    let h=oR.apply(this,arguments);
    const a=sel(),fs=fullScope(),pm=window.__pm==='b'?'b':'r';
    let rows=SF.filter(s=>!st.sf||s===st.sf).map(s=>{const x=agg(a.filter(o=>o.sf===s));return{nm:s,r:x.reg,b:x.byu,tr:fs?TT[s][0]:null,tb:fs?TT[s][1]:null}});
    const key=pm==='b'?'b':'r',tk=pm==='b'?'tb':'tr';
    rows.sort((p,q)=>q[key]-p[key]);
    if(sfp&&!rows.some(r=>r.nm===sfp))sfp='';
    let view=sfp?rows.filter(r=>r.nm===sfp):(sfall?rows:rows.slice(0,5));
    const mx=Math.max(1,...rows.map(r=>Math.max(r[key],r[tk]||0)));
    const lab=pm==='b'?L.b:L.a,thr=pm==='b'?L.tb:L.ta,un=pm==='b'?L.ub:L.ua;
    const chips=`<div class="sfc"><button data-sfc="" class="${sfp?'':'on'}">Semua SF</button>${rows.map(r=>`<button data-sfc="${esc(r.nm)}" class="${sfp===r.nm?'on':''}">${esc(r.nm.split(' ')[0])}</button>`).join('')}</div>`;
    const card=`<div class="card"><div class="row" style="justify-content:space-between;margin-bottom:8px"><h3 style="margin:0">OA per SF</h3><span class="seg"><button data-pm="r" class="${pm==='r'?'on':''}">${esc(L.sa)}</button><button data-pm="b" class="${pm==='b'?'on':''}">${esc(L.sb)}</button></span></div>${chips}${hbars(view.map(r=>({nm:r.nm,v:r[key],t:r[tk]})),mx)}<div class="lg"><span><i style="background:var(--bar)"></i>Ach (outlet ≥${thr} ${un})</span>${fs?`<span><i style="background:var(--ac)"></i>Target OA</span>`:''}</div>${!sfp&&rows.length>5?`<button class="more" data-sfall="1">${sfall?'Tampilkan 5 teratas':'Lihat semua '+rows.length+' SF'}</button>`:''}</div>`;
    h=h.replace(/<div class="grid2">[\s\S]*?(?=<div class="card"><h3>Sebaran)/,card);
    h=h.replace(/<div class="card"><h3>(Sebaran[^<]*)<\/h3>([\s\S]*?<div class="sub">[\s\S]*?<\/div>)<\/div>/,'<details class="card"><summary>$1</summary>$2</details>');
    return h};
  const oO=R.out;
  if(oO)R.out=function(){
    let h=oO.apply(this,arguments);
    const NM={VF:['VF','By.U'],SA:['SA','By.U'],ALL:['VF+SA','By.U'],BYU:[L.a,L.b]}[st.prod]||[L.sa||L.a,L.sb||L.b];const sa=NM[0],sb=NM[1];const C=[['all','Semua status'],['noreg','Belum OA '+sa],['reg','Sudah OA '+sa],['nobyu','Belum OA '+sb],['byu','Sudah OA '+sb],['nol','Belum ada ST']];
    const opt=(L,v)=>L.map(([k,l])=>`<option value="${esc(k)}"${v===k?' selected':''}>${esc(l)}</option>`).join('');
    const kat=st.top?st.top.split(',').map(t=>KATN[t]).join(', '):'Semua kategori';
    const on=st.pjp===hariIni();
    const tool=`<div class="otb"><div class="otk"><button type="button" data-kj class="${on?'on':''}" aria-pressed="${on}">${on?'✓':'📅'} Kunjungan ${esc(hariIni())}</button><button type="button" data-kjg>📷 Kirim gambar</button></div>
    <div class="otf"><select data-osf aria-label="SF">${opt([['','Semua SF'],...SF.map(x=>[x,x])],st.sf)}</select><select data-ost2 aria-label="Status">${opt(C,st.ost)}</select><button type="button" data-fkat="1">${esc(kat)} ▾</button><select data-ord aria-label="Urutan">${opt([['','Urutan biasa'],['max','Terbesar'],['min','Terkecil']],st.ord||'')}</select></div></div>`;
    h=h.replace(fbar(),tool);
    h=h.replace('<select id="ost"','<select id="ost" hidden');
    return h};
  try{draw()}catch(e){}
})();
