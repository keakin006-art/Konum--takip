import time
import logging
from kivy.logger import Logger
from kivy.utils import platform
from android import python4android
from jnius import autoclass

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
    icon_id = None
    try:
        # R class'ını bulmaya çalış
        R = autoclass('android.R')
        icon_id = R.drawable.ic_dialog_info
    except Exception:
        # Eğer R bulunamazsa, sabit bir ikon ID'si kullan (Android sisteminde mevcuttur)
        # ic_dialog_alert ID'si genellikle 17301652'dir
        icon_id = 17301652 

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
