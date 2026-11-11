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
source.include_exts = py,png,jpg,jpeg,json,ini,pdf,ttf
source.exclude_dirs = bin,.buildozer,__pycache__,user_data
version = 1.0
requirements = python3,kivy==2.3.0,pillow,pyjnius,android
p4a.entrypoint = app.py
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/Assets/App_Branding/app_icon.png
presplash.filename = %(source.dir)s/Assets/App_Branding/app_icon.png
android.permissions = INTERNET
android.api = 35
android.minapi = 24
android.archs = arm64-v8a
android.release_artifact = aab
android.accept_sdk_license = True
# Websites shown inside the app (WebView); some CBSE pages/links still use http
android.extra_manifest_application_arguments = %(source.dir)s/android_manifest_extra.xml

[buildozer]
log_level = 2
warn_on_root = 0
