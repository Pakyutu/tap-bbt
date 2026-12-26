/* Klik judul kolom tabel = urut kecil↔besar (klik lagi = balik). Berlaku semua tabel; baris total (tr.t) tetap di bawah. */
(function(){
  const S=new Map(); // kunci tabel -> {c,d}
  let busy=false;
  const css=document.createElement('style');
  css.textContent='th[data-so]{cursor:pointer;user-select:none}th[data-so]:hover{color:var(--tx)}th.so-a::after{content:" ▲";font-size:.8em}th.so-d::after{content:" ▼";font-size:.8em}';
  document.head.appendChild(css);
  const num=t=>{
    t=t.replace(/ /g,' ').trim();
    if(!t||/^[–—−-]$/.test(t))return null;
    const m=t.match(/^[+\-−]?\s*[\d.,]+/);if(!m)return NaN;
    let x=m[0].replace(/\s/g,'').replace('−','-').replace('+','');
    x=x.includes(',')?x.replace(/\./g,'').replace(',','.'):x.replace(/\./g,'');
    // akhiran satuan: "15 rb" = 15.000, "1,2 jt" = 1.200.000
    const u=(t.slice(m[0].length).match(/^\s*(rb|jt|M|T)(?![A-Za-z])/)||[])[1];
    const n=parseFloat(x)*({rb:1e3,jt:1e6,M:1e9,T:1e12}[u]||1);return isNaN(n)?NaN:n;
  };
  const cellTxt=c=>{const b=c.querySelector('b');return (b?b.textContent:c.textContent)||''};
  const key=t=>{const h=t.closest('.card');return (h&&h.querySelector('h3')?h.querySelector('h3').textContent:'')+'|'+(t.id||'')+'|'+(hdrRows(t).map(h=>h.textContent.replace(/\s+/g,'').length).join('-'))};
  const hdrRows=t=>[...t.rows].filter(r=>r.cells.length&&[...r.cells].every(c=>c.tagName==='TH'));
  const colOf=th=>{let i=0;for(const c of th.parentElement.cells){if(c===th)return i;i+=c.colSpan||1}return -1};
  function sort(t,c,d){
    const tb=t.tBodies[0]||t;const all=[...tb.rows];
    const body=all.filter(r=>[...r.cells].some(x=>x.tagName==='TD')&&!r.classList.contains('t')&&![...r.cells].some(x=>x.colSpan>1));
    if(body.length<2)return d||'a';
    const tail=all.filter(r=>r.classList.contains('t'));
    const val=r=>{const cell=r.cells[c];return cell?cellTxt(cell):''};
    const nums=body.map(r=>num(val(r)));
    const isNum=nums.filter(x=>x!==null).every(x=>!isNaN(x))&&nums.some(x=>x!==null);
    if(!d)d=isNum?'d':'a';
    const idx=new Map(body.map((r,i)=>[r,i]));
    body.sort((a,b)=>{
      let r;
      if(isNum){const x=nums[idx.get(a)],y=nums[idx.get(b)];
        if(x===null&&y===null)r=0;else if(x===null)return 1;else if(y===null)return -1;else r=x-y;}
      else r=val(a).localeCompare(val(b),'id',{numeric:true});
      return (d==='d'?-r:r)||idx.get(a)-idx.get(b)});
    busy=true;
    body.forEach(r=>tb.insertBefore(r,tail[0]||null));
    // pastikan baris di atas (judul) tetap di tempat: pindahkan body sesudah baris judul terakhir
    const hs=hdrRows(t);const last=hs[hs.length-1];
    if(last&&tb.contains(last)){let p=last;body.forEach(r=>{p.after(r);p=r})}
    busy=false;
    hdrRows(t).forEach(h=>[...h.cells].forEach(x=>x.classList.remove('so-a','so-d')));
    const th=hdrRows(t).map(h=>[...h.cells].find(x=>colOf(x)===c&&(x.colSpan||1)===1)).filter(Boolean).pop();
    if(th)th.classList.add(d==='d'?'so-d':'so-a');
    return d;
  }
  function mark(root){
    (root||document).querySelectorAll('table').forEach(t=>{
      const hs=hdrRows(t);if(!hs.length)return;
      hs.forEach(h=>[...h.cells].forEach(x=>{if((x.colSpan||1)===1&&x.textContent.trim()&&!x.dataset.so)x.dataset.so='1'}));
      const s=S.get(key(t));
      if(s&&!t.dataset.sorted){t.dataset.sorted='1';sort(t,s.c,s.d)}
    })}
  document.addEventListener('click',e=>{
    const th=e.target.closest('th[data-so]');if(!th)return;
    const t=th.closest('table');if(!t)return;
    const c=colOf(th);if(c<0)return;
    const k=key(t),s=S.get(k);
    let d=s&&s.c===c?(s.d==='d'?'a':'d'):null;
    t.dataset.sorted='1';d=sort(t,c,d);S.set(k,{c,d});
  });
  let to;const mo=new MutationObserver(()=>{if(busy)return;clearTimeout(to);to=setTimeout(()=>mark(),80)});
  const go=()=>{mark();mo.observe(document.body,{childList:true,subtree:true})};
  if(document.body)go();else addEventListener('DOMContentLoaded',go);
})();
