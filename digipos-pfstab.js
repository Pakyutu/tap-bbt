// Tab 📈 Performa SO (khusus Rohil): data PFS di digipos-pfso.js (dibuat tools/performa_so.py dari file Performansi SO.xlsx).
(function(){
  if(typeof R==='undefined'||typeof PFS==='undefined')return;
  const es=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),nf=v=>Math.round(+v||0).toLocaleString('id-ID'),tc=s=>String(s||'').toLowerCase().replace(/\b\w/g,c=>c.toUpperCase());
  const pc=v=>v==null||!isFinite(v)?'–':`<span class="${v<0?'dn':'up'}">${v>0?'+':''}${Math.round(v*100)}%</span>`;
  const K='pfs',BN=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'];
  const tb=document.getElementById('tabs');
  if(tb&&!tb.querySelector(`[data-t="${K}"]`)){const b=document.createElement('button');b.dataset.t=K;b.textContent='📈 Performa SO';b.onclick=()=>{st.tab=K;draw()};tb.appendChild(b)}
  if(typeof TABN!=='undefined')TABN[K]='Performa SO';
  const lbl={pra:'Simpati',byu:'byU'};
  R[K]=()=>{
    const P=PFS,cm=P.t.slice(0,4)+P.t.slice(5,7),pd=new Date(+P.t.slice(0,4),+P.t.slice(5,7)-2,1),pm=pd.getFullYear()+String(pd.getMonth()+1).padStart(2,'0');
    if(!P.tp)return '<div class="card"><h3>📈 Performa SO</h3><div class="sub">Data sedang diperbarui.</div></div>';
    const r=P.ter.find(t=>t[0]==='ROKAN HILIR');if(!r)return '<div class="card"><h3>📈 Performa SO</h3><div class="sub">Baris Rohil tidak ada di data.</div></div>';
    const tp=(typeof TAP!=='undefined'&&TAP)||'ALL',all=tp==='ALL',tpn=(typeof TAPS!=='undefined'&&TAPS[tp])||'Cluster Rohil';
    const inK=k=>all||(P.tp||{})[k]===tp;
    const [,tg,mtd,mom,ach,gap,,,mS,momS,mB,momB]=r;
    const dt=P.t.slice(8),mn=BN[+P.t.slice(5,7)-1];
    const A=P.kec[cm]||{},B=P.kec[pm]||{},sum=o=>Object.values(o||{}).reduce((s,x)=>s+x[0],0);
    const rows=Object.keys(A).filter(inK).map(k=>{const a=A[k],q=sum(a),p=sum(B[k]);return {k,s:(a.pra||[0])[0],b:(a.byu||[0])[0],q,p,m:p?q/p-1:null}}).sort((x,y)=>y.q-x.q);
    if(!rows.length)return `<div class="card"><h3>📈 Performa SO ${es(tpn)}</h3><div class="sub">Tidak ada kecamatan untuk TAP ini.</div></div>`;
    const T=rows.reduce((o,x)=>(o.s+=x.s,o.b+=x.b,o.q+=x.q,o.p+=x.p,o),{s:0,b:0,q:0,p:0});
    const mm=T.p?T.q/T.p-1:null,pn=BN[+pm.slice(4)-1];
    const kp=(all?[['Sellout MtD',nf(mtd),`target ${nf(tg)} · ach ${Math.round(ach*100)}%`],['MoM',pc(mom),`gap ${gap>0?'+':''}${nf(gap)}`],['Simpati',nf(mS),`MoM ${pc(momS)}`],['byU',nf(mB),`MoM ${pc(momB)}`]]
      :[['Sellout MtD',nf(T.q),`${rows.length} kecamatan`],['MoM',pc(mm),`${pn} ${nf(T.p)}`],['Simpati',nf(T.s),`${T.q?Math.round(T.s/T.q*100):0}% dari total`],['byU',nf(T.b),`${T.q?Math.round(T.b/T.q*100):0}% dari total`]])
      .map(([t,v,s])=>`<div class="k"><div class="t">${t}</div><div class="v">${v}</div><div class="s">${s}</div></div>`).join('');
    const kr=rows.map(x=>`<tr><td class="l"><b>${es(tc(x.k))}</b></td><td>${nf(x.s)}</td><td>${nf(x.b)}</td><td><b>${nf(x.q)}</b></td><td>${nf(x.p)}</td><td>${pc(x.m)}</td></tr>`).join('');
    const kt=`<tr class="t"><td class="l">Total</td><td>${nf(T.s)}</td><td>${nf(T.b)}</td><td>${nf(T.q)}</td><td>${nf(T.p)}</td><td>${pc(mm)}</td></tr>`;
    const hr=Object.keys(P.hari).filter(d=>d.startsWith(P.t.slice(0,7))).slice(-10).reverse().map(d=>{let s=0,b=0;Object.entries(P.hari[d]).forEach(([k,x])=>{if(inK(k)){s+=x.pra||0;b+=x.byu||0}});return `<tr><td class="l">${+d.slice(8)} ${BN[+d.slice(5,7)-1]}</td><td>${nf(s)}</td><td>${nf(b)}</td><td><b>${nf(s+b)}</b></td></tr>`}).join('');
    const dn={};Object.entries(P.den[cm]||{}).forEach(([k,x])=>{if(inK(k))Object.entries(x).forEach(([c,v])=>dn[c]=(dn[c]||0)+v)});
    const dtot=Object.values(dn).reduce((s,x)=>s+x,0),dr=Object.entries(dn).sort((a,b)=>b[1]-a[1]).map(([k,v])=>`<tr><td class="l">${es(k)}</td><td>${nf(v)}</td><td>${dtot?Math.round(v/dtot*100):0}%</td></tr>`).join('');
    const tr=P.ter.slice().sort((a,b)=>b[3]-a[3]).map(t=>`<tr${t[0]==='ROKAN HILIR'?' class="t"':''}><td class="l">${es(tc(t[0]))}</td><td>${nf(t[2])}</td><td>${Math.round(t[4]*100)}%</td><td>${pc(t[3])}</td></tr>`).join('');
    return `<div class="card"><h3>📈 Performa SO ${all?'Rohil':es(tpn)}</h3><div class="sub">Data s/d ${+dt} ${mn}</div><div class="kpi kc" style="margin-top:10px">${kp}</div></div>
    <div class="card tw bi-c" style="margin-top:12px"><h3>Per Kecamatan</h3><table class="bi-t"><tr><th class="l">Kecamatan</th><th>Simpati</th><th>byU</th><th>Total</th><th>${pn}</th><th>MoM</th></tr>${kr}${kt}</table></div>
    <div class="card tw bi-c" style="margin-top:12px"><h3>Per Hari</h3><table class="bi-t"><tr><th class="l">Tanggal</th><th>Simpati</th><th>byU</th><th>Total</th></tr>${hr}</table></div>
    <div class="card tw bi-c" style="margin-top:12px"><h3>Denom</h3><table class="bi-t"><tr><th class="l">Kategori</th><th>Qty</th><th>%</th></tr>${dr}</table></div>
    ${all?`<div class="card tw bi-c" style="margin-top:12px"><h3>Semua teritori (urut MoM)</h3><table class="bi-t"><tr><th class="l">Teritori</th><th>MtD</th><th>Ach</th><th>MoM</th></tr>${tr}</table></div>`:''}`;
  };
  try{if(st.tab===K)draw()}catch(e){}
})();
