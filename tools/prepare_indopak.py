#!/usr/bin/env python3
"""Prepare original user-supplied assets for a private Android build. No network."""
import sys, json, zipfile, hashlib, re, bisect
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=Path(sys.argv[1]).expanduser() if len(sys.argv)>1 else Path.home()/'storage/downloads'
OUT=ROOT/'app/src/main/assets/indopak'
COUNTS=[7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6]
# Pins correspond to the three files supplied for this update.
HASHES = {'font.ttf.zip': '2c8e9aa76e957db8e317612373ad2f7dfd89066cbfff7ec97b466ac28e438ecd', 'indopak-nastaleeq.json.zip': '656c0ff674faa4c3be968278b5862d86e91d7b5fd12a832235aad8bf0fc3ca67', 'json.zip': '1486cb8974edcffed5b712fd1e958595f3e588eb0266b477cee5985c585c979d'}
def read_zip(name):
    p=SRC/name
    if hashlib.sha256(p.read_bytes()).hexdigest()!=HASHES[name]:
        raise ValueError(f'{name}: not the exact verified source ZIP')
    return zipfile.ZipFile(p)
def compact(s): return ''.join(s.split())
with read_zip('font.ttf.zip') as f, read_zip('indopak-nastaleeq.json.zip') as a, read_zip('json.zip') as z:
    font=f.read('font.ttf'); raw=a.read('indopak-nastaleeq.json'); data=json.loads(raw)
    keys=[f'{s}:{k}' for s,c in enumerate(COUNTS,1) for k in range(1,c+1)]
    assert len(keys)==6236 and set(data)==set(keys)
    for i,k in enumerate(keys,1):
        row=data[k]; s,n=map(int,k.split(':')); assert row['id']==i and row['verse_key']==k and row['surah']==s and row['ayah']==n and row['text']
    info=json.loads(z.read('info.json')); assert info['number_of_pages']==610 and info['lines_per_page']==15
    pages={}; chunks=[]; line_spans={}; pos=0; word=1
    for p in range(1,611):
        b=z.read(f'{p}.json'); page=json.loads(b); assert page['page']==p; pages[p]=b
        for l in sorted(page['lines'],key=int):
            row=page['lines'][l]; kind=row['type']; assert kind in ('surah_name','basmallah','ayah')
            if kind!='ayah': continue
            assert row['first_word_id']==word and row['last_word_id']==word+len(row['data'])-1
            word=row['last_word_id']+1; t=compact(''.join(row['data'])); line_spans[p,l]=(pos,pos+len(t)); pos+=len(t); chunks.append(t)
    assert word==83669
    passage=''.join(chunks); starts=[]; ends=[]; pos=0; differences=[]
    for key in keys:
        t=compact(data[key]['text']); marker='\uf693' if key=='22:77' else t[-1]
        end=passage.index(marker,pos)+1
        if key=='22:77' and passage[end:end+1]=='۟': end+=1
        starts.append(pos); ends.append(end)
        if t!=passage[pos:end]: differences.append(key)
        pos=end
    assert pos==len(passage) and differences==['27:21','59:13'], differences
    idx={'pages':{},'verses':{},'differences':differences}
    for (p,l),(a,b) in line_spans.items():
        first=bisect.bisect_right(ends,a); last=bisect.bisect_left(starts,b)-1
        assert 0<=first<=last<6236
        page=idx['pages'].setdefault(str(p),{'first':first+1,'last':last+1,'lines':{}})
        page['last']=last+1; page['lines'][l]=[first+1,last+1]
        for j in range(first,last+1): idx['verses'].setdefault(keys[j],p)
    assert len(idx['verses'])==6236 and len(idx['pages'])==610
    OUT.mkdir(parents=True,exist_ok=True); (OUT/'pages').mkdir(exist_ok=True)
    (OUT/'font.ttf').write_bytes(font); (OUT/'ayahs.json').write_bytes(raw)
    (OUT/'info.json').write_bytes(z.read('info.json'))
    for p,b in pages.items(): (OUT/'pages'/f'{p}.json').write_bytes(b)
    (OUT/'index.json').write_text(json.dumps(idx,ensure_ascii=False,separators=(',',':')),encoding='utf8')
    print('Prepared 6236 original ayahs, 610 original pages, font, navigation index.')
    print('Source differences (not altered): 27:21, 59:13. Review before use.')
