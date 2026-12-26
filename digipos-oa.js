// Target OA: minimal pcs per produk, diisi pengguna (tersimpan di perangkat). Kosong = aturan bawaan aplikasi.
(function(){
  if(typeof PR==='undefined'||typeof setProd!=='function')return;
  const KEY='oamin',P=[['vr','VF Reg'],['ss','SA Reg'],['vb','VF By.U'],['sb','SA By.U']];
  const D0={vr:PR.VF.ta,vb:PR.VF.tb,ss:PR.SA.ta,sb:PR.SA.tb};
  let M={};try{M=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}
  const v=k=>M[k]>0?M[k]:D0[k];
  function pakai(){PR.VF.ta=v('vr');PR.VF.tb=v('vb');PR.SA.ta=v('ss');PR.SA.tb=v('sb');PR.ALL.ta=v('vr')+v('ss');PR.ALL.tb=v('vb')+v('sb')}
  const sp=setProd;window.setProd=function(p){pakai();return sp.apply(this,arguments)};
  const css=document.createElement('style');css.textContent='#oap{position:fixed;inset:0;z-index:90;background:rgba(0,0,0,.45);display:grid;place-items:center;padding:16px}#oap[hidden]{display:none}#oap .card{width:min(340px,100%);margin:0;max-height:90vh;overflow:auto}#oap label{display:flex;justify-content:space-between;align-items:center;gap:12px;margin:8px 0;font-weight:600}#oap input{width:96px;min-height:40px;font-size:16px;text-align:right;padding:4px 8px}#oap .row{justify-content:flex-end;gap:8px;margin-top:12px}';
  document.head.appendChild(css);
  const box=document.createElement('div');box.id='oap';box.hidden=true;
  box.innerHTML='<div class="card" role="dialog" aria-label="Target OA"><h3>Target OA (minimal pcs)</h3>'+P.map(([k,l])=>`<label>${l}<input type="number" inputmode="numeric" min="1" data-oa="${k}"></label>`).join('')+'<div class="row"><button class="btn" data-x="kosong">Kosongkan</button><button class="btn" data-x="batal">Batal</button><button class="btn" data-x="simpan">Simpan</button></div></div>';
  document.body.appendChild(box);
  const inp=[...box.querySelectorAll('input')];
  const btn=document.createElement('button');btn.type='button';btn.className='ib';btn.id='oabtn';btn.textContent='🎯 Target OA';
  const hx=document.querySelector('.hx');if(!hx)return;hx.insertBefore(btn,hx.querySelector('.sp'));
  btn.onclick=()=>{inp.forEach(i=>i.value=M[i.dataset.oa]||'');box.hidden=false};
  box.onclick=e=>{const x=e.target===box?'batal':e.target.dataset.x;if(!x)return;
    if(x==='kosong'){inp.forEach(i=>i.value='');return}
    if(x==='simpan'){M={};inp.forEach(i=>{const n=Math.floor(+i.value);if(n>0)M[i.dataset.oa]=n});try{localStorage.setItem(KEY,JSON.stringify(M))}catch(e){}draw()}
    box.hidden=true};
  draw();
})();
