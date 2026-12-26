"""Extract text for every page of every archive paper. Uses embedded text when present, OCR (RapidOCR) otherwise.
Writes work/ocr/<paper>.json (list of {page, method, text}) and work/pages/<paper>/p###.png (150 dpi) for figures."""
import fitz,os,json,glob,sys,time
from rapidocr import RapidOCR
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=ROOT+'/papers_raw/archive_2007_2026/'
OUT=ROOT+'/work/'
eng=RapidOCR()
files=sorted(glob.glob(SRC+'*.pdf'))
for f in files:
    name=os.path.basename(f)[:-4]
    jf=OUT+'ocr/'+name+'.json'
    if os.path.exists(jf): continue
    doc=fitz.open(f); res=[]; os.makedirs(OUT+'pages/'+name,exist_ok=True)
    t0=time.time()
    for i,p in enumerate(doc):
        png=OUT+'pages/%s/p%03d.png'%(name,i+1)
        p.get_pixmap(dpi=150).save(png)
        txt=p.get_text().strip()
        if len(txt)>=400: res.append({'page':i+1,'method':'text','text':txt}); continue
        hi=OUT+'pages/%s/_ocr.png'%name
        p.get_pixmap(dpi=200).save(hi)
        r=eng(hi); lines=list(r.txts) if r is not None and r.txts is not None else []
        res.append({'page':i+1,'method':'ocr','text':'\n'.join(lines)})
        print(name,i+1,len(doc),round(time.time()-t0),'s',flush=True)
    if os.path.exists(OUT+'pages/%s/_ocr.png'%name): os.remove(OUT+'pages/%s/_ocr.png'%name)
    json.dump(res,open(jf,'w'),ensure_ascii=False)
    print('DONE',name,len(doc),'pages',round(time.time()-t0),'s',flush=True)
