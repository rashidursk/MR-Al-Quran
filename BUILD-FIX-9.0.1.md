# MR Al Quran 9.0.1 — Build fix

- Fixed seven javac errors in IslamicBackdrop polygon calls: the phase parameter now accepts double (Math.PI is double). Drawing coordinates remain float; existing motif geometry is unchanged.
- Updated versionCode to 68, versionName and APK artifact labels to 9.0.1; updated release preflight metadata check.
- Kept package ID, signing checks, Quran assets/hash pins, permissions, data and all previous features unchanged.
- Source archive is an overlay: keep the original private Indo-Pak assets in the repository.
- Local test uses the extracted actual motif methods with lightweight graphics test doubles and javac; it is not an Android APK build.
