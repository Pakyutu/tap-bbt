// Tab "Biometrik": program Biometrik per outlet (CV.v[id][4] = [Okt full, Okt periode sama, Nov MTD], dari digipos-cvm.js) + FR Biometric Top 20 (D.FR).
// Kartu ringkas bersama (Biometrik, Renewal By.U, NGRS): angka utama, lingkaran outlet aktif, lalu pembanding.
window.heroK=function(o){
  const f=v=>Math.round(v).toLocaleString('id-ID'),pr=o.n?Math.round(o.a/o.n*100):0;
  return `<div class="hk"><div class="hk-a"><div><div class="hk-t">${o.judul}</div><div class="hk-v">${f(o.v)}</div><em class="${o.cl}">${o.pct}</em></div>
  <div class="hk-o"><div class="hk-r" style="--p:${pr}"><b>${pr}%</b></div><div class="hk-t">${o.ket}</div><small>${f(o.a)} / ${f(o.n)}</small></div></div>
  <div class="hk-b"><div><span>${o.lp}</span><b>${f(o.prev)}</b></div><div><span>Gap</span><b class="${o.gap<0?'dn':'up'}">${o.gap>0?'+':''}${f(o.gap)}</b></div><div><span>${o.lf}</span><b>${f(o.full)}</b></div></div></div>`;
};
(function(){
  if(typeof R==='undefined'||typeof CV==='undefined')return;
  const BI=CV.g.indexOf('Biometrik');if(BI<0)return;
  const es=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),nf=v=>Math.round(v).toLocaleString('id-ID'),tc=s=>String(s).toLowerCase().replace(/\b\w/g,c=>c.toUpperCase());
  const mom=(a,b)=>b?Math.round((a/b-1)*100):null,pf=p=>p==null?'–':(p>0?'▲ ':p<0?'▼ ':'')+Math.abs(p)+'%',cl=p=>p==null?'':p<0?'dn':'up';
  const MN=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'],cu=()=>{const m=/(Jan|Feb|Mar|Apr|Mei|Jun|Jul|Agu|Sep|Okt|Nov|Des)/.exec(lb());return m?m[1]:(CV.bln||'Nov')},pv=()=>MN[(MN.indexOf(cu())+11)%12];
  const lb=()=>CV.dd&&CV.dd[BI]?CV.dd[BI]:'1–'+CV.d+' '+(CV.bln||'Nov');
  let mode='all',q='',srt='nov',lim=100;document.addEventListener('dgp-reset',()=>{mode='all';q='';srt='nov';lim=100});(window.eksporDaftar=window.eksporDaftar||[]).push(()=>{if(mode==='all'&&!q&&lim>=1e9)return null;const o=[mode,q,lim];mode='all';q='';lim=1e9;draw();return()=>{[mode,q,lim]=o;draw()}});
  const tb=document.getElementById('tabs');
  if(tb&&!tb.querySelector('[data-t="bio"]')){const b=document.createElement('button');b.dataset.t='bio';b.textContent='🧬 Biometrik';b.onclick=()=>{st.tab='bio';draw()};const k=tb.querySelector('[data-t="cuan"]')||tb.querySelector('[data-t="site"]');k?tb.insertBefore(b,k):tb.appendChild(b)}
  if(typeof TABN!=='undefined')TABN.bio='Biometrik';
  const css=document.createElement('style');css.textContent='@media(max-width:700px){.kc{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.kc .k{padding:10px 12px!important;min-height:0!important}.kc .k .v{font-size:22px!important;line-height:1.1}.kc .k .t{font-size:10px!important}.kc .k .s{font-size:11.5px!important}.kc .k:first-child:nth-last-child(3){grid-column:1/-1}.bi-t th,.bi-t td,.tj-t th,.tj-t td{padding:6px 5px!important}.bi-t,.tj-t{font-size:12px!important}.bi-t th,.tj-t th{font-size:10px!important;letter-spacing:0!important}.bi-t td.l,.tj-t td.l,.bi-t th.l,.tj-t th.l{width:112px!important;min-width:112px!important;max-width:112px!important;white-space:normal!important;line-height:1.2}}.bi-t{width:100%;border-collapse:collapse;font-size:12.5px}.bi-t th{font-size:11px;color:var(--mu);font-weight:600;text-align:right;padding:5px 6px;border-bottom:1px solid var(--bd)}.bi-t td{padding:6px;border-bottom:1px solid var(--bd);text-align:right}.bi-t .l{text-align:left}.bi-t tr.t td{font-weight:700;border-top:2px solid var(--bd)}.bi-t .mu{color:var(--mu)}.bi-t .up{color:var(--ok)}.bi-t .dn{color:var(--dn)}.bi-ch{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.bi-ch button{border:1px solid var(--bd);background:transparent;color:inherit;border-radius:999px;padding:5px 11px;font-size:12.5px;cursor:pointer}.bi-ch button.on{background:var(--ac);color:#fff;border-color:var(--ac)}.bi-ch button.on .mu{color:#fff;opacity:.85}.bi-s{align-items:center}.bi-s>span{font-size:12px;margin-right:2px}.card.tw.bi-c{overflow-x:clip;overflow-y:visible}.bi-c .bi-t th{position:sticky;top:max(var(--bi-top,0px),env(safe-area-inset-top,0px));z-index:2;background:var(--card);box-shadow:0 1px 0 var(--bd),0 4px 6px -4px rgba(0,0,0,.18)}.bi-c .bi-t tr>th:first-child,#P .bi-c .bi-t tr>th:first-child,.tw.bi-c table tr>th:first-child{z-index:4}@media(max-width:400px){.bi-c .bi-t th,.bi-c .bi-t td{padding:6px 3px!important}.bi-c .bi-t td.l,.bi-c .bi-t th.l{width:96px!important;min-width:96px!important;max-width:96px!important}.bi-c .bi-t{font-size:11.5px!important}.bi-c .bi-t th{font-size:9.5px!important}}.bi-q{width:100%;box-sizing:border-box;margin:8px 0 0;padding:9px 12px;border:1px solid var(--bd);border-radius:10px;background:var(--card);color:inherit;font-size:14px}';document.head.appendChild(css);
  // Judul tabel menempel di BAWAH header aplikasi (.top), yang ikut menempel di layar lebar (laptop/tablet), tidak di HP.
  const setTop=()=>{const t=document.querySelector('.top');let h=0;if(t){const cs=getComputedStyle(t);if(cs.position==='sticky'||cs.position==='fixed')h=t.getBoundingClientRect().height+(parseFloat(cs.top)||0)}document.documentElement.style.setProperty('--bi-top',Math.round(h)+'px')};
  setTop();addEventListener('resize',setTop);try{const t=document.querySelector('.top');if(t&&window.ResizeObserver)new ResizeObserver(setTop).observe(t)}catch(e){}
  const v=id=>(CV.v[id]||[])[BI]||null;
  function sum(L){const s={n:0,a:0,of:0,o:0,nv:0};L.forEach(o=>{const x=v(o.id);if(!x)return;s.n++;s.of+=x[0];s.o+=x[1];s.nv+=x[2];if(x[2]>0)s.a++});return s}
  const _bio=function(){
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
    const ch=(k,l)=>`<button data-bim="${k}" class="${mode===k?'on':''}">${l} <span class="mu">${nf(cnt[k])}</span></button>`,sc=(k,l)=>`<button data-bis="${k}" class="${srt===k?'on':''}">${l}</button>`;
    const ids=new Set(L.map(o=>o.id)),FR=((D.FR||{}).rows||[]).filter(r=>ids.has(r[0])||!L.length).sort((a,b)=>b[4]-a[4]);
    const fr=FR.map((r,i)=>`<tr><td class="mu">${i+1}</td><td class="l"><b>${es(r[1])}</b><br><span class="mu" style="font-size:11px">${r[0]} · ${es(tc(r[2]).split(' ')[0])} · ${es(tc(r[3]))}</span></td><td><b>${nf(r[4])}</b></td><td>${r[4]>0?'<span class="up">✓ Aktif</span>':'<span class="dn">Belum</span>'}</td></tr>`).join('');
    return (typeof fbar==='function'?fbar():'')+`<div class="card"><h3>🧬 Biometrik</h3>
      ${heroK({judul:`Trx Nov (${es(lb())})`,v:T.nv,cl:cl(p),pct:pf(p),a:T.a,n:T.n,ket:'Outlet aktif Nov',lp:'Okt periode sama',prev:T.o,gap:T.nv-T.o,lf:'Okt full',full:T.of})}</div>
      <div class="card tw bi-c" style="margin-top:12px"><h3>Per SF</h3><table class="bi-t"><tr><th class="l">SF</th><th>Aktif</th><th>Okt</th><th>Nov</th><th>Gap</th><th>MoM</th></tr>${tr}
      <tr class="t"><td class="l">Total</td><td>${T.a}<span class="mu">/${T.n}</span></td><td>${nf(T.o)}</td><td>${nf(T.nv)}</td><td class="${T.nv-T.o<0?'dn':'up'}">${T.nv-T.o>0?'+':''}${nf(T.nv-T.o)}</td><td class="${cl(p)}">${pf(p)}</td></tr></table></div>
      <div class="card tw bi-c" style="margin-top:12px"><h3>Daftar outlet</h3>
      <input id="bi-q" class="bi-q" type="search" placeholder="Cari nama / ID / kecamatan / SF" value="${es(q)}" autocomplete="off">
      <div class="bi-ch">${ch('all','Semua')}${ch('akt','Aktif Nov')}${ch('dn','Turun')}${ch('up','Naik')}${ch('off','Okt ada, Nov 0')}${ch('nol','Belum pernah')}</div>
      <div class="bi-ch bi-s"><span class="mu">Urutkan</span>${sc('nov','Nov')}${sc('gap','Gap')}${sc('okt','Okt full')}${sc('mom','MoM %')}${sc('nm','Nama')}</div>
      <div class="sub">${nf(LA.length)} outlet${LA.length>LL.length?` · tampil ${nf(LL.length)}`:''} · ${es(cu())} ${nf(LT.nv)} · Gap <span class="${LT.nv-LT.o<0?'dn':'up'}">${LT.nv-LT.o>0?'+':''}${nf(LT.nv-LT.o)}</span></div>
      <table class="bi-t"><tr><th>#</th><th class="l">Outlet</th><th>Okt full</th><th>Okt</th><th>Nov</th><th>Gap</th><th>MoM</th></tr>${ol||'<tr><td colspan="7" class="mu" style="text-align:center;padding:14px">Tidak ada outlet yang cocok</td></tr>'}</table>
      ${LA.length>LL.length?`<div class="bi-ch" style="justify-content:center"><button data-bil="100">Tampilkan 100 lagi</button><button data-bil="all">Tampilkan semua (${nf(LA.length)})</button></div>`:''}</div>
      ${FR.length?`<div class="card tw bi-c" style="margin-top:12px"><h3>FR Biometric · Top 20</h3><div class="sub">Data ${D.FR.d} ${es(cu())}</div><table class="bi-t"><tr><th>#</th><th class="l">Outlet</th><th>FR</th><th>Status</th></tr>${fr}</table></div>`:''}`};
  const FN={Jan:'Januari',Feb:'Februari',Mar:'Maret',Apr:'April',Mei:'Mei',Jun:'Juni',Jul:'Juli',Agu:'Agustus',Sep:'September',Okt:'Oktober',Nov:'November',Des:'Desember'};
  R.bio=function(){const c=cu(),q=pv();return _bio().replace(/Oktober|\bOkt\b|\bNov\b/g,m=>m==='Oktober'?FN[q]:m==='Okt'?q:c)};
  document.addEventListener('click',e=>{const b=e.target.closest('[data-bim],[data-bis],[data-bil]');if(!b)return;
    if(b.dataset.bim)mode=b.dataset.bim,lim=100;else if(b.dataset.bis)srt=b.dataset.bis;else lim=b.dataset.bil==='all'?1e9:lim+100;draw()});
  let qt;document.addEventListener('input',e=>{if(e.target.id!=='bi-q')return;q=e.target.value;lim=100;clearTimeout(qt);qt=setTimeout(()=>{const p=e.target.selectionStart;draw();const n=document.getElementById('bi-q');if(n){n.focus();try{n.setSelectionRange(p,p)}catch(_){}}},200)});
  try{if(st.tab==='bio')draw()}catch(e){}
})();
