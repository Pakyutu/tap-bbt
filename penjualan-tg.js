// Tab "Target Des": target bulanan VF per SF (PV & SA; Reguler + Top 20) dari data-tap-tg.js vs jual MTD bulan berjalan (D.PB / TAPJ[k].PB).
// Beda dengan tab "Target validity" (target per validity dari SURYA Stock on Hand).
(function(){
  const G=window.TGD;if(!G||typeof D==='undefined')return;
  const tabs=document.getElementById('tabs'),wrap=document.getElementById('p-tem');
  if(tabs&&!tabs.querySelector('[data-t="tgd"]')){const b=document.createElement('button');b.dataset.t='tgd';b.textContent='🎯 Target';tabs.insertBefore(b,tabs.querySelector('[data-t="tem"]'))}
  if(wrap&&!document.getElementById('p-tgd')){const p=document.createElement('section');p.className='panel';p.id='p-tgd';wrap.parentNode.insertBefore(p,wrap)}
  const PK='2026-12',LB={BBT:'TAP BBT',BAA:'TAP BAA',UJT:'TAP UJT'},nf=v=>Math.round(v).toLocaleString('id-ID'),es=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const tc=s=>s.toLowerCase().replace(/\b\w/g,c=>c.toUpperCase()),sn=s=>tc(s).split(' ').slice(0,2).join(' ');
  const pb=k=>k==='BBT'?(window.PB_BBT||D.PB||{})[PK]:(((window.TAPJ||{})[k]||{}).PB||{})[PK];
  const hk=(a,b)=>{let n=0;for(let i=a;i<=b;i++)if(new Date(2026,11,i).getDay()!==0)n++;return n};
  const pc=(a,b)=>b?Math.round(a/b*100):0;
  let mode='PV';const MD=[['PV','VF total'],['PVR','VF Reguler'],['PVB','VF By.U'],['SA','SA total'],['SAS','SA Simpati'],['SAB','SA By.U']],IX={PVR:6,PVB:7,SAS:8,SAB:9},TOT=()=>mode==='PV'||mode==='SA';
  function tabs_(){const s=window.TAPSEL||'BBT';return s==='ALL'?['BBT','BAA','UJT']:[s]}
  function data(k){ // baris target + jual MTD per SF
    const g=G[k],P=pb(k);if(!g||!P)return null;
    const d=Math.max(...Object.keys(P.PV).map(Number)),act={};
    ((P[mode]||{})[d]||{rows:[]}).rows.forEach(r=>{act[r.nm.toUpperCase()]=r.mtd});
    const rows=g.rows.map(r=>{const reg=IX[mode]?r[IX[mode]]:mode==='PV'?r[4]:r[2],t20=IX[mode]?0:mode==='PV'?r[5]:r[3];return{sf:r[0],reg,t20,tg:reg+t20,act:act[r[0].toUpperCase()]||0}});
    return{k,d,rows,usulan:!!g.usulan,tg:rows.reduce((s,r)=>s+r.tg,0),act:rows.reduce((s,r)=>s+r.act,0),reg:rows.reduce((s,r)=>s+r.reg,0),t20:rows.reduce((s,r)=>s+r.t20,0)}
  }
  function draw(){const p=document.getElementById('p-tgd');if(!p)return;
    const L=tabs_().map(data).filter(Boolean);if(!L.length){p.innerHTML='<div class="card"><div class="sub">Data target belum ada.</div></div>';return}
    const d=Math.max(...L.map(x=>x.d)),HKT=hk(1,31),HKL=hk(1,d),HKS=Math.max(1,HKT-HKL),exp=pc(HKL,HKT);
    const col=x=>x>=exp?'#0f8a52':x>=exp*0.8?'#b7791f':'#c8102e';
    const pcell=(a,t)=>{const x=pc(a,t);return `<span class="tg-p" style="color:${col(x)}">${x}%</span>`};
    const row=(n,r,cls)=>`<tr${cls?` class="${cls}"`:''}><td>${n}</td><td>${nf(r.tg)}</td><td>${nf(r.act)}</td><td>${pcell(r.act,r.tg)}</td><td>${nf(Math.max(0,r.tg-r.act))}</td><td>${nf(r.tg/HKT)}</td><td><b>${nf(Math.max(0,r.tg-r.act)/HKS)}</b></td><td>${nf(r.act/HKL)}</td></tr>`;
    let body='';const T={tg:0,act:0,reg:0,t20:0};
    L.forEach(x=>{if(L.length>1)body+=`<tr class="tt"><td colspan="8">${LB[x.k]}</td></tr>`;
      x.rows.forEach(r=>{body+=row(/^ASMAN/i.test(r.sf)?'<b>Top 20 / Asman</b>':es(sn(r.sf)),r)});body+=row('<b>'+LB[x.k]+'</b>',x,'tt');['tg','act','reg','t20'].forEach(f=>T[f]+=x[f])});
    if(L.length>1)body+=row('<b>Cluster Rohil</b>',T,'tt');
    const us=L.some(x=>x.usulan);
    p.innerHTML=`<div class="card"><h3 style="margin:0 0 4px">🎯 Target per SF · ${es(G.bln)}</h3><div class="sub">Data s/d <b>${d} Des</b></div>
      <div class="tg-b">${MD.map(([m,l])=>`<button data-tgdm="${m}" class="${mode===m?'on':''}">${l}</button>`).join('')}</div>
      <div class="tg-w"><table class="tg-t"><tr><th>SF</th><th>Target bulan</th><th>Jual MTD</th><th>Ach</th><th>Sisa</th><th>Target/hari</th><th>Kejar/hari</th><th>Rata jual/hari</th></tr>${body}</table></div>
      </div>`}
  document.addEventListener('click',e=>{const b=e.target.closest('[data-tgdm]');if(b){mode=b.dataset.tgdm;draw()}});
  // 🏆 Ranking SF (menu Petugas): % pencapaian target bulan per SF, seperti RANK di file MOM TAP (Asman/CS/DS tidak ikut)
  let rm='PVR';const RM=[['PVR','VF Reguler'],['PVB','VF By.U'],['SAS','SA Simpati'],['SAB','SA By.U']];
  function rank(){
    const p=document.getElementById('p-pet');if(!p)return;let c=document.getElementById('rkSF');
    if(!c){c=document.createElement('div');c.id='rkSF';c.className='card';p.insertBefore(c,p.firstChild)}else if(c!==p.firstChild)p.insertBefore(c,p.firstChild);
    const sv=mode;mode=rm;const L=tabs_().map(data).filter(Boolean);mode=sv;
    if(!L.length){c.innerHTML='<div class="sub">Data target belum ada.</div>';return}
    const d=Math.max(...L.map(x=>x.d)),R=[];
    L.forEach(x=>{const P=pb(x.k),m1={};(((P||{})[rm]||{})[x.d]||{rows:[]}).rows.forEach(r=>m1[r.nm.toUpperCase()]=r.m1);
      x.rows.forEach(r=>{if(/^(ASMAN|CS |DS)/i.test(r.sf)||!r.tg)return;R.push({...r,k:x.k,m1:m1[r.sf.toUpperCase()]||0})})});
    R.sort((a,b)=>b.act/b.tg-a.act/a.tg||b.act-a.act);
    const md=(a,b)=>b?Math.round((a/b-1)*100):null,col=x=>x>=0?'#0f8a52':'#c8102e';
    const rows=R.map((r,i)=>{const ac=pc(r.act,r.tg),mm=md(r.act,r.m1);return `<tr><td class="rk-n">${i<3?['🥇','🥈','🥉'][i]:i+1}</td><td>${es(sn(r.sf))}${L.length>1?`<small class="mu"> · ${r.k}</small>`:''}</td><td>${nf(r.tg)}</td><td>${nf(r.act)}</td><td><b>${ac}%</b></td><td>${nf(r.act-r.tg)}</td><td style="color:${mm==null?'inherit':col(mm)}">${mm==null?'–':(mm>0?'+':'')+mm+'%'}</td></tr>`}).join('');
    c.innerHTML=`<h3 style="margin:0 0 4px">🏆 Ranking SF</h3><div class="sub">Data s/d ${d} Des</div>
      <div class="tg-b">${RM.map(([m,l])=>`<button data-rkm="${m}" class="${rm===m?'on':''}">${l}</button>`).join('')}</div>
      <div class="tg-w"><table class="tg-t rk-t"><tr><th>#</th><th>SF</th><th>Target</th><th>MTD</th><th>Ach</th><th>Gap</th><th>MoM</th></tr>${rows}</table></div>`;
  }
  document.addEventListener('click',e=>{const b=e.target.closest('[data-rkm]');if(b){rm=b.dataset.rkm;rank()}});
  const oR=window.render;if(typeof oR==='function'){window.render=function(){const r=oR.apply(this,arguments);draw();try{rank()}catch(e){}return r}}
  draw();try{rank()}catch(e){}try{if(typeof S!=='undefined'&&S.tab==='tgd')render()}catch(e){}
})();
