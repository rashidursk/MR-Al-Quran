#!/usr/bin/env python3
"""Prepare local study ZIP from permission-cleared QUL exports; no downloads."""
import argparse, json, pathlib, re, zipfile, os
COUNTS=[7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6]
def load(p):
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('Duplicate key: '+k)
            d[k]=v
        return d
    return json.loads(pathlib.Path(p).read_text(encoding='utf-8-sig'),object_pairs_hook=unique)
def build(words, meanings, tafsir=None):
    refs={f'{s}:{a}' for s,c in enumerate(COUNTS,1) for a in range(1,c+1)}
    if set(words)!=refs: raise ValueError('Arabic word script must contain exactly 6236 verse keys')
    if tafsir is not None:
        if not isinstance(tafsir,dict) or not set(tafsir)<=refs: raise ValueError('Invalid tafsir reference')
        if any(not isinstance(t,str) or not t.strip() or len(t)>100000 for t in tafsir.values()): raise ValueError('Invalid tafsir text')
    used=set(); chapters={}
    for s,c in enumerate(COUNTS,1):
        chapter={}
        for a in range(1,c+1):
            ref=f'{s}:{a}'; verse=words[ref]; rows=[]
            if verse.get('verse_key')!=ref or verse.get('script_type')!='text_uthmani': raise ValueError('Wrong script/ref: '+ref)
            for pos,w in enumerate(verse['words'],1):
                loc=f'{ref}:{pos}'; ar=w['text']
                if w['location']!=loc or w['position']!=pos or not isinstance(ar,str) or not ar.strip(): raise ValueError('Invalid word: '+loc)
                if loc not in meanings:
                    if pos==len(verse['words']) and (w.get('char_type_name')=='end' or re.fullmatch(r'[\s\d\u06dd\u06de\u06e9]+',ar)): continue
                    raise ValueError('Missing meaning: '+loc)
                bn=meanings[loc]
                if not isinstance(bn,str) or not bn.strip() or len(bn)>2000 or len(ar)>500: raise ValueError('Invalid word text: '+loc)
                rows.append({'p':pos,'ar':ar,'bn':bn});used.add(loc)
            if not rows or len(rows)>400: raise ValueError('Invalid word count: '+ref)
            chapter[str(a)]={'words':rows}
            if tafsir is not None and ref in tafsir: chapter[str(a)]['tafsir']=tafsir[ref]
        chapters[s]=chapter
    if set(meanings)!=used: raise ValueError('Unmatched translation keys; use matching exports')
    return chapters

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--words',required=True);p.add_argument('--meanings',required=True);p.add_argument('--tafsir');p.add_argument('--tafsir-title');p.add_argument('--tafsir-source');p.add_argument('--output',required=True);p.add_argument('--permission-confirmed',action='store_true');args=p.parse_args()
    if not args.permission_confirmed: p.error('Confirm that you are permitted to use the source data locally.')
    if args.tafsir and (not args.tafsir_title or not args.tafsir_source): p.error('Tafsir title and source required')
    chapters=build(load(args.words),load(args.meanings),load(args.tafsir) if args.tafsir else None)
    meta={'format':1,'word_source':'QUL / Tarteel: Bengali WBW #94; Uthmani #56','tafsir_title':args.tafsir_title or '', 'tafsir_source':args.tafsir_source or ''}
    out=pathlib.Path(args.output);tmp=out.with_name(out.name+'.part')
    try:
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
            z.writestr('manifest.json',json.dumps(meta,ensure_ascii=False))
            for s,chapter in chapters.items():
                payload=json.dumps(chapter,ensure_ascii=False,separators=(',',':')).encode()
                if len(payload)>8*1024*1024: raise ValueError('Chapter too large: '+str(s))
                z.writestr(f'{s}.json',payload)
        if tmp.stat().st_size>64*1024*1024: raise ValueError('Pack too large')
        os.replace(tmp,out)
    finally:
        if tmp.exists(): tmp.unlink()
    print('Created local pack: 114 surahs, 6236 verses; keep out of public repositories.')
if __name__=='__main__': main()
