# v8.2.0 — Native study pack reader

- Word-by-word and Bengali tafsir screens are native Android views; current online source links and QuranEnc annotated translation remain available.
- The release source does NOT include word-by-word or tafsir text. QUL #94 has no published copyright information at the time of implementation. Obtain permission for your intended use; do not distribute third-party data without appropriate rights.
- After obtaining permission, download JSON (extract it first if zipped) from https://qul.tarteel.ai/resources/translation/94 and https://qul.tarteel.ai/resources/quran-script/56 . Use the word-by-word Uthmani export, not an ayah-only export. The optional tafsir input is an authorized plain-text JSON map keyed by `surah:ayah`; provide its actual title, translator/publisher and source. The tool does not translate or invent commentary.

```sh
python tools/prepare_study_pack.py --words uthmani.json --meanings bengali-wbw.json --permission-confirmed --output MR-Study-Pack.zip
# optional: add --tafsir tafsir.json --tafsir-title 'Actual work and translator' --tafsir-source 'Actual publisher/source and edition'
```

Transfer the resulting ZIP to your phone. Translation & Tafsir > Offline study pack > Import ZIP. Reopen the screen after successful import. The ZIP is stored in app-private storage; keep it out of GitHub and do not publish it without rights. No additional storage permission. A new valid pack replaces the previous pack; invalid imports retain it. Existing bookmarks, notes, mushaf files and preferences are not modified. Each chapter is read separately, and external source links remain available if the pack is missing. Arabic Uthmani word text uses the existing Amiri Quran font; verify rendering and word mapping against the source before relying on it. Validation checks structure and coverage, not scholarly or textual authenticity. The optional tafsir can be partial; missing entries are explicitly labeled. This is not a complete Bengali tafsir database. No Android build/device test was performed here.
