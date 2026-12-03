#!/usr/bin/env python3
"""Build an optional local study supplement from permission-cleared JSON; no generated religious text."""
import argparse, json, pathlib, zipfile, os
from prepare_study_pack import COUNTS, load

def build(asbab=None, grammar=None):
    refs={f'{s}:{a}' for s,c in enumerate(COUNTS,1) for a in range(1,c+1)}
    chapters={s:{} for s in range(1,115)}
    count=0
    for kind, data in [('asbab',asbab),('grammar',grammar)]:
        if data is None: continue
        if not isinstance(data,dict) or not set(data)<=refs: raise ValueError('Invalid verse key')
        for ref, rows in data.items():
            if not isinstance(rows,list) or not 1<=len(rows)<=100: raise ValueError('Invalid records: '+ref)
            for r in rows:
                if not isinstance(r,dict) or not {'text','source'}<=set(r)<= {'text','source','label'}: raise ValueError('Invalid record: '+ref)
                for k, val in r.items():
                    if not isinstance(val,str) or not val.strip() or len(val.encode('utf-16-le'))//2>{'text':20000,'source':2000,'label':500}[k]: raise ValueError('Invalid field: '+ref+' '+k)
            s,a=map(int,ref.split(':'));chapters[s].setdefault(str(a),{})[kind]=rows;count+=len(rows)
    if not count: raise ValueError('No records supplied')
    return chapters

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--asbab');p.add_argument('--grammar');p.add_argument('--title',required=True);p.add_argument('--output',required=True);p.add_argument('--permission-confirmed',action='store_true');a=p.parse_args()
    if not a.permission_confirmed:p.error('Confirm permission for intended use')
    if not a.title.strip() or len(a.title.encode('utf-16-le'))//2>500:p.error('Invalid title')
    chapters=build(load(a.asbab) if a.asbab else None,load(a.grammar) if a.grammar else None)
    meta={'format':1,'kind':'mr-study-supplement','title':a.title};out=pathlib.Path(a.output);tmp=out.with_name(out.name+'.part');total=0
    try:
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
            b=json.dumps(meta,ensure_ascii=False).encode();z.writestr('manifest.json',b);total+=len(b)
            for s,ch in chapters.items():
                b=json.dumps(ch,ensure_ascii=False,separators=(',',':')).encode();total+=len(b)
                if len(b)>4*1024*1024 or total>64*1024*1024:raise ValueError('Uncompressed size limit')
                z.writestr(f'{s}.json',b)
        if tmp.stat().st_size>32*1024*1024:raise ValueError('Compressed size limit')
        os.replace(tmp,out)
    finally:
        if tmp.exists():tmp.unlink()
    print('Local study supplement created. Source accuracy and rights must be verified separately.')
if __name__=='__main__':main()
