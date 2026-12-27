// Tab "NGRS" (grup Trx): transaksi NGRS per outlet, per TAP (ngrs-data.js dari tools/ngrs_data.py). Ikut pilihan TAP + filter SF/Kecamatan di header.
(function(){
  if(typeof R==='undefined'||typeof NGRS==='undefined'||window.ARS&&ARS.bln)return;
  const es=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),nf=v=>Math.round(v).toLocaleString('id-ID'),tc=s=>String(s).toLowerCase().replace(/\b\w/g,c=>c.toUpperCase());
  const mom=(a,b)=>b?Math.round((a/b-1)*100):null,pf=p=>p==null?'–':(p>0?'▲ ':p<0?'▼ ':'')+Math.abs(p)+'%',cl=p=>p==null?'':p<0?'dn':'up';
  const MN=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'],cm=+String(NGRS.cm).slice(5)-1,CU=MN[cm],PV=MN[(cm+11)%12],gp=v=>(v>0?'+':'')+nf(v);
  let q='',srt='n',lim=100,pjp='';document.addEventListener('dgp-reset',()=>{q='';srt='n';lim=100;pjp=''});
  (window.eksporDaftar=window.eksporDaftar||[]).push(()=>{if(!q&&lim>=1e9)return null;const o=[q,lim];q='';lim=1e9;try{draw()}catch(e){}return()=>{q=o[0];lim=o[1];try{draw()}catch(e){}}});
  const tb=document.getElementById('tabs');
  if(tb&&!tb.querySelector('[data-t="ngrs"]')){const b=document.createElement('button');b.dataset.t='ngrs';b.textContent='🧾 NGRS';b.onclick=()=>{st.tab='ngrs';draw()};tb.appendChild(b)}
  if(typeof TABN!=='undefined')TABN.ngrs='NGRS';
  const keys=()=>TAP==='ALL'?['BBT','BAA','UJT']:[TAP];
  function data(){
    const by={};(O||[]).forEach(o=>by[String(o.id)]=o);
    let L=[];keys().forEach(k=>(NGRS.T[k]||[]).forEach(r=>{const o=by[r[0]];L.push({id:r[0],nm:r[1],kat:r[2],o:r[3],n:r[4],f:r[14],rs:r[15]||'',sf:o?o.sf:'Luar PJP',kec:o?o.kec:'Luar PJP'})}));
    return L.filter(x=>(!pjp||(pjp==='non')===(x.sf==='Luar PJP'))&&(!st.kec||x.kec===st.kec)&&(!st.sf||x.sf===st.sf))}
  const sum=a=>a.reduce((s,x)=>(s.o+=x.o,s.n+=x.n,s.f+=x.f,s.c++,x.n>0&&s.a++,s),{o:0,n:0,f:0,c:0,a:0});
  R.ngrs=function(){
    const L=data(),T=sum(L),p=mom(T.n,T.o),by={};L.forEach(x=>(by[x.sf]=by[x.sf]||[]).push(x));
    const sr=Object.entries(by).map(([k,a])=>({k,...sum(a)})).sort((a,b)=>b.n-a.n||b.o-a.o);
    const tr=sr.map(r=>{const m=mom(r.n,r.o);return `<tr><td class="l"><b>${es(tc(r.k))}</b></td><td>${nf(r.c)}</td><td>${nf(r.o)}</td><td><b>${nf(r.n)}</b></td><td class="${r.n-r.o<0?'dn':'up'}">${gp(r.n-r.o)}</td><td class="${cl(m)}">${pf(m)}</td></tr>`}).join('');
    const qq=q.trim().toLowerCase(),QL=L.filter(x=>!qq||x.nm.toLowerCase().includes(qq)||x.id.includes(qq)||x.rs.includes(qq)||String(x.kec).toLowerCase().includes(qq)||String(x.sf).toLowerCase().includes(qq));
    const KY={n:[x=>x.n,-1],gap:[x=>x.n-x.o,1],f:[x=>x.f,-1],mom:[x=>x.o?x.n/x.o-1:(x.n?9e9:-9e9),1],nm:[null,1]},[kf,dd]=KY[srt]||KY.n,dir=st.ord==='max'?-1:st.ord==='min'?1:dd;
    const LA=QL.slice().sort((a,b)=>kf?dir*(kf(a)-kf(b))||a.nm.localeCompare(b.nm):dir*a.nm.localeCompare(b.nm,'id')),LL=LA.slice(0,lim);
    const ol=LL.map((x,i)=>{const g=x.n-x.o,m=mom(x.n,x.o);return `<tr><td class="mu">${i+1}</td><td class="l"><b>${es(x.nm)}</b><br><span class="mu" style="font-size:11px">${x.id}${x.rs?' · '+x.rs:''} · ${x.sf==='Luar PJP'?'Luar PJP':es(tc(x.sf).split(' ')[0])+' · '+es(x.kec)}</span></td><td>${nf(x.f)}</td><td>${nf(x.o)}</td><td><b>${nf(x.n)}</b></td><td class="${g<0?'dn':'up'}">${gp(g)}</td><td class="${cl(m)}">${pf(m)}</td></tr>`}).join('');
    const sc=(k,l)=>`<button data-ngs="${k}" class="${srt===k?'on':''}">${l}</button>`;
    return `<div class="card"><h3>🧾 NGRS · ${es(TAP==='ALL'?'Cluster Rohil':'TAP '+TAPS[TAP])}</h3><div class="sub">Data s/d ${NGRS.c} ${CU}${p!=null&&p<-70?' · isi '+CU+' di SURYA belum lengkap':''}</div>
      <div class="bi-ch bi-s" style="margin-top:8px"><span class="mu">Outlet</span>${[['','Semua'],['pjp','PJP'],['non','Non PJP']].map(([k,l])=>`<button data-ngp="${k}" class="${pjp===k?'on':''}">${l}</button>`).join('')}</div>
      <div class="kpi kc" style="margin-top:10px"><div class="k"><div class="t">TRX ${CU} (1–${NGRS.c})</div><div class="v">${nf(T.n)}</div><div class="s"><span class="${cl(p)}">${pf(p)}</span> vs ${nf(T.o)} ${PV}</div></div>
      <div class="k"><div class="t">Outlet aktif ${CU}</div><div class="v">${nf(T.a)} <span style="font-size:14px;color:var(--mu)">/ ${nf(T.c)}</span></div><div class="s">ada transaksi</div></div>
      <div class="k"><div class="t">Gap vs ${PV}</div><div class="v ${T.n-T.o<0?'dn':'up'}">${gp(T.n-T.o)}</div><div class="s">periode sama</div></div>
      <div class="k"><div class="t">${PV} full</div><div class="v">${nf(T.f)}</div><div class="s">bulan penuh</div></div></div></div>
      <div class="card tw bi-c" style="margin-top:12px"><h3>Per SF</h3><table class="bi-t"><tr><th class="l">SF</th><th>Outlet</th><th>${PV}</th><th>${CU}</th><th>Gap</th><th>MoM</th></tr>${tr}
      <tr class="t"><td class="l">Total</td><td>${nf(T.c)}</td><td>${nf(T.o)}</td><td>${nf(T.n)}</td><td class="${T.n-T.o<0?'dn':'up'}">${gp(T.n-T.o)}</td><td class="${cl(p)}">${pf(p)}</td></tr></table></div>
      <div class="card tw bi-c" style="margin-top:12px"><h3>Daftar outlet</h3>
      <input id="ng-q" class="ry-q" type="search" placeholder="Cari nama / ID / no RS / kecamatan / SF" value="${es(q)}" autocomplete="off">
      <div class="bi-ch bi-s"><span class="mu">Urutkan</span>${sc('n',CU)}${sc('gap','Gap')}${sc('f',PV+' full')}${sc('mom','MoM %')}${sc('nm','Nama')}</div>
      <div class="sub">${nf(LA.length)} outlet${LA.length>LL.length?` · tampil ${nf(LL.length)}`:''}</div>
      <table class="bi-t"><tr><th>#</th><th class="l">Outlet</th><th>${PV} full</th><th>${PV}</th><th>${CU}</th><th>Gap</th><th>MoM</th></tr>${ol||'<tr><td colspan="7" class="mu" style="text-align:center;padding:14px">Tidak ada outlet yang cocok</td></tr>'}</table>
      ${LA.length>LL.length?`<div class="bi-ch" style="justify-content:center"><button data-ngl="100">Tampilkan 100 lagi</button><button data-ngl="all">Tampilkan semua (${nf(LA.length)})</button></div>`:''}</div>`};
  document.addEventListener('click',e=>{const b=e.target.closest('[data-ngs],[data-ngl],[data-ngp]');if(!b)return;if(b.dataset.ngp!==undefined){pjp=b.dataset.ngp;lim=100}else if(b.dataset.ngs)srt=b.dataset.ngs;else lim=b.dataset.ngl==='all'?1e9:lim+100;draw()});
  let qt;document.addEventListener('input',e=>{if(e.target.id!=='ng-q')return;q=e.target.value;lim=100;clearTimeout(qt);qt=setTimeout(()=>{const p=e.target.selectionStart;draw();const n=document.getElementById('ng-q');if(n){n.focus();try{n.setSelectionRange(p,p)}catch(_){}}},200)});
  try{if(st.tab==='ngrs')draw()}catch(e){}
})();
