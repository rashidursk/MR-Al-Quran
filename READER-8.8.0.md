# MR Al Quran 8.8.0 — Reader refinement

- Landscape uses one zoom/tools row with a popup for the existing reader-specific actions; portrait retains the original actions.
- 44dp reader/audio controls; more compact landscape page padding and collapsed extra audio controls when entering landscape. Long press audio status for full text.
- Pinch gestures must start inside the reading scroll area. Fullscreen restores only previously visible root children, then reapplies responsive visibility; Back exits focus.
- Mushaf fade respects the existing Reduce Motion preference.
- No permission, dependency, package ID, signing or Quran asset manifest changes.
- Source-only update: overlay on existing repository; retain prepared Indo-Pak assets. Android compilation and on-device checks pending. No new study data.
