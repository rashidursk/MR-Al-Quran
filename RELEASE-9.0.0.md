# MR Al Quran 9.0.0 — Ultimate Quran Study Edition (release candidate)
Version code 67. Cumulative source overlay on the existing repository. Existing private Quran assets and permanent signing credentials remain in the repository/user environment; they are not included in this ZIP.

## New in this release
- Settings and About provide a read-only Quran file integrity screen. It verifies 614 packaged Indo-Pak files using SHA-256 and a pinned runtime manifest, reports pass/fail counts and up to eight failed filenames, and can be cancelled. Work runs off the UI thread; navigation cancels the scan between files. It does not repair or edit Quran files.
- The build workflow now runs `python tools/release_preflight.py` to verify the original assets, runtime manifest agreement, version/package metadata, selected manifest restrictions and XML syntax before signing. Existing signing key and APK certificate checks are unchanged.
- About and signed APK artifact metadata updated for 9.0.0. No new permissions or dependencies.

## Local checks performed
- Original three source ZIPs regenerated the assets; all 614 hashes, 114 surahs, 6236 ayahs and 610 pages passed the existing verifier.
- Java syntax parsing and 26 XML files passed. The new standalone Java verifier compiled and passed real-file, modified-file, missing-file, modified-manifest and cancellation tests.
- Prior source files retained; signing configuration and original asset manifest unchanged.

## Limitations
No Android SDK/Gradle build or device tests here; this is a release candidate. The original datasets differ at 27:21 and 59:13. No automatic correction made; obtain qualified scholarly review before public release. SHA-256 agreement does not certify religious accuracy. Full Bengali tafsir, word-by-word, asbab and morphology databases are not bundled; previously supplied import interfaces and external source links remain. Imported packs are not publisher-authenticated. RAM/battery improvements have not been measured on a device. No claim of full security certification.

## Build
Back up existing source and app data. Extract over the existing repository, keep original Indo-Pak assets, then run `python tools/release_preflight.py`. Commit and push to main; the existing GitHub Actions workflow signs and verifies the APK. Install only as an update, do not uninstall the working APK. Test reading, audio, themes, notes/bookmarks, downloads, study imports and integrity screen.
