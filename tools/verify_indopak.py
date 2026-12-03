#!/usr/bin/env python3
"""Verify pinned original/derived assets and navigation structure. Never edits data."""
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'app/src/main/assets/indopak'
MANIFEST = ROOT / 'tools/indopak-asset-hashes.json'
PIN = '42fbeec5222823b98a0635a6429408d9d35f3f319ba93f0d6f14af57dfef4a64'
COUNTS = [7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6]

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'Duplicate JSON key: '+key)
        result[key] = value
    return result

def load(path):
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)

def verify(base=BASE, manifest=MANIFEST):
    require(hashlib.sha256(manifest.read_bytes()).hexdigest() == PIN, 'Pinned hash manifest changed; independent source review required')
    expected = load(manifest)
    required = {'ayahs.json','font.ttf','index.json','info.json'} | {f'pages/{p}.json' for p in range(1,611)}
    require(set(expected) == required, 'Incorrect manifest coverage')
    for name, digest in expected.items():
        path = base / name
        require(path.is_file(), 'Missing asset: '+name)
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, 'Changed asset: '+name)
    keys = [f'{s}:{a}' for s,c in enumerate(COUNTS,1) for a in range(1,c+1)]
    data = load(base/'ayahs.json')
    require(len(keys)==6236 and set(data)==set(keys), 'Invalid ayah coverage')
    for i,key in enumerate(keys,1):
        row=data[key]; s,a=map(int,key.split(':'))
        require(row['id']==i and row['verse_key']==key and row['surah']==s and row['ayah']==a and isinstance(row['text'],str) and bool(row['text'].strip()), 'Invalid ayah: '+key)
    info=load(base/'info.json'); index=load(base/'index.json')
    require(info['number_of_pages']==610 and info['lines_per_page']==15, 'Invalid page metadata')
    require(set(index['pages'])=={str(p) for p in range(1,611)} and set(index['verses'])==set(keys), 'Invalid navigation coverage')
    word=1; first_pages={}; last=0
    for p in range(1,611):
        page=load(base/f'pages/{p}.json'); nav=index['pages'][str(p)]
        require(page['page']==p and 0<len(page['lines'])<=15, f'Invalid page {p}')
        ranges=[]
        for line,row in sorted(page['lines'].items(),key=lambda kv:int(kv[0])):
            require(1<=int(line)<=15 and row['type'] in ('ayah','basmallah','surah_name'), f'Invalid line {p}:{line}')
            if row['type']!='ayah': continue
            require(row['first_word_id']==word and row['last_word_id']==word+len(row['data'])-1, f'Invalid word sequence {p}:{line}')
            word=row['last_word_id']+1
            start,end=nav['lines'][line]
            require(1<=start<=end<=6236 and start in (last,last+1), f'Invalid verse sequence {p}:{line}')
            last=end; ranges.append(line)
            for j in range(start,end+1): first_pages.setdefault(keys[j-1],p)
        require(bool(ranges) and set(ranges)==set(nav['lines']) and nav['first']==nav['lines'][ranges[0]][0] and nav['last']==last, f'Invalid page index {p}')
    require(word==83669 and last==6236 and first_pages==index['verses'], 'Incomplete word or navigation index')
    require(index['differences']==['27:21','59:13'], 'Source difference list changed')
    print('Verified 614 SHA-256 assets, 114 surahs, 6236 ayahs, 610 pages and navigation coverage.')
    print('WARNING: known source text/layout differences at 27:21 and 59:13 remain unchanged; scholarly review required. Hash verification is not religious-text certification.')

if __name__=='__main__':
    try: verify()
    except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
        sys.exit(f'Indo-Pak verification FAILED: {e}. Restore the exact original assets before building.')
