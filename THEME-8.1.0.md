# MR Al Quran 8.1.0 — Premium Islamic Theme Engine

Source overlay for the existing 8.0.0 repository. Version code 58, package ID unchanged. Existing assets and signing configuration must remain in the repository.

- 32 built-in backgrounds (six existing IDs, 26 new vector/gradient designs), plus a locally imported image. New motifs are original programmatic geometric interpretations, not copies of historical artwork or the example images.
- Two-column gallery, tap a sample or long-press a tile for full-screen preview/favorite; tap the label/tile to select. Favorites filter and random selection.
- Live opacity, size, pattern color, base tint and 0/45/90-degree rotation. Size and rotation apply to vectors, not imported images. Colors are softened against current theme. Selected language: Bengali/English gallery labels; other UI languages use partial existing localization/English fallback.
- Reader may select its own pattern; other customization controls are shared. Reader opacity is capped and existing verse/mushaf panels stay opaque. App/reader settings persist locally. Reset affects background customization only and retains favorites and imported photo.
- Photo picker uses ACTION_OPEN_DOCUMENT; no broad storage permission. Image decoded with bounded dimensions and stored privately as JPEG via AtomicFile. No network or additional dependencies. EXIF orientation is not handled explicitly. Vector drawing avoids full-screen bitmap allocation; device performance has not been benchmarked.
- No in-app Bengali word-by-word dataset in this release: source-specific redistribution rights are not verified. Existing external source remains. Quran content, bookmarks, notes, and signing/asset manifest untouched.

Checks: JDK syntax parser, XML parse, byte comparison against v8.0.0 (only MainActivity, version metadata and output APK filename changed), archive CRC. Not Android SDK compilation, device visual testing or Quran asset revalidation. Before next build, preserve original assets and run tools/verify_indopak.py. Install update without uninstalling. Test gallery, persistence, light/dark, reader and imported image, and all previous study/audio features.
