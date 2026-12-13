import json
import os
from datetime import datetime
from kivy.clock import Clock
from kivy.utils import platform

if platform == "android":
    from jnius import autoclass
    from android.service import Service
    from android import NotificationManager, PendingIntent
    
    Context = autoclass("android.content.Context")
    LocationManager = autoclass("android.location.LocationManager")
    PythonActivity = autoclass("org.kivy.android.PythonActivity")
    NotificationManagerClass = autoclass("android.app.NotificationManager")
    PendingIntentClass = autoclass("android.app.PendingIntent")
    
    class LocationTrackingService(Service):
        def on_start(self):
            # Bildirim oluşturarak servisin aktif olduğunu göster
            self.create_notification()
            # Her 15 saniyede bir konum kaydet
            self._event = Clock.schedule_interval(self.track_location, 15)
            
        def create_notification(self):
            activity = PythonActivity.mActivity
            notification_manager = activity.getSystemService(Context.NOTIFICATION_SERVICE)
            
            # Basit bir bildirim içeriği oluştur
            notification_builder = NotificationManagerClass.NotificationCompat.Builder(activity, "default_channel_id")
            notification_builder.setContentTitle("Konum Takibi Aktif")
            notification_builder.setContentText("Uygulama arka planda çalışıyor...")
            notification_builder.setSmallIcon(0x7f020000) # Varsayılan ikon ID'si
            
            notification = notification_builder.build()
            notification.flags |= Notification.FLAG_ONGOING_EVENT
            notification_manager.notify(1, notification)

        def track_location(self, dt):
            lm = PythonActivity.mActivity.getSystemService(Context.LOCATION_SERVICE)
            loc = lm.getLastKnownLocation(LocationManager.GPS_PROVIDER)
            if loc is None:
                loc = lm.getLastKnownLocation(LocationManager.NETWORK_PROVIDER)
            
            if loc is not None:
                log_data = {
                    "zaman": datetime.now().isoformat(),
                    "lat": loc.getLatitude(),
                    "lng": loc.getLongitude(),
                    "dogruluk_m": loc.getAccuracy(),
                }
                # Dosyaya yazma işlemi
                # Kullanıcı veri dizini
                user_data_dir = PythonActivity.mActivity.getFilesDir().getAbsolutePath()
                log_path = os.path.join(user_data_dir, "konum_kayitlari.jsonl")
                
                with open(log_path, "a", encoding="utf-8") as f:
                    f.write(json.dumps(log_data, ensure_ascii=False) + "\n")

        def on_stop(self):
            if self._event:
                self._event.cancel()
              
