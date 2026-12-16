# Site outlet baru (tools/pjp_tambahan.txt, kolom Lat/Lng) = site terdekat di digipos-site.js (SITE.S) dalam radius 500 m. Di luar radius = tidak diisi.
# Pakai: python3 tools/pjp_site.py [radius_m]   (jalankan ulang setelah site_pjp.py supaya tidak tertimpa)
import sys,json,math
def hav(a,b,c,d):
    p=math.pi/180;x=math.sin((c-a)*p/2)**2+math.cos(a*p)*math.cos(c*p)*math.sin((d-b)*p/2)**2;return 12742000*math.asin(math.sqrt(x))
def main(argv):
    R=float(argv[1]) if len(argv)>1 else 500
    p='digipos-site.js';s=open(p).read();i=s.index('const SITE=')+11;SITE,e=json.JSONDecoder().raw_decode(s[i:])
    for l in open(__file__.rsplit('/',1)[0]+'/pjp_tambahan.txt'):
        x=l.strip().split('|')
        if len(x)<10 or l[0]=='#':continue
        d,k=min((hav(float(x[8]),float(x[9]),v[4],v[5]),k) for k,v in SITE['S'].items())
        if d<=R:SITE['SI'][x[0]]=[k,x[5].upper()];print(x[1],'->',k,round(d),'m')
        else:print(x[1],'tidak ada site <=',int(R),'m (terdekat',k,round(d),'m)')
    open(p,'w').write(s[:i]+json.dumps(SITE,ensure_ascii=False,separators=(',',':'))+s[i+e:])
if __name__=='__main__':
    main(sys.argv)
    import siteperf_ol;siteperf_ol.main([])  # peta & outlet per site di halaman Performa Site
