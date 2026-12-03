# MR Al Quran 7.5.0 (54)
Extract over the current repository; retain existing Indo-Pak assets and signing setup.

- Bengali annotated translation (Abu Bakr Zakaria, QuranEnc.com): download a single chapter, range, or all 114 chapters. Validates existing cached chapters before skipping them, so restarting resumes completed downloads. Displays verified chapter/verse counts and disk usage. Default unmetered-only network option; stop or leave page to stop scheduling new chapters (an already running HTTP request can finish). Sequential requests, one metadata lookup per download session, existing atomic cache format. No background download service.
- Offline search includes cached QuranEnc translations and published footnotes alongside prior providers, with a maximum of 100 visible matches. Search within the individual translation or footnote. Original source text is not modified. Search count is matching cached source entries, not unique ayahs. Existing cached chapter versions are preserved until individually refreshed as before.
- Added normal ACCESS_NETWORK_STATE permission for the unmetered network check. No changes to package ID, signing secrets, verification, notes, or Quran assets. Existing asset alignment warnings 27:21 and 59:13 remain unresolved.
- No new standalone tafsir, word-by-word or Asbab al-Nuzul dataset. QuranEnc source and terms: https://quranenc.com/bn/home/api .
- Java syntax parse and ZIP integrity checked; no Android SDK build, live API test, device test, or measured memory/battery benchmark. Existing assets must remain in repository.
