// Tab dikelompokkan: baris grup (ikon + label, muat 5 kolom) + chip sub-tab. Tombol asli di #tabs tetap dipakai (disembunyikan).
// Pakai: window.TABG={key:'dgp',groups:[[id,'ikon Label',[tab,...]],...],names:{tab:'Nama'}} lalu muat tabgroup.js.
(function(){
  const C=window.TABG,tb=document.getElementById('tabs');if(!C||!tb)return;
  const G=C.groups.map(g=>[g[0],g[1],g[2].slice()]),N=C.names||{},KEY='tabmem_'+(C.key||location.pathname);
  const btn=t=>tb.querySelector(`[data-t="${t}"]`);
  const fix=()=>{[...tb.querySelectorAll('button[data-t]')].forEach(b=>{if(!G.some(g=>g[2].includes(b.dataset.t)))G[G.length-1][2].push(b.dataset.t)})};fix();
  let mem={};try{mem=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
  const css=document.createElement('style');css.textContent=`#tabs{display:none!important}
  .tg{display:grid;grid-template-columns:repeat(${G.length},minmax(0,1fr));gap:2px;margin-top:12px}
  .tg button{border:0;background:none;color:var(--heromu,var(--band-mu,var(--mu)));font:inherit;font-size:11.5px;font-weight:600;padding:7px 2px 8px;border-bottom:3px solid transparent;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:2px;line-height:1.15;transition:color .15s;min-width:0}
  .tg button i{font-style:normal;font-size:19px}.tg button span{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .tg button.on{color:var(--herotx,var(--band-fg,var(--tx)));border-bottom-color:var(--ac)}
  .ts{display:flex;gap:6px;overflow-x:auto;padding:10px 0 4px;scrollbar-width:none}.ts::-webkit-scrollbar{display:none}
  .ts button{flex:none;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.06);color:var(--herotx,var(--band-fg,var(--tx)));font:inherit;font-size:12.5px;padding:6px 12px;border-radius:999px;cursor:pointer;white-space:nowrap}
  .ts button.on{background:var(--herotx,var(--band-fg,var(--tx)));color:var(--hero,var(--band,var(--bg)));border-color:transparent;font-weight:600}
  .ts:empty{display:none}
  .ts{overflow:visible;padding:10px 0 2px}.tcur{flex:1;display:flex;align-items:center;gap:10px;width:100%;border:1px solid rgba(255,255,255,.18)!important;background:rgba(255,255,255,.08)!important;border-radius:14px!important;padding:10px 14px!important;font-size:14.5px!important;font-weight:600;text-align:left}
  .tcur i{font-style:normal;font-size:20px}.tcur b{flex:1;font-weight:600;overflow:hidden;text-overflow:ellipsis}.tcur small{font-size:11.5px;opacity:.75;font-weight:500}.tcur em{font-style:normal;opacity:.7}
  .tsh{position:fixed;inset:0;z-index:99999;background:rgba(0,0,0,.45);display:none;align-items:flex-end;justify-content:center;opacity:0;transition:opacity .18s}
  .tsh.o{display:flex;opacity:1}.tsh>div{width:100%;max-width:560px;max-height:78vh;overflow:auto;background:var(--card,#fff);color:var(--tx,#111);border-radius:22px 22px 0 0;padding:8px 16px calc(18px + env(safe-area-inset-bottom));transform:translateY(24px);transition:transform .2s;box-shadow:0 -8px 30px rgba(0,0,0,.25)}
  .tsh.o>div{transform:none}.tsh .hd{width:42px;height:4px;border-radius:4px;background:currentColor;opacity:.22;margin:4px auto 12px}.tsh h4{margin:0 2px 12px;font-size:15px;font-weight:700}
  .tsh .gr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
  .tsh .gr button{border:1px solid var(--bd,rgba(128,128,128,.25));background:var(--bg,transparent);color:inherit;font:inherit;font-size:12.5px;font-weight:600;border-radius:16px;padding:14px 6px 12px;display:flex;flex-direction:column;align-items:center;gap:6px;cursor:pointer;min-height:84px;line-height:1.2;text-align:center}
  .tsh .gr button i{font-style:normal;font-size:26px}.tsh .gr button span{max-width:100%;overflow-wrap:anywhere}
  .tsh .gr button.on{border-color:var(--ac);box-shadow:0 0 0 2px var(--ac) inset;color:var(--ac)}
  @media(prefers-reduced-motion:reduce){.tsh,.tsh>div{transition:none}}`;document.head.appendChild(css);
  const w=document.createElement('div');w.innerHTML='<nav class="tg" id="tg" aria-label="Menu"></nav><div class="ts" id="ts"></div>';tb.after(...w.children);
  const sh=document.createElement('div');sh.className='tsh';sh.id='tsh';sh.innerHTML='<div role="dialog" aria-modal="true"><div class="hd"></div><h4 id="tsht"></h4><div class="gr" id="tshg"></div></div>';document.body.appendChild(sh);
  const ik=s=>{if((C.icons||{})[s])return [C.icons[s],nm(s)];const t=(btn(s)?btn(s).textContent:'').trim(),m=/^(\S+)\s+(.+)$/.exec(t);return m&&!/^[A-Za-z0-9]/.test(m[1])?[m[1],m[2]]:['📌',t]};
  const nm=s=>N[s]||ik(s)[1],cl=()=>sh.classList.remove('o');
  const cur=()=>{const b=tb.querySelector('button.on');return b?b.dataset.t:G[0][2][0]};
  const grp=t=>G.find(g=>g[2].includes(t))||G[0];
  let busy=false;
  function sync(){if(busy)return;busy=true;fix();G.forEach(g=>g[2]=g[2].filter(btn));const t=cur(),g=grp(t);mem[g[0]]=t;try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}
    document.getElementById('tg').innerHTML=G.filter(x=>x[2].length).map(x=>{const [ic,...lb]=x[1].split(' ');return `<button data-g="${x[0]}" class="${x===g?'on':''}"><i>${ic}</i><span>${lb.join(' ')}</span></button>`}).join('');
    document.getElementById('ts').innerHTML=g[2].length>1?`<button class="tcur" data-open="1" aria-haspopup="dialog"><i>${ik(t)[0]}</i><b>${nm(t)}</b><small>${g[2].length} menu</small><em>▾</em></button>`:'';
    document.getElementById('tsht').textContent=g[1].split(' ').slice(1).join(' ');
    document.getElementById('tshg').innerHTML=g[2].map(x=>`<button data-st="${x}" class="${x===t?'on':''}"><i>${ik(x)[0]}</i><span>${nm(x)}</span></button>`).join('')
    busy=false}
  document.addEventListener('click',e=>{const a=e.target.closest('#tg [data-g]');if(a){const g=G.find(x=>x[0]===a.dataset.g);if(!g)return;const t=g[2].includes(mem[g[0]])?mem[g[0]]:g[2][0];const b=btn(t);if(b)b.click();setTimeout(sync);return}
    if(e.target.closest('#ts [data-open]')){sh.classList.add('o');return}
    if(e.target===sh){cl();return}
    const s=e.target.closest('#tshg [data-st]');if(s){const b=btn(s.dataset.st);if(b)b.click();cl();setTimeout(sync);window.scrollTo({top:0,behavior:'smooth'})}});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')cl()});
  new MutationObserver(()=>sync()).observe(tb,{subtree:true,childList:true,attributes:true,attributeFilter:['class']});
  sync();
})();
