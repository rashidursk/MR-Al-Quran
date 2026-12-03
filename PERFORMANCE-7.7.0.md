# MR Al Quran 7.7.0 (56)
- Pinch layout updates coalesced at approximately 16 ms; unchanged widths and preferences are not repeatedly updated. Pending zoom callbacks are canceled on navigation/destruction.
- Three-page parsed Mushaf cache, cleared on memory pressure. Original assets and hash manifest unchanged. Font fallback cached. Old reader/search references cleared on navigation.
- General JSON API cache parsed once per request; stale queued loads skipped, activity lifecycle guards added, input bounded to 32 MiB, and existing atomic writes retained. No saved notes, bookmark or download deletion added.
- MediaPlayer partial wake lock while playing; pause on audio becoming noisy; release audio focus when paused. Existing activity-owned playback architecture remains, so process death or leaving the activity still stops audio. No claim of guaranteed background playback.
- Reduced landscape mini-player margins and corrected extra controls visibility. About version read from package metadata. Cleartext networking explicitly disabled. Existing backup policy left unchanged.
- No startup benchmarking, RAM/battery measurements, Android SDK build or device testing performed. Java parser check is syntax only. Existing Indo-Pak source discrepancies at 27:21 and 59:13 remain untouched. Existing externally linked study sources remain external.
- Overlay on existing repository; original Indo-Pak assets and permanent signing configuration must remain in place. This archive does not embed those assets or signing keys.
