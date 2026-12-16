// Tab "Renewal By.U": program Renewal By.U per outlet (CV.v[id][idx] = [bulan lalu full, bulan lalu periode sama, bulan ini MTD], dari digipos-cvm.js). Pola sama dengan digipos-bio.js (pakai CSS-nya).
(function(){
  if(typeof R==='undefined'||typeof CV==='undefined')return;
  const BI=CV.g.indexOf('Renewal By.U');if(BI<0)return;
  const es=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),nf=v=>Math.round(v).toLocaleString('id-ID'),tc=s=>String(s).toLowerCase().replace(/\b\w/g,c=>c.toUpperCase());
  const mom=(a,b)=>b?Math.round((a/b-1)*100):null,pf=p=>p==null?'–':(p>0?'▲ ':p<0?'▼ ':'')+Math.abs(p)+'%',cl=p=>p==null?'':p<0?'dn':'up';
  const MN=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'],cu=()=>{const m=/(Jan|Feb|Mar|Apr|Mei|Jun|Jul|Agu|Sep|Okt|Nov|Des)/.exec(lb());return m?m[1]:(CV.bln||'Nov')},pv=()=>MN[(MN.indexOf(cu())+11)%12];
  const lb=()=>CV.dd&&CV.dd[BI]?CV.dd[BI]:'1–'+CV.d+' '+(CV.bln||'Nov');
  let mode='all',q='',srt='nov',lim=100;document.addEventListener('dgp-reset',()=>{mode='all';q='';srt='nov';lim=100});(window.eksporDaftar=window.eksporDaftar||[]).push(()=>{if(mode==='all'&&!q&&lim>=1e9)return null;const o=[mode,q,lim];mode='all';q='';lim=1e9;draw();return()=>{[mode,q,lim]=o;draw()}});
  const tb=document.getElementById('tabs');
  if(tb&&!tb.querySelector('[data-t="rby"]')){const b=document.createElement('button');b.dataset.t='rby';b.textContent='🔁 Renewal By.U';b.onclick=()=>{st.tab='rby';draw()};const k=tb.querySelector('[data-t="cuan"]')||tb.querySelector('[data-t="site"]');k?tb.insertBefore(b,k):tb.appendChild(b)}
  if(typeof TABN!=='undefined')TABN.rby='Renewal By.U';
  const v=id=>(CV.v[id]||[])[BI]||null;
  function sum(L){const s={n:0,a:0,of:0,o:0,nv:0};L.forEach(o=>{const x=v(o.id);if(!x)return;s.n++;s.of+=x[0];s.o+=x[1];s.nv+=x[2];if(x[2]>0)s.a++});return s}
  const _rby=function(){
    const L=sel().filter(o=>v(o.id)),T=sum(L),p=mom(T.nv,T.o);
    const by={};L.forEach(o=>(by[o.sf]=by[o.sf]||[]).push(o));
    const rows=Object.entries(by).map(([sf,a])=>({sf,...sum(a)})).sort((a,b)=>b.nv-a.nv);
    const tr=rows.map(r=>{const q=mom(r.nv,r.o);return `<tr><td class="l"><b>${es(tc(r.sf))}</b></td><td>${r.a}<span class="mu">/${r.n}</span></td><td>${nf(r.o)}</td><td><b>${nf(r.nv)}</b></td><td class="${r.nv-r.o<0?'dn':'up'}">${r.nv-r.o>0?'+':''}${nf(r.nv-r.o)}</td><td class="${cl(q)}">${pf(q)}</td></tr>`}).join('');
    const MF={all:x=>true,akt:x=>x[2]>0,dn:x=>x[2]<x[1],up:x=>x[2]>x[1],off:x=>x[2]===0&&x[0]>0,nol:x=>!x[0]&&!x[1]&&!x[2]};
    const qq=q.trim().toLowerCase(),cnt={};Object.keys(MF).forEach(k=>cnt[k]=0);
    const QL=L.filter(o=>!qq||String(o.nm||'').toLowerCase().includes(qq)||String(o.id).includes(qq)||String(o.kec||'').toLowerCase().includes(qq)||String(o.sf||'').toLowerCase().includes(qq));
    QL.forEach(o=>{const x=v(o.id);for(const k in MF)if(MF[k](x))cnt[k]++});
    const KY={nov:[x=>x[2],-1],gap:[x=>x[2]-x[1],1],okt:[x=>x[0],-1],mom:[x=>x[1]?x[2]/x[1]-1:(x[2]?9e9:-9e9),1],nm:[null,1]};
    const [kf,dd]=KY[srt]||KY.nov,dir=st.ord==='max'?-1:st.ord==='min'?1:dd;
    const LA=QL.filter(o=>MF[mode](v(o.id))).sort((a,b)=>kf?dir*(kf(v(a.id))-kf(v(b.id)))||String(a.nm).localeCompare(String(b.nm)):dir*String(a.nm).localeCompare(String(b.nm),'id'));
    const LL=LA.slice(0,lim),LT=LA.reduce((s,o)=>{const x=v(o.id);s.o+=x[1];s.nv+=x[2];return s},{o:0,nv:0});
    const ol=LL.map((o,i)=>{const x=v(o.id),g=x[2]-x[1],m=mom(x[2],x[1]);return `<tr><td class="mu">${i+1}</td><td class="l"><b>${es(o.nm)}</b><br><span class="mu" style="font-size:11px">${o.id} · ${es(tc(o.sf).split(' ')[0])} · ${es(o.kec||'')}</span></td><td>${nf(x[0])}</td><td>${nf(x[1])}</td><td><b>${nf(x[2])}</b></td><td class="${g<0?'dn':g>0?'up':'mu'}">${g>0?'+':''}${nf(g)}</td><td class="${cl(m)}">${pf(m)}</td></tr>`}).join('');
    const ch=(k,l)=>`<button data-rym="${k}" class="${mode===k?'on':''}">${l} <span class="mu">${nf(cnt[k])}</span></button>`,sc=(k,l)=>`<button data-rys="${k}" class="${srt===k?'on':''}">${l}</button>`;
    return (typeof fbar==='function'?fbar():'')+`<div class="card"><h3>🔁 Renewal By.U</h3>
      <div class="kpi kc" style="margin-top:10px"><div class="k"><div class="t">Trx Nov (${es(lb())})</div><div class="v">${nf(T.nv)}</div><div class="s"><span class="${cl(p)}">${pf(p)}</span> vs ${nf(T.o)} Okt</div></div>
      <div class="k"><div class="t">Outlet aktif Nov</div><div class="v">${nf(T.a)} <span style="font-size:14px;color:var(--mu)">/ ${nf(T.n)}</span></div><div class="s">sudah renewal</div></div>
      <div class="k"><div class="t">Gap vs Okt</div><div class="v ${T.nv-T.o<0?'dn':'up'}">${T.nv-T.o>0?'+':''}${nf(T.nv-T.o)}</div><div class="s">periode sama</div></div>
      <div class="k"><div class="t">Okt full</div><div class="v">${nf(T.of)}</div><div class="s">target pembanding bulan penuh</div></div></div></div>
      <div class="card tw bi-c" style="margin-top:12px"><h3>Per SF</h3><table class="bi-t"><tr><th class="l">SF</th><th>Aktif</th><th>Okt</th><th>Nov</th><th>Gap</th><th>MoM</th></tr>${tr}
      <tr class="t"><td class="l">Total</td><td>${T.a}<span class="mu">/${T.n}</span></td><td>${nf(T.o)}</td><td>${nf(T.nv)}</td><td class="${T.nv-T.o<0?'dn':'up'}">${T.nv-T.o>0?'+':''}${nf(T.nv-T.o)}</td><td class="${cl(p)}">${pf(p)}</td></tr></table></div>
      <div class="card tw bi-c" style="margin-top:12px"><h3>Daftar outlet</h3>
      <input id="ry-q" class="ry-q" type="search" placeholder="Cari nama / ID / kecamatan / SF" value="${es(q)}" autocomplete="off">
      <div class="bi-ch">${ch('all','Semua')}${ch('akt','Aktif Nov')}${ch('dn','Turun')}${ch('up','Naik')}${ch('off','Okt ada, Nov 0')}${ch('nol','Belum pernah')}</div>
      <div class="bi-ch bi-s"><span class="mu">Urutkan</span>${sc('nov','Nov')}${sc('gap','Gap')}${sc('okt','Okt full')}${sc('mom','MoM %')}${sc('nm','Nama')}</div>
      <div class="sub">${nf(LA.length)} outlet${LA.length>LL.length?` · tampil ${nf(LL.length)}`:''} · ${es(cu())} ${nf(LT.nv)} · Gap <span class="${LT.nv-LT.o<0?'dn':'up'}">${LT.nv-LT.o>0?'+':''}${nf(LT.nv-LT.o)}</span></div>
      <table class="bi-t"><tr><th>#</th><th class="l">Outlet</th><th>Okt full</th><th>Okt</th><th>Nov</th><th>Gap</th><th>MoM</th></tr>${ol||'<tr><td colspan="7" class="mu" style="text-align:center;padding:14px">Tidak ada outlet yang cocok</td></tr>'}</table>
      ${LA.length>LL.length?`<div class="bi-ch" style="justify-content:center"><button data-ryl="100">Tampilkan 100 lagi</button><button data-ryl="all">Tampilkan semua (${nf(LA.length)})</button></div>`:''}</div>`};
  const FN={Jan:'Januari',Feb:'Februari',Mar:'Maret',Apr:'April',Mei:'Mei',Jun:'Juni',Jul:'Juli',Agu:'Agustus',Sep:'September',Okt:'Oktober',Nov:'November',Des:'Desember'};
  R.rby=function(){const c=cu(),q=pv();return _rby().replace(/Oktober|\bOkt\b|\bNov\b/g,m=>m==='Oktober'?FN[q]:m==='Okt'?q:c)};
  document.addEventListener('click',e=>{const b=e.target.closest('[data-rym],[data-rys],[data-ryl]');if(!b)return;
    if(b.dataset.rym)mode=b.dataset.rym,lim=100;else if(b.dataset.rys)srt=b.dataset.rys;else lim=b.dataset.ryl==='all'?1e9:lim+100;draw()});
  let qt;document.addEventListener('input',e=>{if(e.target.id!=='ry-q')return;q=e.target.value;lim=100;clearTimeout(qt);qt=setTimeout(()=>{const p=e.target.selectionStart;draw();const n=document.getElementById('ry-q');if(n){n.focus();try{n.setSelectionRange(p,p)}catch(_){}}},200)});
  try{if(st.tab==='rby')draw()}catch(e){}
})();
