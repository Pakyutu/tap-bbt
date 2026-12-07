// Tab 🔰 Pastel (Pakai eSIM Telkomsel): data HQ.pst dari tools/pastel.py. Tingkat cluster, sama untuk semua TAP Rohil.
(function(){
  if(typeof R==='undefined')return;
  const d=(typeof HQ!=='undefined'&&HQ&&HQ.pst)||null;
  const es=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),nf=v=>Math.round(+v||0).toLocaleString('id-ID'),tc=s=>String(s||'').toLowerCase().replace(/\b\w/g,c=>c.toUpperCase());
  const pc=v=>(Math.round((+v||0)*1000)/10).toLocaleString('id-ID')+'%';
  const tb=document.getElementById('tabs');
  if(tb&&!tb.querySelector('[data-t="pst"]')){const b=document.createElement('button');b.dataset.t='pst';b.textContent='🔰 Pastel';b.onclick=()=>{st.tab='pst';draw()};tb.appendChild(b)}
  if(typeof TABN!=='undefined')TABN.pst='Pastel';
  R.pst=()=>{
    if(!d||!d.v)return '<div class="card"><h3>🔰 Pastel</h3></div>';
    const v=d.v,rh=v.c.find(x=>/rokan hilir/i.test(x[0]));
    if(!rh)return `<div class="card"><h3>🔰 Pastel</h3><div class="sub">data s/d ${es(d.d)}</div></div>`;
    const [,jds,od,tg,ach,pp,gap,dsa,qds,oa,qoa,wk,imp,adS,adO]=rh;
    const K=(t,val,s)=>`<div class="k"><div class="t">${t}</div><div class="v">${val}</div><div class="s">${s}</div></div>`;
    const cls=pp>=1?'up':pp<.5?'dn':'';
    const kpi=K('Ach',nf(ach),`<span class="${cls}">${pc(pp)}</span> dari target ${nf(tg)}`)+K('Gap',nf(gap),'ke target')+K('DS aktif',nf(dsa),`${nf(qds)} registrasi`)+K('Outlet aktif',nf(oa),`${nf(qoa)} registrasi`)+K('Minggu lalu',nf(wk),`+${nf(imp)} minggu ini`)+K('Perangkat',nf(od),`${nf(jds)} DS`);
    const rk=v.c.slice().sort((a,b)=>b[5]-a[5]||b[4]-a[4]);
    const rrow=x=>`<tr${/rokan hilir/i.test(x[0])?' class="t"':''}><td class="l"><b>${es(tc(x[0]))}</b></td><td>${nf(x[3])}</td><td><b>${nf(x[4])}</b></td><td>${pc(x[5])}</td><td>${nf(x[11])}</td></tr>`;
    const tot=v.r?`<tr class="t"><td class="l">Region</td><td>${nf(v.r[3])}</td><td><b>${nf(v.r[4])}</b></td><td>${pc(v.r[5])}</td><td>${nf(v.r[11])}</td></tr>`:'';
    const pos=rk.findIndex(x=>/rokan hilir/i.test(x[0]))+1;
    const reg=(v.reg||[]).map((x,i)=>`<tr><td class="mu">${i+1}</td><td class="l"><b>${es(tc(x[1]))}</b><br><span class="mu" style="font-size:11px">${es(x[2])} · ${es(x[0])}</span></td><td><b>${nf(x[3])}</b></td><td>${es(x[4])}</td></tr>`).join('');
    const act=(v.act||[]).map(x=>`<tr><td>${es(x[0])}</td><td class="l"><b>${es(x[2])}</b></td><td class="l">${es(x[1])}</td></tr>`).join('');
    return `<div class="card"><h3>🔰 Pastel · Rokan Hilir</h3><div class="sub">data s/d ${es(d.d)} · peringkat ${pos} dari ${rk.length} cluster</div>
      <div class="kpi kc" style="margin-top:10px">${kpi}</div></div>
      <div class="card tw bi-c" style="margin-top:12px"><h3>Per cluster</h3><table class="bi-t"><tr><th class="l">Cluster</th><th>Target</th><th>Ach</th><th>%</th><th>Mgg lalu</th></tr>${rk.map(rrow).join('')}${tot}</table></div>
      ${reg?`<div class="card tw bi-c" style="margin-top:12px"><h3>Registrasi DS Rohil</h3><table class="bi-t"><tr><th>#</th><th class="l">DS</th><th>Qty</th><th>Terakhir</th></tr>${reg}</table></div>`:''}
      ${act?`<div class="card tw bi-c" style="margin-top:12px"><h3>Aktivitas Rohil</h3><table class="bi-t"><tr><th>Tgl</th><th class="l">Site</th><th class="l">Petugas</th></tr>${act}</table></div>`:''}`;
  };
  try{if(st.tab==='pst')draw()}catch(e){}
})();
