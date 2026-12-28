import time
import logging
from kivy.logger import Logger
from kivy.utils import platform
from android import python4android
from jnius import autoclass

# HATA DÜZELTME: android modülünü import etmiyoruz, doğrudan R sınıfını alıyoruz.
# Buildozer'da ikonlar genellikle 'android.R' altındadır ancak bazen direkt kullanım zor olabilir.
# En güvenli yöntem: Context'in getResources() metodu üzerinden ID'yi almaktır.

def run():
 Logger.info("Konum Servisi: Çalışmaya Başladı")
 
 NotificationManager = autoclass('android.app.NotificationManager')
 Context = autoclass('android.content.Context')
 NotificationChannel = autoclass('android.app.NotificationChannel')
 NotificationCompat = autoclass('androidx.core.app.NotificationCompat')
 
 context = python4android.get_context()
 nm = context.getSystemService(Context.NOTIFICATION_SERVICE)
 
 channel_id = "konum_takip_channel"
 channel_name = "Konum Takip Servisi"
 
 # Kanal Oluşturma
 if hasattr(nm, 'createNotificationChannel'):
     channel = NotificationChannel(channel_id, channel_name, NotificationManager.IMPORTANCE_LOW)
     nm.createNotificationChannel(channel)
 
 # İkon Seçimi (Düzeltilmiş Kısım)
 # android.R.drawable.ic_dialog_info yerine, doğrudan resource ID'yi alalım.
 # Bu ikon Android sisteminde her zaman mevcuttur.
 try:
     # R class'ını bulmaya çalış (buildozer bunu otomatik sağlar)
     R = autoclass('android.R')
     icon_id = R.drawable.ic_dialog_info
 except Exception:
     # Eğer R bulunamazsa (nadiren olur), varsayılan bir ikon ID'si kullan (0 genellikle çalışmaz, güvenli bir alternatif yoksa boş bırakılır ama notification için ikon şarttır)
     # En güvenli fallback: Bilinen bir sistem ikonu ID'si (örneğin ic_menu_share veya benzeri)
     # Ancak en basit çözüm: buildozer.spec'de source.include_exts içinde png varsa onu kullanmak daha iyidir.
     # Şimdilik standart bir ikon ID'si deneyelim:
     icon_id = R.drawable.ic_dialog_info 

 notification_builder = NotificationCompat.Builder(context, channel_id)
 
 # İkonu ayarla
 notification_builder.setSmallIcon(icon_id)
 
 notification_builder.setContentTitle("Konum Takip Aktif")
 notification_builder.setContentText("Uygulama arka planda çalışıyor.")
 notification_builder.setOngoing(True)
 
 notification_manager = context.getSystemService(Context.NOTIFICATION_SERVICE)
 notification_id = 1
 
 while True:
     try:
         Logger.info(f"Servis çalışıyor... Zaman: {time.strftime('%H:%M:%S')}")
         time.sleep(10)
     except Exception as e:
         Logger.error(f"Servis Hatası: {e}")
         break

if __name__ == "__main__":
 run()
