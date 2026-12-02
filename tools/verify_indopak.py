from pathlib import Path
import json,hashlib,sys
root=Path(__file__).resolve().parents[1]; base=root/'app/src/main/assets/indopak'
expected=json.loads((root/'tools/indopak-asset-hashes.json').read_text())
for n,h in expected.items():
    p=base/n
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:
        sys.exit(f'Indo-Pak asset missing/changed: {n}. Run python tools/prepare_indopak.py <downloads> before build.')
print(f'Verified {len(expected)} original/derived assets.')
