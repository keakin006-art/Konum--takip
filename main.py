import os
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.utils import platform
from kivy.logger import Logger

class KonumTakipApp(App):
 def build(self):
 self.title = "Konum Takipçi"
 root = BoxLayout(orientation="vertical", padding=20, spacing=20)
 
 self.durum_lbl = Label(
 text="Durum: Beklemede\nEkranı kapatıp test edebilirsin.", 
 size_hint_y=None, height=80, color=(1, 1, 1, 1),
 halign="center"
 )
 
 self.btn_baslat = Button(
 text="🟢 Arka Plan Kaydını Başlat", 
 size_hint_y=None, height=80, background_color=(0, 0.8, 0, 1)
 )
 self.btn_durdur = Button(
 text="🔴 Durdur", 
 size_hint_y=None, height=80, background_color=(0.8, 0, 0, 1)
 )
 
 self.btn_baslat.bind(on_press=self._baslat)
 self.btn_durdur.bind(on_press=self._durdur)
 
 root.add_widget(self.durum_lbl)
 root.add_widget(self.btn_baslat)
 root.add_widget(self.btn_durdur)
 
 return root

 def _baslat(self, instance):
 if platform == "android":
 try:
 from jnius import autoclass
 PythonService = autoclass('org.kivy.android.PythonService')
 intent = PythonService.mServiceIntent
 # Servis dosyasının adını doğru şekilde ekliyoruz
 intent.putExtra("android.service.start", "service.py")
 PythonService.startService(intent)
 self.durum_lbl.text = "Durum: Servis Başlatıldı\nEkranı kapatabilirsin."
 Logger.info("Konum Servisi Başlatıldı")
 except Exception as e:
 self.durum_lbl.text = f"Hata: {str(e)}\nBuildozer kontrolü yapın."
 Logger.error(f"Servis Başlatma Hatası: {e}")
 else:
 # Android dışı cihazlar için mesaj
 self.durum_lbl.text = "Bu özellik sadece Android'de çalışır.\nLütfen gerçek cihazda test edin."

 def _durdur(self, instance):
 if platform == "android":
 try:
 from jnius import autoclass
 PythonService = autoclass('org.kivy.android.PythonService')
 intent = PythonService.mServiceIntent
 intent.putExtra("android.service.stop", "service.py")
 PythonService.stopService(intent)
 self.durum_lbl.text = "Durum: Durduruldu"
 Logger.info("Konum Servisi Durduruldu")
 except Exception as e:
 self.durum_lbl.text = f"Durdurma Hatası: {str(e)}"
 Logger.error(f"Servis Durdurma Hatası: {e}")
 else:
 self.durum_lbl.text = "Bu özellik sadece Android'de çalışır."

if __name__ == "__main__":
 KonumTakipApp().run()
