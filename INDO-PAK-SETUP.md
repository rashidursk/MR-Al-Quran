# MR Al Quran 2.6.0 — Indo-Pak import

This release adds optional local import of the original Hanafi IndoPak Nastaleeq font and the corresponding ayah-by-ayah Quran script. Neither third-party resource is redistributed in this archive. Obtain the original resources for personal reading from QUL and check the applicable permissions before any redistribution.

1. Download the TTF from https://qul.tarteel.ai/resources/font/242 (Hanafi, with Waqf Lazmi).
2. Download the JSON (not SQLite or word-by-word) from https://qul.tarteel.ai/resources/quran-script/89. Extract it if provided in a ZIP.
3. In the app go to Settings → Indo-Pak Nastaleeq setup. Import both original files and enable Indo-Pak. The importer expects a top-level object keyed by `surah:ayah`, with text strings or objects containing `text`. It checks all 6,236 references, nonempty Arabic content and any provided script type. This does not constitute textual proofreading or font identification.
4. Existing Surah caches (Arabic/translation and metadata), bookmarks, audio and preferences are retained. For fully offline use, download all surahs from the existing offline menu. The imported pair is saved locally. The old reading style remains selectable.

Credit: Ayman Siddiqui and R. Siddiqua for QuranWBW.com and Quran.com, resources hosted by Quranic Universal Library (Tarteel). Original source notice: https://github.com/marwan/indopak-quran-text. Resource-specific licence information is unavailable on QUL. Do not sell, modify or distribute without appropriate permission/credit. The 610-page Qudratullah layout is NOT implemented in this release; existing 604-page metadata is retained. Copy/share use existing Uthmani text for portability. Search still uses the existing cached Uthmani/Bengali text, displaying matching IndoPak verses when enabled.

Android build and on-device Quran rendering have not been tested here. Verify actual imports, diacritics, stop signs, ayah markers and sample verses against the source before relying on the new reading mode.
