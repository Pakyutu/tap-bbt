// Pembuat file Excel bergaya (ExcelJS) untuk tombol "⬇ Excel" (nav.js). Fungsi murni: bisa diuji di Node (tests/excel.test.mjs).
// doc = {judul, sub:[baris keterangan], lembar:[{nama, judul, blok:[{jenis:'kpi'|'tabel'|'daftar', judul, rows:[[..]], head:n, tot:[idx]}]}]}
(function(root){
  const HIJAU='FF0F8A52',MERAH='FFC8102E',GELAP='FF1F2433',ABU='FF6B7280',GARIS='FFE5E7EB',ZEBRA='FFF7F8FA',TOT='FFFDECEF',PUTIH='FFFFFFFF';
  const angka=t=>{ // "1.234" / "-5%" / "12,5" (format Indonesia) -> {v,z}; ID/no HP panjang tetap teks
    if(typeof t==='number')return {v:t,z:Number.isInteger(t)?'#,##0':'#,##0.0#'};
    const s=String(t==null?'':t).replace(/\s/g,'');
    if(!s||s.length>15||/^0\d/.test(s)||/^\d{9,}$/.test(s))return null;
    const m=s.match(/^([+\-−]?)(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d+))?(%?)$/);
    if(!m)return null;
    const sg=m[1]==='-'||m[1]==='−'?-1:1,v=Number(m[2].replace(/\./g,'')+(m[3]?'.'+m[3]:''))*sg;
    if(!isFinite(v))return null;
    return m[4]?{v:v/100,z:m[3]?'0.0%':'0%',plus:m[1]==='+'}:{v,z:m[3]?'#,##0.0#':'#,##0',plus:m[1]==='+'};
  };
  const garis=c=>({top:{style:'thin',color:{argb:c}},bottom:{style:'thin',color:{argb:c}},left:{style:'thin',color:{argb:c}},right:{style:'thin',color:{argb:c}}});
  const isi=c=>({type:'pattern',pattern:'solid',fgColor:{argb:c}});
  const FONT='Calibri';
  async function buat(ExcelJS,doc){
    const wb=new ExcelJS.Workbook();wb.creator='Cluster Rohil';wb.created=new Date();
    const L=doc.lembar.filter(l=>l.blok.some(b=>b.rows&&b.rows.length));
    // sampul (lebih dari 1 lembar): judul, keterangan, daftar isi bertautan
    if(L.length>1){
      const ws=wb.addWorksheet('Ringkasan',{views:[{showGridLines:false}],properties:{tabColor:{argb:MERAH}}});
      ws.columns=[{width:4},{width:46},{width:16}];
      ws.mergeCells('B2:C2');const t=ws.getCell('B2');t.value=doc.judul;t.font={name:FONT,size:18,bold:true,color:{argb:PUTIH}};t.fill=isi(MERAH);t.alignment={vertical:'middle',indent:1};ws.getRow(2).height=34;
      let r=3;(doc.sub||[]).forEach(s=>{ws.mergeCells(`B${r}:C${r}`);const c=ws.getCell(`B${r}`);c.value=s;c.font={name:FONT,size:10,color:{argb:ABU}};c.alignment={indent:1};r++});
      r++;const h=ws.getRow(r);h.getCell(2).value='Isi file';h.getCell(3).value='Baris data';[2,3].forEach(i=>{const c=h.getCell(i);c.font={name:FONT,bold:true,color:{argb:PUTIH}};c.fill=isi(GELAP);c.border=garis(GELAP);c.alignment={vertical:'middle',indent:1}});h.height=22;r++;
      L.forEach((l,i)=>{const x=ws.getRow(r);const n=l.blok.reduce((s,b)=>s+Math.max(0,(b.rows||[]).length-(b.head||0)),0);
        x.getCell(2).value={text:(i+1)+'. '+(l.judul||l.nama),hyperlink:`#'${l.nama.replace(/'/g,"''")}'!A1`};x.getCell(2).font={name:FONT,color:{argb:'FF1D4ED8'},underline:true};
        x.getCell(3).value=n;x.getCell(3).numFmt='#,##0';x.getCell(3).font={name:FONT};[2,3].forEach(k=>{x.getCell(k).border=garis(GARIS);x.getCell(k).alignment={indent:1};if(i%2)x.getCell(k).fill=isi(ZEBRA)});r++});
    }
    for(const l of L){
      const nk=Math.max(4,...l.blok.map(b=>Math.max(0,...(b.rows||[]).map(r=>r.length))));
      const ws=wb.addWorksheet(l.nama,{views:[{showGridLines:false}],pageSetup:{orientation:'landscape',fitToPage:true,fitToWidth:1,fitToHeight:0,paperSize:9}});
      const lebar=new Array(nk).fill(8);
      const ukur=(i,v,cap)=>{const s=v==null?'':(typeof v==='number'?v.toLocaleString('id-ID'):String(v));lebar[i]=Math.min(cap||(i===0?45:28),Math.max(lebar[i],s.length+(i===0?4:2)))};
      // judul + keterangan
      ws.mergeCells(1,1,1,nk);const t=ws.getCell(1,1);t.value=l.judul||l.nama;t.font={name:FONT,size:16,bold:true,color:{argb:PUTIH}};t.fill=isi(MERAH);t.alignment={vertical:'middle',indent:1};ws.getRow(1).height=30;
      let r=2;{const sj=(doc.sub||[]).filter(Boolean).join('  ·  ');if(sj){ws.mergeCells(r,1,r,nk);const c=ws.getCell(r,1);c.value=sj;c.font={name:FONT,size:10,italic:true,color:{argb:ABU}};c.alignment={indent:1};r++}}
      r++;
      let beku=0,kunciK=0,saring=null,ntab=l.blok.filter(b=>b.jenis==='tabel'&&(b.head||0)>0).length;
      for(const b of l.blok){
        if(!b.rows||!b.rows.length)continue;
        if(b.judul&&b.judul!==l.judul){ws.mergeCells(r,1,r,nk);const c=ws.getCell(r,1);c.value=b.judul;c.font={name:FONT,size:12,bold:true,color:{argb:MERAH}};c.border={bottom:{style:'medium',color:{argb:MERAH}}};r++}
        if(b.jenis==='kpi'){ // kartu angka: label | nilai | keterangan
          b.rows.forEach((x,i)=>{const row=ws.getRow(r);const a=angka(x[1]);
            const c1=row.getCell(1),c2=row.getCell(2),c3=row.getCell(3);
            c1.value=x[0];c1.font={name:FONT,color:{argb:ABU}};c2.value=a?a.v:x[1];if(a)c2.numFmt=a.z;c2.font={name:FONT,size:13,bold:true,color:{argb:GELAP}};c2.alignment={horizontal:'right'};
            c3.value=x[2]||'';c3.font={name:FONT,size:10,color:{argb:ABU}};
            if(nk>3)ws.mergeCells(r,3,r,nk);
            for(let k=1;k<=3;k++){const c=row.getCell(k);c.fill=isi(i%2?PUTIH:ZEBRA);c.border={bottom:{style:'thin',color:{argb:GARIS}}}}
            ukur(0,x[0]);lebar[1]=Math.max(lebar[1],Math.ceil(String(x[1]||'').length*1.5)+4);ukur(2,x[2],nk>3?28:60);if(nk>3)lebar[2]=Math.max(lebar[2],Math.min(60,String(x[2]||'').length+2)-(nk-3)*8);c2.alignment={horizontal:'right',indent:1};row.height=20;r++});
          r++;continue;
        }
        const head=b.jenis==='tabel'?(b.head||0):0,tot=new Set(b.tot||[]);
        if(head&&b.rows[head-1]&&/^id\b/i.test(String(b.rows[head-1][0]||''))&&/outlet|nama|site/i.test(String(b.rows[head-1][1]||'')))b.rows=b.rows.map(x=>{const y=x.slice();[y[0],y[1]]=[y[1],y[0]];return y}); // nama di kolom pertama (yang dikunci), ID di sebelahnya
        const r0=r;
        b.rows.forEach((x,i)=>{
          const row=ws.getRow(r),hd=i<head,tt=!hd&&(tot.has(i)||/^total\b/i.test(String(x[0]||''))),zb=!hd&&!tt&&(i-head)%2===1;
          for(let k=0;k<nk;k++){
            const c=row.getCell(k+1),v=x[k];
            if(hd){{const L=String(v||'').length;lebar[k]=Math.max(lebar[k],Math.min(k?26:45,(L>20?Math.ceil(L/2):L)+5))} /* +5: ruang tombol filter, judul tidak tertutup */c.value=v==null?'':v;c.font={name:FONT,bold:true,color:{argb:PUTIH}};c.fill=isi(GELAP);c.border=garis('FF3A4152');c.alignment={horizontal:k?'center':'left',vertical:'center',wrapText:String(v||'').length>(lebar[k]-5),indent:0,shrinkToFit:false};continue}
            const a=(v!==''&&v!=null&&k>0)||typeof v==='number'?angka(v):null;
            c.value=a?a.v:(v==null?'':v);if(a)c.numFmt=a.z;
            const neg=a&&a.v<0;
            c.font={name:FONT,bold:tt||(k===0&&b.jenis!=='daftar'),color:{argb:neg?MERAH:a&&a.plus&&a.v>0?HIJAU:GELAP}};
            c.alignment={horizontal:a?'right':'left',vertical:'middle',indent:a?0:1,wrapText:!a&&String(v||'').length>40};
            c.fill=isi(tt?TOT:zb?ZEBRA:PUTIH);
            c.border=tt?{top:{style:'medium',color:{argb:MERAH}},bottom:{style:'thin',color:{argb:GARIS}}}:{bottom:{style:'thin',color:{argb:GARIS}}};
            if(i>=head)ukur(k,a?a.v:v);
          }
          row.height=hd?34:18;r++;
        });
        if(head&&ntab===1&&!beku){beku=r0+head-1;{const h=(b.rows[head-1]||[]).slice(0,3).map(x=>String(x||''));const j=h.findIndex(x=>/outlet|nama|petugas|sales|^sf\b|kecamatan|site|teritor/i.test(x)&&!/^id\b/i.test(x));kunciK=j>=0?j+1:0}if(head===1&&b.rows.length>3)saring={from:{row:r0,column:1},to:{row:r-1,column:Math.max(...b.rows.map(x=>x.length))}}}
        r++;
      }
      ws.columns=lebar.map(w=>({width:w+1}));
      if(beku)ws.views=[{state:'frozen',ySplit:beku,xSplit:kunciK,showGridLines:false}]; // kunci kolom hanya sampai kolom nama (bukan kolom ID yang sempit)
      if(saring)ws.autoFilter=saring;
      ws.headerFooter={oddFooter:'&L&8'+(doc.judul||'').replace(/&/g,'&&')+'&R&8Hal &P / &N'};
    }
    return wb.xlsx.writeBuffer();
  }
  const api={buat,angka};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.XLGaya=api;
})(typeof window!=='undefined'?window:globalThis);
