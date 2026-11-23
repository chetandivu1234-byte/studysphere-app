# Build for Android (run on Linux or WSL):
#   pip install buildozer cython
#   buildozer android debug          -> bin/*.apk   (install and test on a phone)
#   buildozer android release        -> bin/*.aab   (needs your signing key, see below)
# Play Store: the app bundle must be signed. Set these before "release":
#   export P4A_RELEASE_KEYSTORE=/path/my.keystore  P4A_RELEASE_KEYSTORE_PASSWD=...
#   export P4A_RELEASE_KEYALIAS=...  P4A_RELEASE_KEYALIAS_PASSWD=...
# Note: Play limits the base app bundle to 200 MB. Assets/Books is large (all
# books are ~3 GB), so ship only the classes you need, or use Play Asset Delivery.

[app]
title = StudySphere
package.name = studysphere
package.domain = org.studysphere
source.dir = .
# No pdf: the books are downloaded on demand (see Assets/library_catalog.json).
# Add pdf back to bundle the PDFs that are in Assets/Books inside the app.
source.include_exts = py,png,jpg,jpeg,json,ini,ttf,pem
source.exclude_dirs = bin,.buildozer,__pycache__,user_data
source.exclude_patterns = p4a_hook.py
# Lets Hindi (long, non-English) file names survive packaging; see p4a_hook.py
p4a.hook = p4a_hook.py
version = 2.6
requirements = python3,kivy==2.3.1,pillow,pyjnius,android,certifi,charset_normalizer==2.1.1
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/Assets/App_Branding/app_icon.png
icon.adaptive_foreground.filename = %(source.dir)s/Assets/App_Branding/adaptive_fg.png
icon.adaptive_background.filename = %(source.dir)s/Assets/App_Branding/adaptive_bg.png
presplash.filename = %(source.dir)s/Assets/App_Branding/splash_bg.png
android.permissions = INTERNET
# Keep app-private reader data out of Android device/cloud backups.
android.allow_backup = false
# The app upgrades legacy web links to HTTPS before loading or downloading.
android.extra_manifest_application_arguments = %(source.dir)s/android_manifest_security.xml
android.api = 36
android.minapi = 24
android.archs = arm64-v8a
android.release_artifact = aab
android.accept_sdk_license = True
# Java helper: limits the in-app browser to the official sites (java_src/)
android.add_src = java_src

[buildozer]
log_level = 2
warn_on_root = 0
