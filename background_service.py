# service.py
import time
import logging
from kivy.logger import Logger
from kivy.utils import platform
from android import python4android
from android.service import Service
from android import notification
from jnius import autoclass

def run():
    """Arka plan servisinin ana döngüsü."""
    Logger.info("Konum Servisi: Çalışmaya Başladı")
    
    # Android bildirim kanalı oluştur (Android 8+ için zorunlu)
    NotificationManager = autoclass('android.app.NotificationManager')
    Context = autoclass('android.content.Context')
    PendingIntent = autoclass('android.app.PendingIntent')
    NotificationChannel = autoclass('android.app.NotificationChannel')
    NotificationCompat = autoclass('androidx.core.app.NotificationCompat')
    
    context = python4android.get_context()
    nm = context.getSystemService(Context.NOTIFICATION_SERVICE)
    
    channel_id = "konum_takip_channel"
    channel_name = "Konum Takip Servisi"
    
    # Kanal oluşturulmadıysa oluştur
    if hasattr(nm, 'createNotificationChannel'):
        channel = NotificationChannel(channel_id, channel_name, NotificationManager.IMPORTANCE_LOW)
        nm.createNotificationChannel(channel)
    
    # Bildirim oluştur
    notification_builder = NotificationCompat.Builder(context, channel_id)
    notification_builder.setSmallIcon(android.R.drawable.ic_dialog_info)
    notification_builder.setContentTitle("Konum Takip Aktif")
    notification_builder.setContentText("Uygulama arka planda çalışıyor.")
    notification_builder.setOngoing(True)
    
    notification_manager = context.getSystemService(Context.NOTIFICATION_SERVICE)
    
    # Bildirim ID'si sabit olmalı
    notification_id = 1
    
    # Ana döngü
    while True:
        try:
            # Buraya GPS okuma kodu eklenebilir
            # Örnek: gps_data = get_location()
            
            Logger.info(f"Servis çalışıyor... Zaman: {time.strftime('%H:%M:%S')}")
            
            # Her 10 saniyede bir güncelle (Pil tasarrufu için)
            time.sleep(10)
            
        except Exception as e:
            Logger.error(f"Servis Hatası: {e}")
            break

if __name__ == "__main__":
    run()
