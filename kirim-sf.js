// Gambar tabel untuk dibagikan sekaligus (1 total + 1 per SF). Dipakai digipos-simple.js & report-action.html.
(function(){
  const f=n=>Math.round(n).toLocaleString('id-ID');
  const esc=v=>String(v).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  async function gambar(judul,ket,th,rows,tot,nama){
    const td=(t,l,b)=>`<td style="border:1px solid #999;padding:5px 9px!important;font-size:14px!important;white-space:nowrap;min-width:0;width:auto;color:#000;font-weight:${b?800:400};background:${b?'#fff3bf':'#fff'};text-align:${l?'left':'right'}">${t}</td>`;
    const tr=(r,b)=>'<tr>'+r.map(x=>td(typeof x==='number'?f(x):esc(x),typeof x!=='number'&&x!=='–',b)).join('')+'</tr>';
    const k=document.createElement('div');k.setAttribute('style','position:absolute;left:-10000px;top:0;background:#fff;color:#000;padding:16px;width:max-content;text-size-adjust:100%;-webkit-text-size-adjust:100%;font:14px system-ui,sans-serif');
    k.innerHTML='<div style="font-weight:800;font-size:18px">'+esc(judul)+'</div><div style="margin:2px 0 10px;color:#444">'+esc(ket)+'</div><table style="border-collapse:collapse;width:auto;color:#000"><tr>'+th.map(t=>'<th style="border:1px solid #999;padding:6px 9px!important;font-size:12px!important;background:#ffd23f;color:#000;white-space:pre;text-align:center;min-width:0;position:static">'+esc(t)+'</th>').join('')+'</tr>'+rows.map(r=>tr(r)).join('')+tr(tot,1)+'</table>';
    document.body.appendChild(k);
    try{const w=Math.ceil(k.scrollWidth);k.style.width=w+'px';
      const cv=await html2canvas(k,{scale:2,backgroundColor:'#fff',logging:false,width:w,windowWidth:Math.max(1200,w+40)});
      const b=await new Promise((ok,no)=>cv.toBlob(x=>x?ok(x):no(new Error('blob')),'image/png'));
      return new File([b],nama+'.png',{type:'image/png'})}
    finally{k.remove()}
  }
  // tombol Bagikan harus ditekan lagi: peramban hanya mengizinkan berbagi langsung sesudah ketukan
  function daftar(files){
    const d=document.createElement('div');d.id='psf';d.setAttribute('style','position:fixed;inset:0;z-index:100000;background:rgba(0,0,0,.88);display:flex;flex-direction:column;gap:10px;padding:12px');
    const urls=files.map(x=>URL.createObjectURL(x)),bisa=!!(navigator.canShare&&navigator.canShare({files}));
    const kel=[];for(let i=0;i<files.length;i+=10)kel.push(files.slice(i,i+10));// Android menolak lebih dari 10 berkas sekali bagi
    const b=(t,a)=>`<button type="button" data-a="${a}" style="flex:1;min-height:48px;border:0;border-radius:12px;font:700 14px system-ui,sans-serif;background:#fff;color:#000">${t}</button>`;
    d.innerHTML='<div style="flex:1;overflow:auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;align-content:start">'+files.map((x,i)=>`<figure style="margin:0;color:#fff;font:600 12px system-ui,sans-serif"><img alt="" src="${urls[i]}" style="width:100%;height:190px;object-fit:contain;object-position:top;background:#fff;border-radius:8px">${esc(x.name.replace(/\.png$/,''))}</figure>`).join('')+'</div><div style="display:flex;flex-wrap:wrap;gap:8px">'+(bisa?kel.map((g,i)=>b(kel.length>1?'📤 Bagikan '+(i*10+1)+'–'+(i*10+g.length):'📤 Bagikan '+files.length+' gambar','s'+i)).join(''):'')+b('⬇️ Unduh semua','u')+b('Tutup','x')+'</div>';
    d.onclick=async e=>{const t=e.target.closest('[data-a]');if(!t)return;
      if(t.dataset.a==='x'){urls.forEach(u=>URL.revokeObjectURL(u));d.remove()}
      else if(t.dataset.a[0]==='s'){try{await navigator.share({files:kel[+t.dataset.a.slice(1)]});t.textContent='✓ '+t.textContent.replace('✓ ','')}catch(x){if(x.name!=='AbortError')t.textContent='Gagal, pakai Unduh semua'}}
      else for(let i=0;i<files.length;i++){const a=document.createElement('a');a.href=urls[i];a.download=files[i].name;document.body.appendChild(a);a.click();a.remove();await new Promise(r=>setTimeout(r,300))}};
    document.body.appendChild(d);
  }
  window.KSF={gambar,daftar};
})();
