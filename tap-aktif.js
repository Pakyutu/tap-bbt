/* TAP yang ditampilkan di aplikasi. BAA/UJT disembunyikan dulu (belum bayar).
   Mau dinyalakan lagi: tambahkan 'BAA' / 'UJT' ke daftar ini. Pilihan Cluster otomatis muncul kalau TAP aktif > 1.
   Data BAA/UJT tidak dihapus, robot & bot tetap jalan seperti biasa. */
window.TAPAKTIF=['BBT','BAA','UJT'];
window.TAPOK=function(k){return k==='ALL'?window.TAPAKTIF.length>1:window.TAPAKTIF.indexOf(k)>=0};
(function(){
  var A=window.TAPAKTIF,F=A[0]||'BBT';
  try{
    var t=localStorage.getItem('tap');if(t&&!window.TAPOK(t))localStorage.setItem('tap',F);
    var u=new URL(location.href),p=u.searchParams.get('tap');
    if(p&&!window.TAPOK(p)){u.searchParams.set('tap',F);history.replaceState(null,'',u.pathname+u.search+u.hash)}
  }catch(e){}
  document.addEventListener('DOMContentLoaded',function(){
    document.querySelectorAll('#ft,#ftap').forEach(function(s){
      if(s.tagName!=='SELECT')return;
      [].slice.call(s.options).forEach(function(o){if(!window.TAPOK(o.value))o.remove()});
      if(s.options.length<2&&s.id==='ft'&&s.closest('.hd'))s.style.display='none';
    });
  });
})();
