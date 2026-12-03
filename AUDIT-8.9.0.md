# MR Al Quran 8.9.0 — Quran Data & Security Audit

Version code 66. Cumulative source overlay for the existing repository; keep all original assets in the repository. No key or package ID changes. The APK has not been built here.

## Implemented
- Build verifier pins the existing manifest and checks the exact 614 expected asset names, SHA-256 digests, 114 surahs, 6,236 verse references, 610 page references, word sequence, and first-page navigation index. Duplicate JSON keys are rejected by the verifier.
- Both study pack importers check exact allowed ZIP entry names, retain existing CRC and size limits, and reject malformed UTF-8. Word and tafsir fields must be actual strings, and word positions and format values must be integers. Source fields remain mandatory. Atomic replacement and existing data paths are retained.
- Study-source browser launches allow only the existing four HTTPS hosts and reject credentials and nonstandard ports. This does not control subsequent browser navigation.
- The permanent signing workflow is unchanged except artifact version labels. No permissions or dependencies added.

## Tests performed
Original three private source ZIPs regenerated the 614 assets and the verifier passed. Missing asset, modified asset and modified manifest tests correctly failed. Java compiler syntax parsing and 26 XML parses passed. Android compilation, runtime import tests, network behavior, and security penetration testing were not performed.

## Known limitations
Hash and structural agreement do not authenticate the religious content. The original ayah and page datasets have known differences at 27:21 and 59:13. The text, original source hashes and difference list have not been modified. Obtain qualified review before public release. Imported packs are not authenticated publisher-signed data; validation cannot certify their scholarly accuracy. Existing Android JSON parsing does not guarantee duplicate-key rejection for imported packs. No new tafsir, word meanings or asbab database is included. The source overlay deliberately excludes the existing private Quran assets. No new signing credentials included.
