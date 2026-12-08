# CITY CHAOS Android Lite starter

This is an early top-down 2D driving prototype for Android, intended as a lightweight first APK for a 4GB RAM phone. It is not the full 3D PC game.

## Build using GitHub Actions
1. Create a GitHub repository.
2. Upload `main.py`, `buildozer.spec`, and `.github/workflows/build.yml`, preserving the `.github/workflows` folders.
3. Open the repository's **Actions** tab.
4. Select **Build CITY CHAOS Android APK** and press **Run workflow**.
5. When the run succeeds, open it and download the `city-chaos-android-apk` artifact.
6. Extract that ZIP on your phone and install the APK. Android may ask you to allow installs from your browser or file manager.

The cloud build can fail if Buildozer or Android SDK dependencies change. If it fails, share the error log, not your password or access token.
