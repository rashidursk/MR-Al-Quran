# MR Al Quran 7.4.0 (53)

Extract over the existing repository without deleting existing assets. No change to app ID, signing secrets, or certificate verification.

- Bengali annotated translation by Abu Bakr Zakaria, sourced from QuranEnc.com (`bengali_zakaria`). This is an annotated translation, not a complete separate classical tafsir or Asbab al-Nuzul collection.
- Uses the published QuranEnc API (https://quranenc.com/en/home/api). Loads and validates all verses of a requested surah, keeps the publisher metadata and version, and stores an atomic local cache. Reads cached chapters offline. Checks for version changes after seven days when a chapter is opened; manual refresh is available. The original translation and footnote strings are displayed separately without rewriting. Source page: https://quranenc.com/en/browse/bengali_zakaria. Terms: https://quranenc.com/en/home/about/conditions. No new religious text bundled.
- Study menu and study library now link to this source. Existing cached-text search/bookmarks cover the previous Al Quran Cloud providers only; this new source is not included in that search yet. Cache manager counts both sources and clears only downloaded study data.
- Landscape reader: one combined zoom/tool row, smaller header, audio transport controls on the same row as status; additional audio settings can be expanded. Portrait restores separate rows. Actual device layout and system insets not yet tested.
- Pinch zoom preference saves at the end of the gesture rather than every update; study cache size and clearing run off the UI thread. No measured battery or memory performance claims.
- Java syntax parsed and the original Indo-Pak 614 asset hashes verified. Original input text/page alignment differences at 27:21 and 59:13 were flagged by the existing preparation tool, unchanged; review before publication. Android compile and live API/device testing not performed here. No standalone Asbab al-Nuzul or word-by-word dataset included.
