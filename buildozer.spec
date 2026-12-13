[app]
title = Konum Takipçi
package.name = konum_takip
package.domain = org.takipci
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy,pyjnius,android
orientation = portrait
fullscreen = 0

# Arka plan takibi için kritik izinler
android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,ACCESS_BACKGROUND_LOCATION,FOREGROUND_SERVICE,FOREGROUND_SERVICE_LOCATION,POST_NOTIFICATIONS

# Hedef Android sürümleri
android.api = 33
android.minapi = 26
android.ndk = 25b
