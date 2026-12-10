// Tab program dari file "Program HQ Regional Sumbagteng" (data HQ di digipos-hq.js, dibuat tools/program_hq.py):
// 💧 Banjir Cuan (bjc), 👑 Sultan Sahabat (sts), 🔁 Cuan Renewal (crn). Ikut filter TAP/SF/Kecamatan/PJP; gaya tabel = tab Biometrik (bi-*).
(function(){
  if(typeof R==='undefined')return;
  const H=(typeof HQ!=='undefined'&&HQ)||{};
  const es=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),nf=v=>Math.round(+v||0).toLocaleString('id-ID'),tc=s=>String(s||'').toLowerCase().replace(/\b\w/g,c=>c.toUpperCase());
  const rp=v=>{v=+v||0;const a=Math.abs(v);return (v<0?'-':'')+(a>=1e9?(a/1e9).toFixed(2).replace('.',',')+' M':a>=1e6?(a/1e6).toFixed(1).replace('.',',')+' jt':a>=1e3?Math.round(a/1e3)+' rb':nf(a))};
  const pc=(a,b)=>b?Math.round(a/b*100):0,pcl=p=>p>=100?'up':p<50?'dn':'',pct=p=>p==null?'–':(p>0?'+':'')+p+'%';
  // Definisi program: kolom tabel, KPI, filter status, urutan
  const PG={
    bjc:{ik:'💧',nm:'Banjir Cuan',sub:'Revenue outlet bulan ini dibanding baseline. Bintang = reward program.',
      cols:[['Baseline',x=>rp(x[0]),{hm:1}],['Revenue',x=>`<b>${rp(x[1])}</b>`],['Growth',x=>`<span class="${x[3]<0?'dn':'up'}">${pct(Math.round(x[3]))}</span>`],['Trx',x=>nf(x[2]),{hm:1}],['Bintang',x=>nf(x[4])]],
      kpi:L=>{const s=L.reduce((a,x)=>(a.b+=x[0],a.r+=x[1],a.t+=x[2],a.s+=x[4],a.ok+=/achiev/i.test(x[5])||x[1]>=x[0]&&x[0]>0?1:0,a),{b:0,r:0,t:0,s:0,ok:0});const p=pc(s.r,s.b);
        return [['Peserta',nf(L.length),`${nf(s.ok)} sudah capai baseline`],['Revenue',rp(s.r),`<span class="${pcl(p)}">${p}%</span> dari baseline ${rp(s.b)}`],['Bintang',nf(s.s),'total reward'],['Trx',nf(s.t),'total transaksi']]},
      sf:[['Peserta',a=>a.length],['Capai',a=>a.filter(x=>x[1]>=x[0]&&x[0]>0).length],['Baseline',a=>rp(a.reduce((s,x)=>s+x[0],0)),{hm:1}],['Revenue',a=>rp(a.reduce((s,x)=>s+x[1],0))],['%',a=>{const p=pc(a.reduce((s,x)=>s+x[1],0),a.reduce((s,x)=>s+x[0],0));return `<span class="${pcl(p)}">${p}%</span>`}]],
      sfk:a=>a.reduce((s,x)=>s+x[1],0),
      st:[['all','Semua',x=>true],['ok','Capai baseline',x=>x[1]>=x[0]&&x[0]>0],['blm','Belum capai',x=>x[1]<x[0]],['dn','Growth minus',x=>x[3]<0],['bt','Dapat bintang',x=>x[4]>0]],
      so:[['rev','Revenue',x=>x[1],-1],['gr','Growth',x=>x[3],1],['bs','Baseline',x=>x[0],-1],['bt','Bintang',x=>x[4],-1]]},
    sts:{ik:'👑',nm:'Sultan Sahabat',sub:'Dealing Misi Sultan Sahabat: target revenue per tier (Sahabat/Mahakarya/Prioritas). Klik = sudah klik misi.',
      lbl:x=>es(x[0]),cols:[['Target',x=>rp(x[1])],['Ach',x=>`<b>${rp(x[2])}</b>`],['%',x=>{const p=pc(x[2],x[1]);return `<span class="${pcl(p)}">${p}%</span>`}],['Klik',x=>x[3]>0?'<span class="up">✓</span>':'<span class="dn">✗</span>'],['Star',x=>nf(x[6]),{hm:1}]],
      kpi:L=>{const s=L.reduce((a,x)=>(a.t+=x[1],a.a+=x[2],a.k+=x[3]>0?1:0,a.c+=x[2]>=x[1]&&x[1]>0?1:0,a.s+=x[6],a),{t:0,a:0,k:0,c:0,s:0});const p=pc(s.a,s.t);
        return [['Peserta',nf(L.length),`${nf(s.k)} sudah klik misi`],['Ach',rp(s.a),`<span class="${pcl(p)}">${p}%</span> dari target ${rp(s.t)}`],['Capai ≥100%',nf(s.c),'outlet'],['Star',nf(s.s),'total reward']]},
      sf:[['Peserta',a=>a.length],['Klik',a=>a.filter(x=>x[3]>0).length],['Target',a=>rp(a.reduce((s,x)=>s+x[1],0))],['Ach',a=>rp(a.reduce((s,x)=>s+x[2],0))],['%',a=>{const p=pc(a.reduce((s,x)=>s+x[2],0),a.reduce((s,x)=>s+x[1],0));return `<span class="${pcl(p)}">${p}%</span>`}]],
      sfk:a=>a.reduce((s,x)=>s+x[2],0),
      st:[['all','Semua',x=>true],['nk','Belum klik',x=>!(x[3]>0)],['lo','< 50%',x=>pc(x[2],x[1])<50],['md','50–99%',x=>{const p=pc(x[2],x[1]);return p>=50&&p<100}],['ok','≥ 100%',x=>x[1]>0&&x[2]>=x[1]]],
      so:[['ach','Ach',x=>x[2],-1],['pct','%',x=>x[1]?x[2]/x[1]:0,1],['tgt','Target',x=>x[1],-1],['star','Star',x=>x[6],-1]]},
    crn:{ik:'🔁',nm:'Cuan Renewal',sub:'RENEWAL Cuan Digistar: revenue & star renewal per outlet. Potensi = outlet ada trx CVM.',
      cols:[['Revenue',x=>`<b>${rp(x[0])}</b>`],['Trx',x=>nf(x[2]),{hm:1}],['Star',x=>nf(x[3])],['Trx CVM',x=>nf(x[4])],['Aktif',x=>x[1]>0?'<span class="up">✓</span>':x[4]>0?'<span class="dn">potensi</span>':'<span class="mu">–</span>']],
      kpi:L=>{const s=L.reduce((a,x)=>(a.r+=x[0],a.t+=x[2],a.s+=x[3],a.oa+=x[1]>0?1:0,a.po+=x[4]>0?1:0,a),{r:0,t:0,s:0,oa:0,po:0});
        return [['Outlet aktif',nf(s.oa),`dari ${nf(s.po)} potensi (trx CVM) · ${pc(s.oa,s.po)}%`],['Revenue',rp(s.r),`${nf(s.t)} trx`],['Star',nf(s.s),'total reward'],['Potensi belum aktif',nf(L.filter(x=>x[4]>0&&!(x[1]>0)).length),'ada trx CVM, belum renewal']]},
      sf:[['Outlet',a=>a.length],['Aktif',a=>a.filter(x=>x[1]>0).length],['Potensi',a=>a.filter(x=>x[4]>0).length],['Revenue',a=>rp(a.reduce((s,x)=>s+x[0],0))],['Star',a=>nf(a.reduce((s,x)=>s+x[3],0))]],
      sfk:a=>a.reduce((s,x)=>s+x[0],0),
      st:[['all','Semua',x=>true],['akt','Aktif',x=>x[1]>0],['pot','Potensi belum aktif',x=>x[4]>0&&!(x[1]>0)],['nol','Belum ada',x=>!(x[0]>0)&&!(x[4]>0)]],
      so:[['rev','Revenue',x=>x[0],-1],['trx','Trx',x=>x[2],-1],['cvm','Trx CVM',x=>x[4],-1],['star','Star',x=>x[3],-1]]},
    pvk:{ik:'🥊',nm:'Pareto Kompetitor',src:'Program Dealing Voucher Fisik Outlet Pareto Kompetitor',sub:'Target = history × growth. Realisasi dari ST.',
      cols:[['Target',x=>nf(x[2])],['Trx',x=>`<b>${nf(x[5])}</b>`],['%',x=>{const p=pc(x[5],x[2]);return `<span class="${pcl(p)}">${p}%</span>`}],['Rev',x=>rp(x[6]),{hm:1}],['XL / Isat',x=>nf(x[7])+' / '+nf(x[9]),{hm:1}]],
      kpi:L=>{const s=L.reduce((a,x)=>(a.t+=x[2],a.a+=x[5],a.tr+=x[3],a.r+=x[6],a.c+=x[2]>0&&x[5]>=x[2]?1:0,a.w+=x[4],a),{t:0,a:0,tr:0,r:0,c:0,w:0});const p=pc(s.a,s.t),q=pc(s.r,s.tr);
        return [['Peserta',nf(L.length),`${nf(s.c)} capai target`],['Trx',nf(s.a),`<span class="${pcl(p)}">${p}%</span> dari target ${nf(s.t)}`],['Revenue',rp(s.r),`<span class="${pcl(q)}">${q}%</span> dari target ${rp(s.tr)}`],['Reward',rp(s.w),'total program']]},
      sf:[['Peserta',a=>a.length],['Capai',a=>a.filter(x=>x[2]>0&&x[5]>=x[2]).length],['Target',a=>nf(a.reduce((s,x)=>s+x[2],0)),{hm:1}],['Trx',a=>nf(a.reduce((s,x)=>s+x[5],0))],['%',a=>{const p=pc(a.reduce((s,x)=>s+x[5],0),a.reduce((s,x)=>s+x[2],0));return `<span class="${pcl(p)}">${p}%</span>`}]],
      sfk:a=>a.reduce((s,x)=>s+x[5],0),
      st:[['all','Semua',x=>true],['ok','≥ 100%',x=>x[2]>0&&x[5]>=x[2]],['md','50–99%',x=>{const p=pc(x[5],x[2]);return p>=50&&p<100}],['lo','< 50%',x=>pc(x[5],x[2])<50]],
      so:[['trx','Trx',x=>x[5],-1],['pct','%',x=>x[2]?x[5]/x[2]:0,1],['tgt','Target',x=>x[2],-1],['rev','Rev',x=>x[6],-1]]},
    pso:{ik:'🎯',nm:'Program SO',src:'Program SO Sumbagteng',sub:'Scan stok di outlet (sell-out). SSGJ = outlet di site SSGJ.',
      cols:[['Stock',x=>nf(x[0])],['Stok >5',x=>nf(x[1]),{hm:1}],['Scan',x=>`<b>${nf(x[2])}</b>`],['Bintang',x=>nf(x[4]),{hm:1}],['SSGJ',x=>x[5]?'✓':'–',{hm:1}]],
      kpi:L=>{const s=L.reduce((a,x)=>(a.st+=x[0],a.s5+=x[1],a.sc+=x[2],a.oa+=x[3]>0?1:0,a.b+=x[4],a.g+=x[5],a.go+=x[5]&&x[3]>0?1:0,a),{st:0,s5:0,sc:0,oa:0,b:0,g:0,go:0});
        return [['Outlet',nf(L.length),`${nf(s.g)} SSGJ`],['Outlet scan',nf(s.oa),`${pc(s.oa,L.length)}% dari outlet · SSGJ ${nf(s.go)}/${nf(s.g)}`],['Scan',nf(s.sc),`stok ${nf(s.st)} · >5: ${nf(s.s5)}`],['Bintang',nf(s.b),'total program']]},
      sf:[['Outlet',a=>a.length],['SSGJ',a=>a.filter(x=>x[5]).length],['Scan outlet',a=>a.filter(x=>x[3]>0).length],['Scan',a=>nf(a.reduce((s,x)=>s+x[2],0))],['Stock',a=>nf(a.reduce((s,x)=>s+x[0],0)),{hm:1}]],
      sfk:a=>a.reduce((s,x)=>s+x[2],0),
      st:[['all','Semua',x=>true],['ssgj','SSGJ',x=>x[5]],['sc','Sudah scan',x=>x[3]>0],['bl','Belum scan',x=>!(x[3]>0)],['s5','Stok >5',x=>x[1]>0]],
      so:[['scan','Scan',x=>x[2],-1],['stok','Stock',x=>x[0],-1],['s5','Stok >5',x=>x[1],-1],['bin','Bintang',x=>x[4],-1]]},
    stb:{ik:'🤖',nm:'ST Bot',nosub:1,src:'ST Digipos Bot',sub:'',
      cols:[['ST PV',x=>`<b>${nf(x[0])}</b>`],['ST SA',x=>nf(x[1])],['Terakhir',x=>x[2]?x[2]+' Des':'–',{hm:1}]],
      kpi:L=>{const pv=L.reduce((a,x)=>a+x[0],0),sa=L.reduce((a,x)=>a+x[1],0);return [['Outlet ST',nf(L.length),'ada ST'],['ST PV',nf(pv),'pcs'],['ST SA',nf(sa),'pcs'],['Aktif PV ≥40',nf(L.filter(x=>x[0]>=40).length),`${pc(L.filter(x=>x[0]>=40).length,L.length)}%`]]},
      sf:[['Outlet',a=>a.length],['PV',a=>nf(a.reduce((s,x)=>s+x[0],0))],['SA',a=>nf(a.reduce((s,x)=>s+x[1],0))],['Aktif PV',a=>a.filter(x=>x[0]>=40).length],['Aktif SA',a=>a.filter(x=>x[1]>=5).length]],
      sfk:a=>a.reduce((s,x)=>s+x[0],0),
      st:[['all','Semua',x=>true],['pv','PV ≥ 40',x=>x[0]>=40],['pvl','PV < 40',x=>x[0]<40],['sa','SA ≥ 5',x=>x[1]>=5],['sa0','Ada SA',x=>x[1]>0],['p20','Top 20',x=>x[4]],['p100','Top 100',x=>x[5]],['pak','OSAKA',x=>x[6]],['posb','OSB',x=>x[7]]],
      so:[['pv','ST PV',x=>x[0],-1],['sa','ST SA',x=>x[1],-1],['tg','Terakhir',x=>+x[2]||0,-1]]},
    obr:{ik:'📶',nm:'OBOR Hot Promo',src:'OBOR – Outlet Broadband fOcus Hot pRomo',sub:'Trx Hot Promo bulan ini dibanding baseline (rata-rata Jul–Okt).',
      cols:[['Baseline',x=>nf(x[0])],['Ach',x=>`<b>${nf(x[1])}</b>`],['%',x=>{const p=pc(x[1],x[0]);return `<span class="${pcl(p)}">${p}%</span>`}],['Rev',x=>rp(x[2]),{hm:1}],['Est cashback',x=>rp(x[5]),{hm:1}]],
      kpi:L=>{const s=L.reduce((a,x)=>(a.b+=x[0],a.a+=x[1],a.r+=x[2],a.oa+=x[3]>0?1:0,a.k+=x[4]>0?1:0,a.e+=x[5],a.c+=x[0]>0&&x[1]>=x[0]?1:0,a),{b:0,a:0,r:0,oa:0,k:0,e:0,c:0});const p=pc(s.a,s.b);
        return [['Peserta',nf(L.length),`${nf(s.oa)} aktif (OA) · ${nf(s.c)} capai baseline`],['Ach trx',nf(s.a),`<span class="${pcl(p)}">${p}%</span> dari baseline ${nf(s.b)}`],['Revenue',rp(s.r),'Hot Promo'],['Est cashback',rp(s.e),`${nf(s.k)} outlet trx >20K`]]},
      sf:[['Peserta',a=>a.length],['OA',a=>a.filter(x=>x[3]>0).length],['Baseline',a=>nf(a.reduce((s,x)=>s+x[0],0)),{hm:1}],['Ach',a=>nf(a.reduce((s,x)=>s+x[1],0))],['%',a=>{const p=pc(a.reduce((s,x)=>s+x[1],0),a.reduce((s,x)=>s+x[0],0));return `<span class="${pcl(p)}">${p}%</span>`}]],
      sfk:a=>a.reduce((s,x)=>s+x[1],0),
      st:[['all','Semua',x=>true],['ok','Capai baseline',x=>x[0]>0&&x[1]>=x[0]],['blm','Belum capai',x=>x[1]<x[0]],['na','Belum aktif',x=>!(x[3]>0)]],
      so:[['ach','Ach',x=>x[1],-1],['pct','%',x=>x[0]?x[1]/x[0]:0,1],['bs','Baseline',x=>x[0],-1],['rev','Rev',x=>x[2],-1]]},
    rol:{ik:'🔄',nm:'Rollover Outlet',src:'Program Rollover Outlet (Roulet) Sumbagteng Q4 2026',sub:'Trx Roulet bulan ini dibanding baseline (History 202609).',
      cols:[['Baseline',x=>nf(x[0])],['Ach',x=>`<b>${nf(x[1])}</b>`],['%',x=>{const p=pc(x[1],x[0]);return `<span class="${pcl(p)}">${p}%</span>`}],['Rev',x=>rp(x[2]),{hm:1}],['Cashback',x=>rp(x[5]),{hm:1}]],
      kpi:L=>{const s=L.reduce((a,x)=>(a.b+=x[0],a.a+=x[1],a.r+=x[2],a.oa+=x[4]>0?1:0,a.k+=x[5],a.c+=x[0]>0&&x[1]>=x[0]?1:0,a),{b:0,a:0,r:0,oa:0,k:0,c:0});const p=pc(s.a,s.b);
        return [['Peserta',nf(L.length),`${nf(s.oa)} aktif (OA) · ${nf(s.c)} capai baseline`],['Ach trx',nf(s.a),`<span class="${pcl(p)}">${p}%</span> dari baseline ${nf(s.b)}`],['Revenue',rp(s.r),'Roulet'],['Cashback',rp(s.k),'estimasi']]},
      sf:[['Peserta',a=>a.length],['OA',a=>a.filter(x=>x[4]>0).length],['Baseline',a=>nf(a.reduce((s,x)=>s+x[0],0)),{hm:1}],['Ach',a=>nf(a.reduce((s,x)=>s+x[1],0))],['%',a=>{const p=pc(a.reduce((s,x)=>s+x[1],0),a.reduce((s,x)=>s+x[0],0));return `<span class="${pcl(p)}">${p}%</span>`}]],
      sfk:a=>a.reduce((s,x)=>s+x[1],0),
      st:[['all','Semua',x=>true],['ok','Capai baseline',x=>x[0]>0&&x[1]>=x[0]],['blm','Belum capai',x=>x[1]<x[0]],['na','Belum aktif',x=>!(x[4]>0)]],
      so:[['ach','Ach',x=>x[1],-1],['pct','%',x=>x[0]?x[1]/x[0]:0,1],['bs','Baseline',x=>x[0],-1],['cb','Cashback',x=>x[5],-1]]},
    r75:{ik:'⏱️',nm:'Redeem PV 7,5D',src:'Monitoring Program Redeem PV 7,5 Days',sub:'Stok PV 7,5 hari di outlet vs yang sudah di-scan (redeem).',
      cols:[['Stock',x=>nf(x[0])],['Scan',x=>`<b>${nf(x[1])}</b>`],['%',x=>{const p=pc(x[1],x[0]);return `<span class="${pcl(p)}">${p}%</span>`}],['Insentif',x=>rp(x[2]),{hm:1}]],
      kpi:L=>{const s=L.reduce((a,x)=>(a.st+=x[0],a.sc+=x[1],a.i+=x[2],a.os+=x[3]>0?1:0,a.oc+=x[4]>0?1:0,a),{st:0,sc:0,i:0,os:0,oc:0});const p=pc(s.sc,s.st);
        return [['Peserta',nf(L.length),`${nf(s.os)} ada stok · ${nf(s.oc)} sudah scan`],['Stock',nf(s.st),'pcs di outlet'],['Scan',nf(s.sc),`<span class="${pcl(p)}">${p}%</span> dari stock`],['Insentif',rp(s.i),'total']]},
      sf:[['Outlet',a=>a.length],['Scan',a=>a.filter(x=>x[4]>0).length],['Stock',a=>nf(a.reduce((s,x)=>s+x[0],0)),{hm:1}],['Pcs scan',a=>nf(a.reduce((s,x)=>s+x[1],0))],['%',a=>{const p=pc(a.reduce((s,x)=>s+x[1],0),a.reduce((s,x)=>s+x[0],0));return `<span class="${pcl(p)}">${p}%</span>`}]],
      sfk:a=>a.reduce((s,x)=>s+x[1],0),
      st:[['all','Semua',x=>true],['sc','Sudah scan',x=>x[1]>0],['bs','Ada stok, belum scan',x=>x[0]>0&&!(x[1]>0)],['ns','Tanpa stok',x=>!(x[0]>0)]],
      so:[['sc','Scan',x=>x[1],-1],['st','Stock',x=>x[0],-1],['pct','%',x=>x[0]?x[1]/x[0]:0,1],['ins','Insentif',x=>x[2],-1]]}
  };
  // Menu Fokus: Top 100, Top 20, OSAKA, OSB (satu menu per kategori). v = [t100,t20,osaka,osb,jarakSekolahKampus,jarakBank]
  const FK=[['t100','💯','Top 100'],['t20','🏆','Top 20'],['ak','🏫','OSAKA'],['osb','🏦','OSB']];
  const fkn=x=>FK.map((f,i)=>x[i]?f[2]:'').filter(Boolean);
  const kmf=v=>v&&v<99?v.toLocaleString('id-ID'):'–';
  FK.forEach(([key,ik,nm],ix)=>{
    const oth=FK.map((f,i)=>[f,i]).filter(a=>a[1]!==ix);
    PG[key]={ik,nm,nosub:1,src:'',sub:'',
      cols:[['Kategori',x=>`<b>${fkn(x).join('<br>')}</b>`]].concat(key==='ak'?[['Sekolah/kampus km',x=>kmf(x[4])]]:key==='osb'?[['Bank km',x=>kmf(x[5])]]:[]),
      kpi:L=>[['Outlet',nf(L.length),nm]].concat(oth.map(([f,i])=>[f[2],nf(L.filter(x=>x[i]).length),'juga '+f[2]])).slice(0,4),
      sf:[['Outlet',a=>a.length]].concat(oth.map(([f,i])=>[f[2],a=>a.filter(x=>x[i]).length])),
      sfk:a=>a.length,
      st:[['all','Semua',x=>true]].concat(oth.map(([f,i])=>['k'+i,'+ '+f[2],x=>x[i]])).concat([['solo','Hanya ini',x=>fkn(x).length===1]]),
      so:[['kat','Jumlah kategori',x=>fkn(x).length,-1]].concat(key==='ak'?[['jr','Jarak terdekat',x=>x[4]||99,1]]:key==='osb'?[['jr','Jarak terdekat',x=>x[5]||99,1]]:[])};
  });
  const S={};Object.keys(PG).forEach(k=>S[k]={mode:'all',q:'',srt:PG[k].so[0][0],lim:100});
  document.addEventListener('dgp-reset',()=>Object.keys(PG).forEach(k=>S[k]={mode:'all',q:'',srt:PG[k].so[0][0],lim:100}));
  const tb=document.getElementById('tabs');
  Object.keys(PG).forEach(k=>{
    if(tb&&!tb.querySelector(`[data-t="${k}"]`)){const b=document.createElement('button');b.dataset.t=k;b.textContent=PG[k].ik+' '+PG[k].nm;b.onclick=()=>{st.tab=k;draw()};tb.appendChild(b)}
    if(typeof TABN!=='undefined')TABN[k]=PG[k].nm;
    R[k]=()=>tab(k);
  });
  // ST Bot: rincian per profil (Top 20, Top 100, OSAKA, OSB, Reguler); aktif SA: Top 100 ≥10, OSB ≥3, lainnya ≥5 pcs; PV ≥40
  const PF=[['Top 20',4,5],['Top 100',5,10],['OSAKA',6,5],['OSB',7,3],['Reguler',8,5]];
  function profStb(){const d=H.stb;if(!d||!d.v||typeof sel!=='function')return '';const L=sel().map(o=>d.v[o.id]).filter(Boolean);if(!L.length)return '';
    const rows=PF.map(([n,i,t])=>{const a=L.filter(x=>x[i]);return `<tr><td class="l"><b>${n}</b></td><td>${a.length}</td><td>${a.filter(x=>x[1]>=t).length}</td><td>${nf(a.reduce((s,x)=>s+x[1],0))}</td><td>${a.filter(x=>x[0]>=40).length}</td><td>${nf(a.reduce((s,x)=>s+x[0],0))}</td></tr>`}).join('');
    return `<div class="card tw bi-c" style="margin-top:12px"><h3>Per profil</h3><table class="bi-t"><tr><th class="l">Profil</th><th>Outlet ST</th><th>Aktif SA</th><th>ST SA</th><th>Aktif PV</th><th>ST PV</th></tr>${rows}</table></div>`}
  const tabStb=R.stb;R.stb=()=>{const h=tabStb();const m=h.indexOf('<div class="card tw bi-c" style="margin-top:12px"><h3>Daftar outlet');return m<0?h+profStb():h.slice(0,m)+profStb()+h.slice(m)};
  // Pengaman: tabel yang masih lebih lebar dari kartunya (layar sempit) dibuat bisa digeser, jangan sampai kolom terpotong
  const css=document.createElement('style');css.textContent='.card.tw.bi-c.bi-x{overflow-x:auto}.hq-m{display:none}@media(max-width:420px){.hq-m{display:inline}.bi-t .hq-hm{display:none}}';document.head.appendChild(css);
  function fit(){document.querySelectorAll('.card.tw.bi-c').forEach(c=>{const t=c.querySelector('table');if(!t)return;c.classList.remove('bi-x');if(t.scrollWidth>c.clientWidth+1)c.classList.add('bi-x')})}
  addEventListener('resize',()=>{if(PG[st.tab])fit()});
  const hm=c=>c[2]&&c[2].hm?' class="hq-hm"':'';
  function buildFok(k){const t1=new Set((window.TOP100||[]).map(String)),t2=typeof top20==='function'?top20():new Set(),os=(H.osk&&H.osk.v)||{},v={},ix=FK.findIndex(f=>f[0]===k);
    new Set([...t1,...t2,...Object.keys(os)]).forEach(id=>{const o=os[id]||[],x=[t1.has(id)?1:0,t2.has(id)?1:0,o[0]||o[1]?1:0,o[2]?1:0,Math.min(o[3]||99,o[4]||99)%99||0,o[5]||0];if(x[ix])v[id]=x});
    H[k]={d:(H.osk&&H.osk.d)||'',v}}
  function tab(k){
    setTimeout(fit,0);
    if(FK.some(f=>f[0]===k))buildFok(k);
    const p=PG[k],d=H[k],s=S[k];
    if(!d||!d.v)return `<div class="card"><h3>${p.ik} ${es(p.nm)}</h3><div class="sub">Belum ada data. Kirim file <b>${es(p.src||'Program HQ Regional Sumbagteng')}</b> ke bot.</div></div>`;
    const v=id=>d.v[id];
    const L=(typeof sel==='function'?sel():[]).filter(o=>v(o.id));const X=L.map(o=>v(o.id));
    const kp=p.kpi(X).map(([t,val,sb])=>`<div class="k"><div class="t">${t}</div><div class="v">${val}</div><div class="s">${sb}</div></div>`).join('');
    const by={};L.forEach(o=>(by[o.sf]=by[o.sf]||[]).push(v(o.id)));
    const sfr=Object.entries(by).sort((a,b)=>p.sfk(b[1])-p.sfk(a[1])).map(([sf,a])=>`<tr><td class="l"><b>${es(tc(sf))}</b></td>${p.sf.map(c=>`<td${hm(c)}>${c[1](a)}</td>`).join('')}</tr>`).join('');
    const tot=`<tr class="t"><td class="l">Total</td>${p.sf.map(c=>`<td${hm(c)}>${c[1](X)}</td>`).join('')}</tr>`;
    const qq=s.q.trim().toLowerCase();
    const QL=L.filter(o=>!qq||[o.nm,o.id,o.kec,o.sf].some(x=>String(x||'').toLowerCase().includes(qq)));
    const cnt=Object.fromEntries(p.st.map(([m,,f])=>[m,QL.filter(o=>f(v(o.id))).length]));
    const flt=(p.st.find(x=>x[0]===s.mode)||p.st[0])[2];
    const [,,kf,dd]=p.so.find(x=>x[0]===s.srt)||p.so[0],dir=st.ord==='max'?-1:st.ord==='min'?1:dd;
    const LA=QL.filter(o=>flt(v(o.id))).sort((a,b)=>dir*(kf(v(a.id))-kf(v(b.id)))||String(a.nm).localeCompare(String(b.nm),'id'));
    const LL=LA.slice(0,s.lim);
    const ol=LL.map((o,i)=>`<tr><td class="mu">${i+1}</td><td class="l"><b>${es(o.nm)}</b><br><span class="mu" style="font-size:11px">${p.lbl?`<b>${p.lbl(v(o.id))}</b> · `:''}${p.cols.filter(c=>c[2]&&c[2].hm).map(c=>`<span class="hq-m">${c[0]} ${c[1](v(o.id))} · </span>`).join('')}${o.id} · ${es(tc(o.sf).split(' ')[0])} · ${es(o.kec||'')}</span></td>${p.cols.map(c=>`<td${hm(c)}>${c[1](v(o.id))}</td>`).join('')}</tr>`).join('');
    const ch=p.st.map(([m,l])=>`<button data-hqm="${k}:${m}" class="${s.mode===m?'on':''}">${l} <span class="mu">${nf(cnt[m])}</span></button>`).join('');
    const sc=p.so.map(([m,l])=>`<button data-hqs="${k}:${m}" class="${s.srt===m?'on':''}">${l}</button>`).join('');
    return `<div class="card"><h3>${p.ik} ${es(p.nm)}</h3>${d.d?`<div class="sub">Data s/d ${es(d.d)}</div>`:''}
      ${L.length?`<div class="kpi kc" style="margin-top:10px">${kp}</div>`:`<div class="sub" style="margin-top:10px">Tidak ada outlet peserta untuk filter ini.</div>`}</div>
      ${L.length?`<div class="card tw bi-c" style="margin-top:12px"><h3>Per SF</h3><table class="bi-t"><tr><th class="l">SF</th>${p.sf.map(c=>`<th${hm(c)}>${c[0]}</th>`).join('')}</tr>${sfr}${tot}</table></div>
      <div class="card tw bi-c" style="margin-top:12px"><h3>Daftar outlet</h3>
      <input id="hq-q" data-k="${k}" class="bi-q" type="search" placeholder="Cari nama / ID / kecamatan / SF" value="${es(s.q)}" autocomplete="off">
      <div class="bi-ch">${ch}</div><div class="bi-ch bi-s"><span class="mu">Urutkan</span>${sc}</div>
      <div class="sub">${nf(LA.length)} outlet${LA.length>LL.length?` · tampil ${nf(LL.length)}`:''}</div>
      <table class="bi-t"><tr><th>#</th><th class="l">Outlet</th>${p.cols.map(c=>`<th${hm(c)}>${c[0]}</th>`).join('')}</tr>${ol||`<tr><td colspan="${p.cols.length+2}" class="mu" style="text-align:center;padding:14px">Tidak ada outlet yang cocok</td></tr>`}</table>
      ${LA.length>LL.length?`<div class="bi-ch" style="justify-content:center"><button data-hql="${k}:100">Tampilkan 100 lagi</button><button data-hql="${k}:all">Tampilkan semua (${nf(LA.length)})</button></div>`:''}</div>`:''}`;
  }
  document.addEventListener('click',e=>{const b=e.target.closest('[data-hqm],[data-hqs],[data-hql]');if(!b)return;
    const [k,m]=(b.dataset.hqm||b.dataset.hqs||b.dataset.hql).split(':'),s=S[k];if(!s)return;
    if(b.dataset.hqm)s.mode=m,s.lim=100;else if(b.dataset.hqs)s.srt=m;else s.lim=m==='all'?1e9:s.lim+100;draw()});
  let qt;document.addEventListener('input',e=>{if(e.target.id!=='hq-q')return;const s=S[e.target.dataset.k];if(!s)return;s.q=e.target.value;s.lim=100;clearTimeout(qt);
    qt=setTimeout(()=>{const p=e.target.selectionStart;draw();const n=document.getElementById('hq-q');if(n){n.focus();try{n.setSelectionRange(p,p)}catch(_){}}},200)});
  try{if(PG[st.tab])draw()}catch(e){}
})();
