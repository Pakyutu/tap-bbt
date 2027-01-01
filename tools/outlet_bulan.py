# Bantu baca export SURYA (Detail Outlet PV/SA, NGRS TRX): bulan berjalan dan cutoff dibaca dari header "YYYY-MM MoM 1-DD"
# (= bulan lalu periode sama; bulan berjalan = bulan sesudahnya). 10 kolom bulan penuh = 10 bulan sampai bulan lalu.
import re,csv,os,calendar
def num(v):return int(float(v)) if str(v).strip() not in ('','-') else 0
def ym_add(ym,k):
    y,m=int(ym[:4]),int(ym[5:7]);t=y*12+(m-1)+k;return '%04d-%02d'%(t//12,t%12+1)
def info(h):
    """(bulan_lalu, bulan_berjalan, cutoff, kolom_periode_sama) dari header; None bila tidak ada kolom MoM 1-DD"""
    for j,x in enumerate(h):
        m=re.match(r'(\d{4}-\d{2}) MoM 1-0*(\d+)$',x.strip())
        if m:return m[1],ym_add(m[1],1),int(m[2]),j
    return None
def info_penuh(h,nama):
    """Export bulan penuh (cutoff = akhir bulan) tidak punya kolom "MoM 1-DD": bulan & cutoff dari tanggal di nama file."""
    m=re.search(r'(\d{4})-(\d{2})-(\d{2})',os.path.basename(nama))
    if not m:return None
    y,b,d=int(m[1]),int(m[2]),int(m[3])
    if d!=calendar.monthrange(y,b)[1]:return None
    cur='%04d-%02d'%(y,b);prev=ym_add(cur,-1)
    if cur not in h or prev not in h:return None
    return prev,cur,d,h.index(prev)  # periode sama = bulan lalu penuh
def load(f,idc='ID Outlet'):
    """c, bulan_berjalan, bulan_awal(10 bulan), header, {id:(m10,periode_sama,berjalan,baris)}"""
    R=list(csv.reader(open(f,encoding='utf-8-sig')));h=R[0]
    k=info(h) or info_penuh(h,f)
    if k is None:raise SystemExit('⛔ header "YYYY-MM MoM 1-DD" tidak ada di '+f+' | kolom: '+','.join(h))
    prev,cur,c,kj=k;ms=[ym_add(prev,i-9) for i in range(10)]
    try:mo=[h.index(m) for m in ms];cj=h.index(cur)
    except ValueError as e:raise SystemExit(f'⛔ kolom bulan tidak lengkap di {f}: {e}')
    ix=h.index(idc);tp=h.index('TAP') if 'TAP' in h else None;M={};dup=set()
    for r in R[1:]:
        if len(r)<=max(cj,kj) or not r[ix].strip():continue
        i=r[ix].strip();inf=tp is not None and r[tp].strip()=='INFILTRASI ROHIL'
        # NGRS per RS: outlet yang sama bisa punya baris TAP asal + baris "INFILTRASI ROHIL" (angka kecil); pakai baris TAP asal, urutan baris di file tidak boleh menentukan
        if i in M:
            dup.add(i)
            if inf:continue
        M[i]=([num(r[j]) for j in mo],num(r[kj]),num(r[cj]),r,i in dup)
    for i in dup:M[i]=M[i][:4]+(True,)
    return c,cur,ms[0],h,M
