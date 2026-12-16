# sementara: uji ekspor Excel bergaya dengan ExcelJS asli (dipakai workflow uji-excel)
import sys,os,subprocess
def main(argv):
    from playwright.sync_api import sync_playwright
    import openpyxl
    lib=open('node_modules/exceljs/dist/exceljs.min.js','rb').read()
    os.makedirs('tmp-uji',exist_ok=True)
    srv=subprocess.Popen([sys.executable,'-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    import time;time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800},accept_downloads=True)
        pg.route('**/exceljs.min.js',lambda r:r.fulfill(body=lib,content_type='application/javascript'))
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.on('dialog',lambda d:(errs.append('ALERT '+d.message),d.dismiss()))
        for i,(u,t) in enumerate([('penjualan.html','out'),('digipos.html','sf')]):
            pg.goto('http://localhost:8765/'+u+'?tap=BBT');pg.wait_for_timeout(1500)
            if t and 'penjualan' in u:pg.evaluate(f"S.tab='{t}';S.gab=true;render()");pg.wait_for_timeout(900)
            elif t:pg.evaluate(f"st.tab='{t}';draw()");pg.wait_for_timeout(700)
            pg.evaluate("document.getElementById('xall').click()");pg.wait_for_timeout(400)
            with pg.expect_download(timeout=30000) as d:pg.evaluate("document.querySelector('#xsheet .xs-go').click()")
            f=f'tmp-uji/f{i}.xlsx';d.value.save_as(f);print('FILE',f,d.value.suggested_filename,os.path.getsize(f))
            wb=openpyxl.load_workbook(f)
            for ws in wb.worksheets[:3]:
                print('  SHEET',ws.title,ws.max_row,'x',ws.max_column,'beku',ws.freeze_panes,'filter',ws.auto_filter.ref,'A',ws.column_dimensions['A'].width)
                for r in ws.iter_rows(min_row=1,max_row=7):
                    print('   ',[(c.value,c.number_format if c.number_format!='General' else '',c.fill.fgColor.rgb if c.fill and c.fill.fill_type else '') for c in r[:5]])
        print('ERR',errs)
    srv.terminate()
    for f in sorted(os.listdir('tmp-uji')):
        if f.endswith('.xlsx'):subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir','tmp-uji','tmp-uji/'+f],capture_output=True,timeout=180)
    for f in sorted(os.listdir('tmp-uji')):
        if f.endswith('.pdf'):subprocess.run(['pdftoppm','-png','-r','60','-f','1','-l','1','tmp-uji/'+f,'tmp-uji/'+f[:-4]])
    print(sorted(os.listdir('tmp-uji')))
if __name__=='__main__':main(sys.argv)
