# MR Al Quran 8.0.0 — release candidate

Version code 57; package com.mrvisiontech.quran. Based on 7.7.0. Apply over the existing repository, not an empty checkout. Existing private Indo-Pak assets must remain present.

## Changes
- Full-surah API cache validation checks chapter number, edition IDs, exact verse count and ordered verse references. Existing invalid entries are replaced only after a successful validated response. AtomicFile protects writes; offline download validates existing entries, skips valid entries and shows progress. Navigation stops new requests, but a request already in flight can finish.
- Audio download rejects empty, oversized (>64 MiB per ayah), text/JSON and known-length incomplete responses. Temporary files are cleaned. Zero-byte legacy audio files are not used for playback. Other legacy MP3 files are not exhaustively verified.
- JSON and MP3 HTTP redirects are rejected; live endpoint compatibility remains to be checked. HTTPS-only manifest, non-exported audio service, narrow FileProvider and signing enforcement are unchanged.
- Stale queued study requests skip work, destroyed-activity audio download notifications are suppressed, repeated pause commands do not republish state, and reader zoom handles nonfinite preferences with accessible control descriptions.
- No preference keys, Quran assets, existing notes/bookmarks or signing secrets are changed. No new permissions or dependencies.

## Checks performed
- JDK Java parser: both Java files passed syntax parsing (not compilation/type checking against Android SDK).
- All resource and manifest XML parsed successfully.
- Original three Indo-Pak ZIPs matched pinned hashes. Generated 6236 verse entries, 610 pages and index; verified all 614 asset hashes against unchanged manifest. Assets are not included in this source overlay.
- Existing original source differences at 27:21 and 59:13 between verse text and page layout remain; qualified Quran reviewer must inspect before distribution. No automatic text corrections made.
- Signing script, certificate checks, Android manifest and package ID unchanged. Workflow APK filename updated only.

## Not verified
Android Gradle compilation, signed APK installation/update, actual API compatibility, RAM/battery benchmarks, device landscape/cutout behavior, audio focus and background playback on device. The service still depends on the activity/process, so playback is not guaranteed after process death. Word meanings, morphology and asbab al-nuzul remain external sources, not embedded databases. No full Bengali tafsir database added. This is a release candidate, not a certified stable build.

## Build
Back up local source changes and app data. Extract over the existing repository; run `python tools/verify_indopak.py` before pushing. Keep the existing signing certificate/secrets and do not uninstall the current APK. Check GitHub Actions output and install signed APK as an update only. Test reader in portrait/landscape, audio, notes, bookmarks, Bengali study download/search, and offline reading before distribution.
