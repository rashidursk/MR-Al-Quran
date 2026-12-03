# v8.7.0 — Advanced performance optimization

- One dedicated cancellable search worker for verse and study searches. New searches and screen navigation cancel stale work. File/download executor stays separate.
- Surah filter debounced by 120 ms. Search normalization regexes compiled once.
- Offline study search renders 20 results initially, then 20 per tap (existing cap of 100 retained).
- Mushaf line ink geometry cached (128 entries, no bitmap retention); uses original Arabic shaping and exact alpha scan on a miss. Cache clears when Indo-Pak font/data reload or memory pressure occurs.
- Memory callbacks drop reloadable font/page/geometry/custom background references. No user files deleted.
- Correct signed APK artifact label to 8.7.0; signer verification untouched.

No new dependencies, permissions or Quran text. Existing private Indo-Pak assets must remain in repository. Android build and device performance testing required; no measured RAM, battery or speed claims.
