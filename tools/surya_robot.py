#!/usr/bin/env python3
"""Robot SURYA: login otomatis (SURYA_USER / SURYA_PASS dari GitHub Secrets) -> tarik data -> jalankan skrip pengolah -> cek total.
Pakai: python3 tools/surya_robot.py [--kering]   (--kering = tarik & cek saja, tidak menulis file data)
Langkah dijalankan satu per satu; langkah yang gagal/janggal dilewati dan dilaporkan, tidak mengarang data."""
import os,sys,re,json,time,urllib.request,urllib.parse
BASE='https://www.inventorymsp.my.id'
class Gagal(Exception):pass

def S():
    import requests
    s=requests.Session();s.headers['User-Agent']='Mozilla/5.0 (X11; Linux x86_64) robot-surya'
    return s

def login(s):
    u,p=os.environ.get('SURYA_USER'),os.environ.get('SURYA_PASS')
    if not u or not p:raise Gagal('SURYA_USER/SURYA_PASS belum diisi di GitHub Secrets')
    r=s.get(BASE+'/',timeout=30);m=re.search(r'name="_token"\s+value="([^"]+)"',r.text)
    if not m:raise Gagal('halaman login berubah (token tidak ditemukan)')
    r=s.post(BASE+'/logins',data={'_token':m.group(1),'username':u,'password':p},timeout=30,allow_redirects=True)
    t=s.get(BASE+'/surya/dashboard',timeout=30)
    if 'name="password"' in t.text or t.url.rstrip('/')==BASE:raise Gagal('login SURYA gagal (username/password salah atau sesi ditolak)')
    return t.text

def notif(t):
    tok,ch=os.environ.get('TG_TOKEN'),os.environ.get('TG_CHAT')
    print(t)
    if not tok or not ch:return
    try:urllib.request.urlopen(urllib.request.Request(f'https://api.telegram.org/bot{tok}/sendMessage',urllib.parse.urlencode({'chat_id':ch,'text':t[:3500]}).encode()),timeout=20)
    except Exception as e:print('notif gagal',e)

def main(argv):
    kering='--kering' in argv
    s=S()
    try:html=login(s)
    except Gagal as e:notif('🤖 Robot SURYA: '+str(e));return 1
    print('login ok',len(html))
if __name__=='__main__':sys.exit(main(sys.argv))
