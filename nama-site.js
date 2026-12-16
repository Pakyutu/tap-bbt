// Nama site gabungan dari file Monitoring Performance (BAGANSARI2DUSUNBAGANJAYA) -> terbaca (Bagan Sari 2 Dusun Bagan Jaya). Dipakai siteperf.html.
const KATA=("air hitam rohil babusalam bagan barat batu bahtera makmur bhakti bhakt bakti jawa kampung harapan nibung ex duri sari dusun jaya lancang kuning siapi api sinembah timur kota balai ivo ivomas mas balam sampurna sempurna bambu dumai bangko langka bangun jadi redjo rejo banjar bantaian bintang ujung boltrem merant meranti bukit selamat caltex pager ager rare cempedak rahu cibaliung estate dmt combat bakar tongkang desa ubi kencana salak stapal suka km telukban teluk bano gang purnama gelor agung jl imam nantara jojol jumrah baru sawa kantor camat kub kubu rimbo melintan kawasan kebun ptpn riau kawpr perkebunan kebunan sei kayangan khayangan kel damai pasir putih paret kph akar belingkar labuah labuhan tangga bar besar besa kecil lingkat lintas manunggal tanjung medan ujung lubuk mahato rantau kami manggala ss tunggal mitra melayu tanah menggala sakti millenium ponsel ponse mukti merah mera mumugoh darusalam nilap paket karya parit aman pasar sedingin sedinginan sukadama pdam pedamaran pekaitan pelabuhan pematang botam ibul sike pendekar bahan pengkolan pinang pks polres polsek pujud pondok kresek poros pt jatim pulau halang putat raja bejamu bai rantokopar kopar rantokopar road thambusai salim scuj scujt sejati sekapas sekeladi sekelad hilir hili sepakat serembang seremban serusa sialang hulu siarang arang simpang batang bena lombok murini pademaran polsus seibala balai simp sungai majo mojo sinabo sinaboy sintong dalam dala putri hijau hija sman smp sp tugu stadion suak temenggung sudirman jl nyamuk pinang rangau segajah sialan tapah sunga manasib lebam leban rokam teladan piyai pesisir pulai bul tj wonorejo utara laut darat panipahan panipaha amp ampaian pemat lancang combat cr from tak kecamatan n3t ex xii ii iii iv").split(/\s+/).filter(Boolean);
const KS=new Set(KATA);
function namaSite(s){
  s=String(s||'').toUpperCase();
  return s.split(/[_\s]+/).map(part=>{
    const t=part.toLowerCase(),n=t.length,B=new Array(n+1).fill(null);B[0]={c:0,w:[]};
    for(let i=0;i<n;i++){if(!B[i])continue;
      const put=(j,c,w)=>{if(!B[j]||c<B[j].c)B[j]={c,w:B[i].w.concat([w])}};
      const m=t.slice(i).match(/^\d+/);if(m){put(i+m[0].length,B[i].c+0.5,m[0]);if(/[a-z]/.test(t[i+m[0].length]||''))put(i+m[0].length+1,B[i].c+0.6,(m[0]+t[i+m[0].length]).toUpperCase())}
      for(let j=i+2;j<=Math.min(n,i+14);j++){const w=t.slice(i,j);if(KS.has(w)&&!(w==='km'&&!/\d/.test(t[j]||''))){put(j,B[i].c+1,w)}}
      if(n-i>=3&&n-i<=12){const w=t.slice(i);if(KATA.some(k=>k.length>w.length&&k.startsWith(w)))put(n,B[i].c+1.3,w)} // kata terakhir terpotong (nama site dibatasi panjang)
      // huruf tak dikenal: biaya tinggi supaya kata kamus diutamakan
      const c=B[i].c+3;if(!B[i+1]||c<B[i+1].c){const w=B[i].w.slice();const last=w[w.length-1];if(last&&last.startsWith('~'))w[w.length-1]=last+t[i];else w.push('~'+t[i]);B[i+1]={c,w}}
    }
    return B[n].w.map(w=>w.replace(/^~/,'')).map(w=>/^\d/.test(w)?w:(['pt','km','dmt','n3t','xii','ii','iii','iv','pks','smp','sman','ptpn','pdam','sp','ss','scuj','scujt','kph','jl','tj','cr'].includes(w)?w.toUpperCase():w[0].toUpperCase()+w.slice(1))).join(' ');
  }).join(' ');
}
if(typeof module!=="undefined")module.exports={namaSite};else window.namaSite=namaSite;
