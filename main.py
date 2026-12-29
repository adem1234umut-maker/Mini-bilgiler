import os
import sqlite3
import hashlib
import secrets
import random
import ast
import operator
import shutil
import uuid
from pathlib import Path
from datetime import date
from datetime import datetime

from kivy.app import App
from kivy.clock import Clock
from kivy.animation import Animation
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.utils import platform
from kivy.uix.screenmanager import ScreenManager
from kivy.uix.screenmanager import Screen
from kivy.uix.screenmanager import FadeTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.uix.widget import Widget
from kivy.graphics import Color
from kivy.graphics import RoundedRectangle
from kivy.graphics import Rectangle
from kivy.graphics import Line
from kivy.graphics import StencilPush
from kivy.graphics import StencilUse
from kivy.graphics import StencilUnUse
from kivy.graphics import StencilPop
from kivy.graphics import Ellipse
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.slider import Slider
from kivy.uix.image import Image

ARKA = (13 / 255, 12 / 255, 24 / 255, 1)

PANEL = (25 / 255, 21 / 255, 42 / 255, 1)

KART = (34 / 255, 29 / 255, 55 / 255, 1)

KART_ACIK = (49 / 255, 40 / 255, 76 / 255, 1)

MOR = (166 / 255, 112 / 255, 255 / 255, 1)

TURKUAZ = (91 / 255, 230 / 255, 207 / 255, 1)

BEYAZ = (250 / 255, 247 / 255, 1, 1)

SOLUK = (190 / 255, 181 / 255, 211 / 255, 1)

KIRMIZI = (246 / 255, 104 / 255, 132 / 255, 1)
# Yerel deneme sürümünde ilk oluşturulan hesap otomatik Admin olur.
# Var olan veritabanında yönetici yoksa yeni hesapta bu kodla yönetici yetkisi alınabilir.

ADMIN_KURULUM_KODU = 'mini admin'

YESIL = (91 / 255, 230 / 255, 170 / 255, 1)

SEVIYELER = [
    ('Yeni Kaşif', 0),
    ('Bilgi Araştırıcısı', 30),
    ('Bilgi Avcısı', 100),
    ('Bilgi Arşivcisi', 150),
    ('Mini-Bilgiler Ustası', 1000),
    ('XP Yöneticisi', 3000),
]

PAKETLER = [
    ('Premium', 10, 'Uygulama arka plan rengini değiştirme.'),
    ('Pro', 50, 'Premium özellikleri ve profil fotoğrafına çerçeve çizme/ekleme.'),
    ('Duo', 100, 'Premium ve Pro özellikleri, fotoğrafın seçilen bölümünü öne çıkarma.'),
]

SORULAR = [
    ('Güneş Sistemi’ndeki en büyük gezegen hangisidir?', ['Mars', 'Jüpiter', 'Venüs'], 1),
    ('Bir yılda kaç ay vardır?', ['10', '12', '14'], 1),
    ('Suyun kimyasal formülü hangisidir?', ['H2O', 'CO2', 'O2'], 0),
    ('En küçük asal sayı hangisidir?', ['1', '2', '3'], 1),
    ('Bitkiler fotosentez için hangi gazı kullanır?', ['Oksijen', 'Azot', 'Karbondioksit'], 2),
    ('Dünya’nın doğal uydusu hangisidir?', ['Ay', 'Mars', 'Güneş'], 0),
    ('Üçgenin iç açıları toplamı kaç derecedir?', ['90', '180', '360'], 1),
    ('Dünya’nın Güneş etrafındaki turu yaklaşık ne kadar sürer?', ['24 saat', '365 gün', '30 gün'], 1),
    ('Işığın boşluktaki hızı yaklaşık kaç km/s’dir?', ['300.000', '30.000', '3.000'], 0),
    ('Kanı pompalayan organ hangisidir?', ['Akciğer', 'Kalp', 'Mide'], 1),
    ('Türkiye’nin başkenti neresidir?', ['İstanbul', 'İzmir', 'Ankara'], 2),
    ('En büyük okyanus hangisidir?', ['Pasifik', 'Atlas', 'Hint'], 0),
    ('Arıların çiçeklerden topladığı tatlı sıvı nedir?', ['Nektar', 'Tuz', 'Reçine'], 0),
    ('Kızıl Gezegen hangisidir?', ['Venüs', 'Mars', 'Satürn'], 1),
    ('Bir kilometre kaç metredir?', ['100', '1.000', '10.000'], 1),
    ('Katı hâlden sıvı hâle geçiş nedir?', ['Donma', 'Yoğuşma', 'Erime'], 2),
    ('En büyük kara hayvanı hangisidir?', ['Afrika fili', 'Zürafa', 'Gergedan'], 0),
    ('Hangi sayı çifttir?', ['7', '11', '18'], 2),
    ('Kâğıdın ilk geliştirildiği ülke hangisidir?', ['Çin', 'Mısır', 'İtalya'], 0),
    ('Ses boşlukta yayılır mı?', ['Evet', 'Hayır', 'Yalnız geceleri'], 1),
    ('Dünya’nın en dış katmanı nedir?', ['Çekirdek', 'Manto', 'Yer kabuğu'], 2),
    ('Bir düzinede kaç tane vardır?', ['10', '12', '20'], 1),
    ('Hangi hayvan memelidir?', ['Penguen', 'Yunus', 'Timsah'], 1),
    ('Güneş bir yıldız mıdır?', ['Evet', 'Hayır', 'Yalnız yazın'], 0),
    ('Bitki kökleri temel olarak ne işe yarar?', ['Su ve mineral almak', 'Tohum üretmek', 'Işık yaymak'], 0),
]

BILGILER = {
    'Tek': '1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29',
    'Çift': '2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30',
    'Büyük harfler': 'A, B, C, Ç, D, E, F, G, Ğ, H, I, İ, J, K, L, M, N, O, Ö, P, R, S, Ş, T, U, Ü, V, Y, Z',
    'Küçük harfler': 'a, b, c, ç, d, e, f, g, ğ, h, ı, i, j, k, l, m, n, o, ö, p, r, s, ş, t, u, ü, v, y, z',
    'Toplama': 'Sayıları bir araya getirerek toplamı bulma işlemidir.',
    'Çıkarma': 'Bir sayıdan başka bir sayıyı eksiltme işlemidir.',
    'Çarpma': 'Tekrarlı toplamanın kısa yoludur.',
    'Bölme': 'Bir bütünü eşit parçalara ayırma işlemidir.',
    'Mevsimler': 'İlkbahar, Yaz, Sonbahar, Kış',
    'Gezegenler': 'Merkür, Venüs, Dünya, Mars, Jüpiter, Satürn, Uranüs, Neptün. Plüton cüce gezegendir.',
    'Aylar': 'Ocak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim, Kasım, Aralık',
    'Haftanın günleri': 'Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi, Pazar',
    'Asal sayılar': '2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97',
}









def db_path():
    app = App.get_running_app()
    root = Path(app.user_data_dir) if app else Path(__file__).resolve().parent
    root.mkdir(parents=True, exist_ok=True)
    return str(root / 'mini_bilgiler.db')









def dbopen():
    return sqlite3.connect(db_path())









def hash_pw(p, s):
    return hashlib.pbkdf2_hmac('sha256', p.encode(), bytes.fromhex(s), 300000).hex()









def level_for(x):
    r = SEVIYELER[0][0]
    for n, v in SEVIYELER:
        if x >= v:
            r = n
    return r









def init_db():
    with dbopen() as d:
        d.executescript("CREATE TABLE IF NOT EXISTS kullanicilar(kullanici_adi TEXT PRIMARY KEY,tuz TEXT NOT NULL,sifre_ozeti TEXT NOT NULL,fotograf TEXT,xp INTEGER DEFAULT 0,seviye TEXT DEFAULT 'Yeni Kaşif',rol TEXT DEFAULT 'Kullanıcı',bot INTEGER DEFAULT 0);\n        CREATE TABLE IF NOT EXISTS gruplar(id INTEGER PRIMARY KEY AUTOINCREMENT,ad TEXT UNIQUE NOT NULL,simge TEXT,olusturan TEXT,olusturan_rol TEXT);\n        CREATE TABLE IF NOT EXISTS mesajlar(id INTEGER PRIMARY KEY AUTOINCREMENT,grup_id INTEGER NOT NULL,kullanici_adi TEXT NOT NULL,mesaj TEXT NOT NULL,tarih TEXT DEFAULT CURRENT_TIMESTAMP);\n        CREATE TABLE IF NOT EXISTS ayarlar(kullanici_adi TEXT PRIMARY KEY,arka_plan TEXT);\n        CREATE TABLE IF NOT EXISTS rozetler(id INTEGER PRIMARY KEY AUTOINCREMENT,kullanici_adi TEXT NOT NULL,rozet_kodu TEXT NOT NULL,rozet_adi TEXT NOT NULL,tarih TEXT DEFAULT CURRENT_TIMESTAMP,UNIQUE(kullanici_adi,rozet_kodu));\n        CREATE TABLE IF NOT EXISTS yarismalar_sonuclari(id INTEGER PRIMARY KEY AUTOINCREMENT,kullanici_adi TEXT NOT NULL,dogru INTEGER NOT NULL,toplam INTEGER NOT NULL,tarih TEXT DEFAULT CURRENT_TIMESTAMP);\n        CREATE TABLE IF NOT EXISTS notlar(id INTEGER PRIMARY KEY AUTOINCREMENT,kullanici_adi TEXT NOT NULL,baslik TEXT NOT NULL,icerik TEXT NOT NULL,tarih TEXT DEFAULT CURRENT_TIMESTAMP);\n        CREATE TABLE IF NOT EXISTS arkadaslik_istekleri(id INTEGER PRIMARY KEY AUTOINCREMENT,gonderen TEXT NOT NULL,alici TEXT NOT NULL,durum TEXT DEFAULT 'Bekliyor',tarih TEXT DEFAULT CURRENT_TIMESTAMP,UNIQUE(gonderen,alici));\n        CREATE TABLE IF NOT EXISTS arkadaslar(id INTEGER PRIMARY KEY AUTOINCREMENT,kullanici1 TEXT NOT NULL,kullanici2 TEXT NOT NULL,tarih TEXT DEFAULT CURRENT_TIMESTAMP,UNIQUE(kullanici1,kullanici2));\n        CREATE TABLE IF NOT EXISTS islem_kayitlari(id INTEGER PRIMARY KEY AUTOINCREMENT,admin TEXT NOT NULL,islem TEXT NOT NULL,hedef TEXT,tarih TEXT DEFAULT CURRENT_TIMESTAMP);\n        CREATE TABLE IF NOT EXISTS sistem_ayarlar(anahtar TEXT PRIMARY KEY,deger TEXT NOT NULL);\n        CREATE TABLE IF NOT EXISTS kullanici_paketleri(id INTEGER PRIMARY KEY AUTOINCREMENT,kullanici_adi TEXT NOT NULL,paket_adi TEXT NOT NULL,fiyat REAL NOT NULL,tarih TEXT DEFAULT CURRENT_TIMESTAMP,UNIQUE(kullanici_adi,paket_adi));\n        CREATE TABLE IF NOT EXISTS profil_ozellikleri(kullanici_adi TEXT PRIMARY KEY,cerceve_yolu TEXT,duo_yolu TEXT);")
        arkadas_bilgisi = d.execute('PRAGMA table_info(arkadaslar)').fetchall()
        arkadas_sutunlari = {row[1] for row in arkadas_bilgisi}
        eski_birinci = next((ad for ad in ('kullanici_adi', 'kisi1', 'uye1', 'gonderen') if ad in arkadas_sutunlari), None)
        eski_ikinci = next((ad for ad in ('arkadas_adi', 'arkadas', 'kisi2', 'uye2', 'alici') if ad in arkadas_sutunlari), None)

        if 'kullanici1' not in arkadas_sutunlari or 'kullanici2' not in arkadas_sutunlari or eski_birinci or eski_ikinci:
            eski_kayitlar = d.execute('SELECT * FROM arkadaslar').fetchall()
            eski_adlar = [row[1] for row in arkadas_bilgisi]
            d.execute('DROP TABLE IF EXISTS arkadaslar_yeni')
            d.execute(
                'CREATE TABLE arkadaslar_yeni('
                'id INTEGER PRIMARY KEY AUTOINCREMENT, '
                'kullanici1 TEXT NOT NULL, '
                'kullanici2 TEXT NOT NULL, '
                'tarih TEXT DEFAULT CURRENT_TIMESTAMP, '
                'UNIQUE(kullanici1,kullanici2))'
            )

            for kayit in eski_kayitlar:
                degerler = dict(zip(eski_adlar, kayit))
                kisi1 = degerler.get('kullanici1')
                kisi2 = degerler.get('kullanici2')

                if not kisi1 and eski_birinci:
                    kisi1 = degerler.get(eski_birinci)
                if not kisi2 and eski_ikinci:
                    kisi2 = degerler.get(eski_ikinci)

                if kisi1 and kisi2 and kisi1 != kisi2:
                    kisi1, kisi2 = sorted((kisi1, kisi2))
                    tarih = degerler.get('tarih')
                    if tarih:
                        d.execute(
                            'INSERT OR IGNORE INTO arkadaslar_yeni(kullanici1,kullanici2,tarih) VALUES(?,?,?)',
                            (kisi1, kisi2, tarih)
                        )
                    else:
                        d.execute(
                            'INSERT OR IGNORE INTO arkadaslar_yeni(kullanici1,kullanici2) VALUES(?,?)',
                            (kisi1, kisi2)
                        )

            d.execute('DROP TABLE arkadaslar')
            d.execute('ALTER TABLE arkadaslar_yeni RENAME TO arkadaslar')
        d.execute("INSERT OR IGNORE INTO sistem_ayarlar VALUES('satis_acik','1')")
        for n in ('Doğa', 'Teknoloji', 'Bilim'):
            d.execute('INSERT OR IGNORE INTO gruplar(ad,simge,olusturan,olusturan_rol) VALUES(?,?,?,?)', (n, '', 'Sistem', 'Sistem'))








def popup(title, msg):
    box = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(12))
    box.add_widget(L(text=str(msg), halign='center'))
    b = B(text='Tamam')
    box.add_widget(b)
    p = Popup(title=title, content=box, size_hint=(0.88, 0.38))
    b.bind(on_release=p.dismiss)
    p.open()








def confirm(title, msg, yes):
    box = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(10))
    box.add_widget(L(text=msg, halign='center'))
    row = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(8))
    p = Popup(title=title, content=box, size_hint=(0.88, 0.38))
    a = B(text='Vazgeç', bg=KART_ACIK)
    b = B(text='Onayla', bg=KIRMIZI)
    row.add_widget(a)
    row.add_widget(b)
    box.add_widget(row)
    a.bind(on_release=p.dismiss)
    b.bind(on_release=lambda *_: (p.dismiss(), yes()))
    p.open()








class Card(BoxLayout):




    def __init__(self, bg=KART, **kw):
        super().__init__(**kw)
        with self.canvas.before:
            self.c = Color(*bg)
            self.r = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(17)])
            self.border_color = Color(MOR[0], MOR[1], MOR[2], 0.24)
            self.border_line = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, dp(17)), width=dp(1))
        self.bind(pos=self.sync, size=self.sync)




    def sync(self, *_):
        self.r.pos = self.pos
        self.r.size = self.size
        self.border_line.rounded_rectangle = (self.x, self.y, self.width, self.height, dp(17))








class LongPressCard(Card):




    def __init__(self, on_long_press=None, **kw):
        super().__init__(**kw)
        self.on_long_press = on_long_press
        self._hold_event = None
        self._hold_touch = None
        self._hold_origin = None
        self._hold_fired = False




    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos) and self.on_long_press:
            self._hold_touch = touch.uid
            self._hold_origin = touch.pos
            self._hold_fired = False
            self._hold_event = Clock.schedule_once(
                lambda _dt: self._fire_long_press(touch), 0.8
            )
        return super().on_touch_down(touch)




    def _fire_long_press(self, touch):
        if self._hold_touch == touch.uid and self.collide_point(*touch.pos):
            self._hold_fired = True
            if self.on_long_press:
                self.on_long_press()




    def on_touch_move(self, touch):
        if self._hold_touch == touch.uid and self._hold_origin:
            dx = touch.x - self._hold_origin[0]
            dy = touch.y - self._hold_origin[1]
            if (dx * dx + dy * dy) ** 0.5 > dp(14):
                self._cancel_hold()
        return super().on_touch_move(touch)




    def on_touch_up(self, touch):
        if self._hold_touch == touch.uid:
            self._cancel_hold()
        return super().on_touch_up(touch)




    def _cancel_hold(self):
        if self._hold_event is not None:
            self._hold_event.cancel()
        self._hold_event = None
        self._hold_touch = None
        self._hold_origin = None








class L(Label):




    def __init__(self, **kw):
        kw.setdefault('halign', 'left')
        kw.setdefault('valign', 'middle')
        kw.setdefault('color', BEYAZ)
        kw.setdefault('font_size', '14sp')
        super().__init__(**kw)
        self.bind(size=self.sync)
        self.sync()




    def sync(self, *_):
        self.text_size = (self.width, None)








class B(Button):




    def __init__(self, bg=MOR, **kw):
        kw.setdefault('size_hint_y', None)
        kw.setdefault('height', dp(46))
        kw.setdefault('background_normal', '')
        kw.setdefault('background_down', '')
        kw.setdefault('background_color', bg)
        kw.setdefault('color', BEYAZ)
        kw.setdefault('bold', True)
        kw.setdefault('font_size', '14sp')
        super().__init__(**kw)
        # Basıldığında renk değiştirmek yerine kısa, hafif bir dalga halkası göster.
        with self.canvas.after:
            self.ripple_color = Color(*TURKUAZ, 0)
            self.ripple_line = Line(rectangle=(self.x, self.y, self.width, self.height), width=dp(1.8))
        self._ripple_palette = [TURKUAZ, MOR, (1, 0.35, 0.62, 1), (0.45, 0.65, 1, 1)]
        self._ripple_index = 0
        self.bind(pos=self._sync_ripple, size=self._sync_ripple)




    def _sync_ripple(self, *_):
        self.ripple_line.rectangle = (self.x + dp(2), self.y + dp(2), max(0, self.width - dp(4)), max(0, self.height - dp(4)))




    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos) and self.disabled is False:
            Animation.cancel_all(self.ripple_color)
            tone = self._ripple_palette[self._ripple_index % len(self._ripple_palette)]
            self._ripple_index += 1
            self.ripple_color.rgba = (tone[0], tone[1], tone[2], 0.82)
            Animation(a=0, duration=0.48, t='out_quad').start(self.ripple_color)
        return super().on_touch_down(touch)








class CircularImage(Image):
    """Fotoğrafı esnetmeden daire biçiminde kırpar."""




    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            StencilPush()
            self._clip_color = Color(1, 1, 1, 1)
            self._clip_circle = Ellipse(pos=self.pos, size=self.size)
            StencilUse()
        with self.canvas.after:
            StencilUnUse()
            StencilPop()
        self.bind(pos=self._sync_circle, size=self._sync_circle)




    def _sync_circle(self, *_):
        self._clip_circle.pos = self.pos
        self._clip_circle.size = self.size








class BadgeIcon(Widget):
    """Emoji kullanmadan Kivy cizimleriyle olusturulan kucuk ozellik rozeti."""




    def __init__(self, kind='rozet', **kwargs):
        super().__init__(**kwargs)
        self.kind = kind
        self.bind(pos=self.redraw, size=self.redraw)
        self.redraw()




    def redraw(self, *_):
        self.canvas.clear()
        x, y = self.pos
        w, h = self.size
        cx, cy = x + w / 2, y + h / 2
        r = min(w, h) * 0.42
        with self.canvas:
            Color(MOR[0], MOR[1], MOR[2], 0.20)
            Ellipse(pos=(cx-r, cy-r), size=(2*r, 2*r))
            Color(*TURKUAZ)
            Line(circle=(cx, cy, r), width=dp(1.5))
            if self.kind in ('rozet', 'kupa', 'hesap'):
                Color(*MOR)
                if self.kind == 'kupa':
                    Line(points=[cx-r*.45, cy+r*.30, cx+r*.45, cy+r*.30, cx+r*.28, cy-r*.12, cx-r*.28, cy-r*.12, cx-r*.45, cy+r*.30], width=dp(2))
                    Line(points=[cx, cy-r*.12, cx, cy-r*.52], width=dp(2))
                    Line(points=[cx-r*.25, cy-r*.52, cx+r*.25, cy-r*.52], width=dp(2))
                elif self.kind == 'hesap':
                    Ellipse(pos=(cx-r*.20, cy+r*.02), size=(r*.40, r*.40))
                    Line(points=[cx-r*.48, cy-r*.40, cx-r*.34, cy-r*.12, cx+r*.34, cy-r*.12, cx+r*.48, cy-r*.40], width=dp(2))
                else:
                    Ellipse(pos=(cx-r*.18, cy-r*.18), size=(r*.36, r*.36))
                    Line(points=[cx-r*.48, cy-r*.40, cx-r*.25, cy-r*.58, cx, cy-r*.40, cx+r*.25, cy-r*.58, cx+r*.48, cy-r*.40], width=dp(2))
            elif self.kind == 'laboratuvar':
                Color(*TURKUAZ)
                Line(points=[cx-r*.18, cy+r*.52, cx+r*.18, cy+r*.52, cx+r*.12, cy+r*.10, cx+r*.42, cy-r*.40, cx-r*.42, cy-r*.40, cx-r*.12, cy+r*.10, cx-r*.18, cy+r*.52], width=dp(2))
                Line(points=[cx-r*.28, cy-r*.20, cx+r*.28, cy-r*.20], width=dp(2))
            elif self.kind == 'arkadas':
                Color(*MOR)
                Ellipse(pos=(cx-r*.43, cy+r*.02), size=(r*.34, r*.34))
                Ellipse(pos=(cx+r*.09, cy+r*.02), size=(r*.34, r*.34))
                Line(points=[cx-r*.48, cy-r*.35, cx-r*.32, cy-r*.12, cx-r*.08, cy-r*.12], width=dp(2))
                Line(points=[cx+r*.48, cy-r*.35, cx+r*.32, cy-r*.12, cx+r*.08, cy-r*.12], width=dp(2))
            else:
                Color(*MOR)
                Line(points=[cx-r*.42, cy-r*.20, cx-r*.12, cy+r*.18, cx+r*.10, cy-r*.02, cx+r*.42, cy+r*.35], width=dp(2))








class I(TextInput):




    def __init__(self, hint='', password=False, multi=False, **kw):
        super().__init__(hint_text=hint, password=password, multiline=multi, size_hint_y=None, height=dp(48 if not multi else 112), padding=dp(12), background_normal='', background_active='', background_color=KART_ACIK, foreground_color=BEYAZ, hint_text_color=SOLUK, cursor_color=TURKUAZ, font_size='14sp', **kw)








class Base(Screen):
    title = 'Mini-Bilgiler'




    def __init__(self, **kw):
        super().__init__(**kw)
        self.root = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(8))
        with self.root.canvas.before:
            self.bg = Color(*ARKA)
            self.rect = RoundedRectangle(pos=self.root.pos, size=self.root.size)
            self.photo_color = Color(1, 1, 1, 0)
            self.photo_rect = Rectangle(pos=self.root.pos, size=self.root.size)
            self._particle_graphics = []
            for i in range(13):
                tone = TURKUAZ if i % 3 else MOR
                particle_color = Color(tone[0], tone[1], tone[2], 0.10 + (i % 3) * 0.035)
                particle = Ellipse(pos=(0, 0), size=(dp(4 + i % 4), dp(4 + i % 4)))
                self._particle_graphics.append((particle_color, particle, 0.45 + (i % 4) * 0.18, i))
            self._wave_color = Color(TURKUAZ[0], TURKUAZ[1], TURKUAZ[2], 0.10)
            self._wave_line = Line(points=[0, 0, 0, 0, 0, 0], width=dp(1.5))
        self.root.bind(pos=self.sync, size=self.sync)
        self._theme_event = Clock.schedule_interval(self.animate_theme, 1 / 24)
        bar = BoxLayout(size_hint_y=None, height=dp(44), spacing=dp(8))
        bar.add_widget(L(text=self.title, bold=True, font_size='20sp'))
        if self.name == 'home':
            back = B(text='Çıkış Yap', bg=KIRMIZI, size_hint_x=None, width=dp(112))
            app = App.get_running_app()
            back.bind(on_release=lambda *_: confirm('Çıkış Yap', 'Yalnızca oturum kapatılacak. Hesabın ve verilerin silinmeyecek. Devam edilsin mi?', app.logout))
        else:
            back = B(text='Ana Sayfa', bg=KART_ACIK, size_hint_x=None, width=dp(105))
            back.bind(on_release=lambda *_: self.go('home'))
        bar.add_widget(back)
        self.root.add_widget(bar)
        self.body = BoxLayout(orientation='vertical', spacing=dp(8))
        self.root.add_widget(self.body)
        self.add_widget(self.root)




    def sync(self, *_):
        self.rect.pos = self.root.pos
        self.rect.size = self.root.size
        self.photo_rect.pos = self.root.pos
        self.photo_rect.size = self.root.size
        w, h = self.root.size
        x0, y0 = self.root.pos
        for color, particle, speed, index in self._particle_graphics:
            x = x0 + (w * ((index * 0.173 + 0.08) % 0.88))
            y = y0 + ((h * ((index * 0.117 + 0.12) % 0.82)) + self._theme_phase * speed) % max(h, 1)
            particle.pos = (x, y)
        self._wave_line.points = [x0, y0 + h * 0.18, x0 + w * 0.25, y0 + h * (0.20 + self._wave_offset), x0 + w * 0.55, y0 + h * 0.17, x0 + w, y0 + h * 0.21]
    _theme_phase = 0.0
    _wave_offset = 0.0




    def animate_theme(self, dt):
        if not self.get_parent_window():
            return
        self._theme_phase = (self._theme_phase + dp(13) * dt) % max(self.root.height, 1)
        self._wave_offset = 0.012 * __import__('math').sin(self._theme_phase / max(dp(35), 1))
        self.sync()




    def go(self, n):
        self.manager.current = n




    def clear(self):
        self.body.clear_widgets()




    def scrollbox(self):
        s = ScrollView()
        v = BoxLayout(orientation='vertical', spacing=dp(8), size_hint_y=None)
        v.bind(minimum_height=v.setter('height'))
        s.add_widget(v)
        self.body.add_widget(s)
        return v




    def card(self, title, desc):
        c = Card(orientation='vertical', padding=dp(11), spacing=dp(4), size_hint_y=None, height=dp(90))
        c.add_widget(L(text=title, bold=True, font_size='16sp', size_hint_y=None, height=dp(27)))
        c.add_widget(L(text=desc, color=SOLUK, font_size='12sp'))
        return c
# ============================================================
# EKRANLAR: GİRİŞ VE HESAP OLUŞTURMA
# ============================================================








class Login(Screen):




    def __init__(self, **kw):
        super().__init__(**kw)
        v = BoxLayout(orientation='vertical', padding=[dp(24), dp(35), dp(24), dp(25)], spacing=dp(12))
        v.add_widget(Widget())
        v.add_widget(L(text='MİNİ-BİLGİLER', font_size='28sp', bold=True, halign='center', size_hint_y=None, height=dp(55)))
        v.add_widget(L(text='ÖĞREN • KEŞFET • GELİŞ', color=TURKUAZ, halign='center', size_hint_y=None, height=dp(32)))
        self.username_input = I('Kullanıcı adı')
        self.pw = I('Şifre', password=True)
        self.admin_code = I('Yönetici kurulum kodu (ilk hesap otomatik Admin)', password=True)
        v.add_widget(self.username_input)
        v.add_widget(self.pw)
        v.add_widget(self.admin_code)
        a = B(text='Giriş Yap')
        a.bind(on_release=self.login)
        v.add_widget(a)
        b = B(text='Hesap Oluştur', bg=KART_ACIK)
        b.bind(on_release=self.register)
        v.add_widget(b)
        v.add_widget(Widget())
        self.add_widget(v)




    def login(self, *_):
        n = self.username_input.text.strip()
        p = self.pw.text
        if not n or not p:
            popup('Eksik bilgi', 'Kullanıcı adı ve şifre gerekli.')
            return
        with dbopen() as d:
            r = d.execute('SELECT tuz,sifre_ozeti,bot FROM kullanicilar WHERE kullanici_adi=?', (n,)).fetchone()
        if not r or r[2] or hash_pw(p, r[0]) != r[1]:
            popup('Giriş yapılamadı', 'Kullanıcı adı veya şifre hatalı.')
            return
        app = App.get_running_app()
        if self.admin_code.text.strip() == ADMIN_KURULUM_KODU:
            with dbopen() as d:
                d.execute("UPDATE kullanicilar SET rol='Admin' WHERE kullanici_adi=?", (n,))
                d.execute('INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)', (n, 'Yönetici koduyla yetki etkinleştirildi', n))
            popup('Yönetici', 'Yönetici yetkisi bu hesaba verildi. Ana sayfayı ve profili yeniledim.')
        self.pw.text = ''
        self.admin_code.text = ''
        app.login_user(n)




    def register(self, *_):
        n = self.username_input.text.strip()
        p = self.pw.text
        if len(n) < 3 or len(p) < 6:
            popup('Bilgi gerekli', 'Kullanıcı adı en az 3, şifre en az 6 karakter olmalı.')
            return
        salt = secrets.token_hex(16)
        try:
            with dbopen() as d:
                admin_exists = d.execute("SELECT 1 FROM kullanicilar WHERE rol='Admin' LIMIT 1").fetchone()
                first_admin = (not admin_exists)
                role = 'Admin' if first_admin else 'Kullanıcı'
                d.execute('INSERT INTO kullanicilar(kullanici_adi,tuz,sifre_ozeti,rol) VALUES(?,?,?,?)', (n, salt, hash_pw(p, salt), role))
            self.pw.text = ''
            self.admin_code.text = ''
            App.get_running_app().login_user(n)
            if first_admin:
                popup('Yönetici', 'İlk yönetici hesabı oluşturuldu.')
        except sqlite3.IntegrityError:
            popup('Kayıt yapılamadı', 'Bu kullanıcı adı zaten kullanılıyor.')
# ============================================================
# EKRANLAR: KONTROL MERKEZİ VE HIZLI ERİŞİM
# ============================================================








class Home(Base):
    title = 'Kontrol Merkezi'




    def on_pre_enter(self, *_):
        self.clear()
        app = App.get_running_app()
        with dbopen() as d:
            r = d.execute('SELECT xp,seviye,rol FROM kullanicilar WHERE kullanici_adi=?', (app.user,)).fetchone()
        if not r:
            return
        xp, sv, role = r
        c = Card(orientation='vertical', padding=dp(12), spacing=dp(4), size_hint_y=None, height=dp(115), bg=PANEL)
        c.add_widget(L(text='Hoş geldin, ' + app.user, bold=True, font_size='18sp'))
        c.add_widget(L(text=f'{xp} XP  •  {sv}', color=TURKUAZ))
        c.add_widget(L(text='Hesap türü: ' + role, color=SOLUK, font_size='12sp'))
        c.add_widget(L(text='Bugünkü tarih: ' + date.today().strftime('%d.%m.%Y'), color=SOLUK, font_size='12sp'))
        self.body.add_widget(c)
        quick = Card(orientation='vertical', padding=dp(10), spacing=dp(6), size_hint_y=None, height=dp(112), bg=PANEL)
        quick.add_widget(L(text='HIZLI ERİŞİM', bold=True, color=TURKUAZ, size_hint_y=None, height=dp(25)))
        quick_row = BoxLayout(spacing=dp(6))
        for label, target in [('Bilgiler', 'facts'), ('Keşfet', 'discover'), ('Topluluk', 'community'), ('Profilim', 'profile')]:
            q = B(text=label, bg=KART_ACIK, font_size='11sp')
            q.bind(on_release=lambda _b, dest=target: self.go(dest))
            quick_row.add_widget(q)
        quick.add_widget(quick_row)
        self.body.add_widget(quick)
        self.clock = L(text='', color=TURKUAZ, halign='center', size_hint_y=None, height=dp(30))
        self.body.add_widget(self.clock)
        Clock.schedule_once(self.update_clock, 0)
        # Hızlı erişimin altında dağınık menü butonları yerine profil vitrini.
        with dbopen() as d:
            profile_row = d.execute(
                'SELECT fotograf FROM kullanicilar WHERE kullanici_adi=?', (app.user,)
            ).fetchone()
            frame_row = d.execute(
                'SELECT cerceve_yolu FROM profil_ozellikleri WHERE kullanici_adi=?', (app.user,)
            ).fetchone()
        profile_card = Card(orientation='vertical', padding=dp(14), spacing=dp(8),
                            size_hint_y=None, height=dp(275), bg=PANEL)
        profile_card.add_widget(L(text='PROFİL VİTRİNİ', color=MOR, bold=True,
                                  halign='center', size_hint_y=None, height=dp(25)))
        avatar_area = FloatLayout(size_hint_y=None, height=dp(142))
        photo_path = profile_row[0] if profile_row else None
        if photo_path and os.path.isfile(photo_path):
            avatar = CircularImage(source=photo_path, size_hint=(None, None),
                                   size=(dp(118), dp(118)), fit_mode='cover',
                                   pos_hint={'center_x': 0.5, 'center_y': 0.5})
            avatar_area.add_widget(avatar)
            frame_path = frame_row[0] if frame_row else None
            if frame_path and os.path.isfile(frame_path):
                frame = Image(source=frame_path, size_hint=(None, None),
                              size=(dp(132), dp(132)), fit_mode='contain',
                              pos_hint={'center_x': 0.5, 'center_y': 0.5})
                # Kivy'de index=0 en üst çizim katmanıdır; çerçeveyi fotoğrafın önüne al.
                avatar_area.add_widget(frame, index=0)
        else:
            avatar_area.add_widget(L(text='Profil fotoğrafı ekle', color=SOLUK,
                                     halign='center', pos_hint={'center_x': 0.5, 'center_y': 0.5},
                                     size_hint=(1, 1)))
        profile_card.add_widget(avatar_area)
        profile_card.add_widget(L(text=app.user, bold=True, font_size='17sp',
                                  halign='center', color=BEYAZ, size_hint_y=None, height=dp(26)))
        open_profile = B(text='Profilimi Aç', bg=KART_ACIK, size_hint_y=None, height=dp(42))
        open_profile.bind(on_release=lambda *_: self.go('profile'))
        profile_card.add_widget(open_profile)
        self.body.add_widget(profile_card)
        if role == 'Admin':
            admin_button = B(text='Yönetici Paneli', bg=MOR)
            admin_button.bind(on_release=lambda *_: self.go('admin'))
            self.body.add_widget(admin_button)




    def update_clock(self, *_):
        if self.manager and self.manager.current == 'home':
            self.clock.text = datetime.now().strftime('%d.%m.%Y   %H:%M:%S')
            Clock.schedule_once(self.update_clock, 1)








class Facts(Base):
    title = 'Bilgi Arşivi'




    def on_pre_enter(self, *_):
        self.clear()
        v = self.scrollbox()
        for k in BILGILER:
            b = B(text=k, bg=KART_ACIK)
            b.bind(on_release=lambda _b, x=k: self.show_fact(x))
            v.add_widget(b)




    def show_fact(self, k):
        app = App.get_running_app()
        app.add_xp(5)
        popup(k, BILGILER[k] + '\n\n+5 XP kazandın!')
# ============================================================
# PROFİL GÖRSELLERİ VE KATMANLARI
# ============================================================








class FrameCanvas(Widget):




    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.has_drawing = False
        with self.canvas:
            Color(*TURKUAZ)




    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos):
            return super().on_touch_down(touch)
        with self.canvas:
            Color(*MOR)
            touch.ud['frame_line'] = Line(points=[touch.x, touch.y], width=dp(4), cap='round', joint='round')
        self.has_drawing = True
        return True




    def on_touch_move(self, touch):
        line = touch.ud.get('frame_line')
        if line:
            line.points += [touch.x, touch.y]
            return True
        return super().on_touch_move(touch)




    def clear_drawing(self):
        self.canvas.clear()
        self.has_drawing = False








class Profile(Base):
    title = 'Profilim'




    def on_pre_enter(self, *_):
        self.clear()
        app = App.get_running_app()
        with dbopen() as d:
            r = d.execute('SELECT xp,seviye,rol,fotograf FROM kullanicilar WHERE kullanici_adi=?', (app.user,)).fetchone()
            packs = [x[0] for x in d.execute('SELECT paket_adi FROM kullanici_paketleri WHERE kullanici_adi=?', (app.user,))]
        if not r:
            return
        xp, sv, role, photo = r
        v = self.scrollbox()
        if photo and os.path.isfile(photo):
            avatar_box = FloatLayout(size_hint_y=None, height=dp(160))
            with dbopen() as d:
                frame_row = d.execute('SELECT cerceve_yolu,duo_yolu FROM profil_ozellikleri WHERE kullanici_adi=?', (app.user,)).fetchone()
            duo_values = {'scale': 1.0, 'x': 0.0, 'y': 0.0}
            if frame_row and frame_row[1]:
                try:
                    import json
                    duo_values.update(json.loads(frame_row[1]))
                except Exception:
                    pass
            avatar_size = min(dp(126) * float(duo_values.get('scale', 1.0)), dp(146))
            avatar_position = {'center_x': 0.5 + float(duo_values.get('x', 0)) * 0.25, 'center_y': 0.5 + float(duo_values.get('y', 0)) * 0.18}
            avatar = CircularImage(source=photo, size_hint=(None, None), size=(avatar_size, avatar_size), fit_mode='cover', pos_hint=avatar_position)
            frame_image = None
            if frame_row and frame_row[0] and os.path.isfile(frame_row[0]):
                frame_image = Image(source=frame_row[0], size_hint=(None, None), size=(avatar_size * 1.34, avatar_size * 1.34), fit_mode='contain', pos_hint=avatar_position)
            avatar_box.add_widget(avatar)
            if frame_image:
                # Çerçeveyi açıkça en üst katmana yerleştir.
                avatar_box.add_widget(frame_image, index=0)
            v.add_widget(avatar_box)
        for a, b in [('Kullanıcı adı', app.user), ('Toplam XP', str(xp)), ('Seviye', sv), ('Yetki', role), ('Paketler', ', '.join(packs) or 'Henüz paket yok'), ('Profil fotoğrafı', 'Seçildi' if photo else 'Seçilmedi')]:
            v.add_widget(self.card(a, b))
        profile_actions = [
            ('Seviye Seç', self.level_popup, KART_ACIK),
            ('Profil Fotoğrafı Seç', self.pick_photo, TURKUAZ),
            ('Profil Çerçevesi (Pro)', self.frame_popup, MOR),
            ('Duo Fotoğraf Katmanı', self.duo_popup, MOR),
            ('Paketlerimi Gör / Paket Satın Al', lambda: self.go('packages'), YESIL),
            ('Uygulama Arka Planı', self.background_popup, TURKUAZ),
            ('Rozet Koleksiyonum', lambda: self.go('badges'), KART_ACIK),
            ('Arkadaşlarım', lambda: self.go('friends'), TURKUAZ),
            ('Yönetici Kodu / Yetki', self.admin_code_popup, MOR),
        ]
        if role == 'Admin':
            profile_actions.append(('Yönetici Panelini Aç', lambda: self.go('admin'), KART_ACIK))
        for text, fn, bg in profile_actions:
            b = B(text=text, bg=bg)
            b.bind(on_release=lambda _b, f=fn: f())
            v.add_widget(b)
        b = B(text='Hesabı Sil', bg=KIRMIZI)
        b.bind(on_release=lambda *_: confirm('Hesabı Sil', 'Hesabın ve ilişkili verilerin silinsin mi?', app.delete_account))
        v.add_widget(b)




    def admin_code_popup(self):
        app = App.get_running_app()
        current_role = app.user_info()[0]
        box = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(8))
        box.add_widget(L(text='Yönetici kodunu bu alana yaz. Kod doğruysa bu hesap Admin olur ve Yönetici Paneli açılır.', color=SOLUK, size_hint_y=None, height=dp(62)))
        code_input = I('Yönetici kodu', password=True)
        box.add_widget(code_input)
        p = Popup(title='Yönetici Kodu', content=box, size_hint=(0.9, 0.38))
        apply_button = B(text='Kodu Kontrol Et', bg=MOR)
        apply_button.bind(on_release=lambda *_: self.activate_admin_code(code_input.text, p))
        box.add_widget(apply_button)
        close_button = B(text='Kapat', bg=KART_ACIK)
        close_button.bind(on_release=p.dismiss)
        box.add_widget(close_button)
        if current_role == 'Admin':
            code_input.text = ''
            code_input.hint_text = 'Bu hesap zaten Admin'
            code_input.disabled = True
            apply_button.disabled = True
        p.open()




    def activate_admin_code(self, entered_code, popup_window):
        if entered_code.strip() != ADMIN_KURULUM_KODU:
            popup('Kod hatalı', 'Yönetici kodu doğru değil.')
            return
        app = App.get_running_app()
        with dbopen() as d:
            d.execute("UPDATE kullanicilar SET rol='Admin' WHERE kullanici_adi=?", (app.user,))
            d.execute('INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)', (app.user, 'Profil ekranından yönetici yetkisi etkinleştirildi', app.user))
        popup_window.dismiss()
        popup('Yönetici', 'Bu hesap artık Admin. Yönetici Paneli profilinde ve Kontrol Merkezi menüsünde görünecek.')
        self.on_pre_enter()
        app.sm.get_screen('home').on_pre_enter()




    def level_popup(self):
        with dbopen() as d:
            xp = d.execute('SELECT xp FROM kullanicilar WHERE kullanici_adi=?', (App.get_running_app().user,)).fetchone()[0]
        box = BoxLayout(orientation='vertical', spacing=dp(5), padding=dp(8))
        s = ScrollView()
        v = BoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(5))
        v.bind(minimum_height=v.setter('height'))
        s.add_widget(v)
        box.add_widget(s)
        p = Popup(title='Seviye Seç', content=box, size_hint=(0.9, 0.75))
        for name, need in SEVIYELER:
            b = B(text=f'{name} — ' + ('AÇIK' if xp >= need else f'Kilitli ({need} XP)'), bg=MOR if xp >= need else KART_ACIK)
            b.disabled = xp < need
            b.bind(on_release=lambda _b, n=name: (self.set_level(n), p.dismiss()))
            v.add_widget(b)
        close = B(text='Kapat', bg=KART_ACIK)
        close.bind(on_release=p.dismiss)
        box.add_widget(close)
        p.open()




    def set_level(self, n):
        with dbopen() as d:
            d.execute('UPDATE kullanicilar SET seviye=? WHERE kullanici_adi=?', (n, App.get_running_app().user))
        self.on_pre_enter()




    def pick_photo(self):
        app = App.get_running_app()
        app.file_popup(lambda path: self.save_photo(path))




    def save_photo(self, path):
        if not path:
            return
        app = App.get_running_app()
        dest = os.path.join(app.media_dir, uuid.uuid4().hex + Path(path).suffix.lower())
        try:
            shutil.copy2(path, dest)
        except Exception as e:
            popup('Hata', str(e))
            return
        with dbopen() as d:
            d.execute('UPDATE kullanicilar SET fotograf=? WHERE kullanici_adi=?', (dest, app.user))
        self.on_pre_enter()
        popup('Profil', 'Profil fotoğrafın kaydedildi.')




    def background_popup(self):
        app = App.get_running_app()
        box = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(8))
        p = Popup(title='Arka Plan Ayarları', content=box, size_hint=(0.9, 0.48))
        box.add_widget(L(text='Premium, Pro veya Duo paketi gerekir.', color=SOLUK))
        for label, color in [('Gece Laciverti', ARKA), ('Mor', (0.12, 0.07, 0.25, 1)), ('Koyu Turkuaz', (0.03, 0.16, 0.19, 1)), ('Varsayılan', ARKA)]:
            b = B(text=label, bg=color)
            b.bind(on_release=lambda _b, c=color: (app.set_background(c), p.dismiss()))
            box.add_widget(b)
        if app.has_pack('Premium'):
            custom = B(text='Fotoğraftan Arka Plan Seç', bg=TURKUAZ)
            custom.bind(on_release=lambda *_: (p.dismiss(), app.file_popup(self.save_background)))
            box.add_widget(custom)
        close = B(text='Kapat', bg=KART_ACIK)
        close.bind(on_release=p.dismiss)
        box.add_widget(close)
        p.open()




    def save_background(self, path):
        if not path:
            return
        app = App.get_running_app()
        dest = os.path.join(app.media_dir, 'arka_plan_' + uuid.uuid4().hex + Path(path).suffix.lower())
        try:
            shutil.copy2(path, dest)
            with dbopen() as d:
                d.execute('INSERT OR REPLACE INTO ayarlar(kullanici_adi,arka_plan) VALUES(?,?)', (app.user, dest))
                app.set_background_image(dest)
            popup('Arka Plan', 'Seçtiğin fotoğraf uygulama arka planı olarak kaydedildi ve uygulandı.')
        except Exception as e:
            popup('Dosya hatası', str(e))




    def frame_popup(self):
        app = App.get_running_app()
        if not app.has_pack('Pro'):
            popup('Pro gerekli', 'Profil çerçevesi düzenleyicisini kullanmak için Pro veya Duo paketi gerekir.')
            return
        with dbopen() as d:
            row = d.execute(
                'SELECT cerceve_yolu FROM profil_ozellikleri WHERE kullanici_adi=?',
                (app.user,)
            ).fetchone()
        saved_path = row[0] if row else None
        has_saved_frame = bool(saved_path and os.path.isfile(saved_path))
        box = BoxLayout(orientation='vertical', padding=dp(14), spacing=dp(9))
        box.add_widget(L(
            text='PROFİL ÇERÇEVESİ STÜDYOSU', color=TURKUAZ,
            bold=True, size_hint_y=None, height=dp(32), halign='center'
        ))
        box.add_widget(L(
            text='Aşağıdaki alana parmağınla çiz. Çizimin profil fotoğrafının üzerinde görünür.',
            color=SOLUK, size_hint_y=None, height=dp(48), halign='center'
        ))
        drawing_anchor = AnchorLayout(anchor_x='center', anchor_y='center', size_hint_y=1)
        drawing_shell = BoxLayout(padding=dp(3), size_hint=(None, None), size=(dp(238), dp(238)))
        with drawing_shell.canvas.before:
            Color(*KART_ACIK)
            drawing_shell_bg = RoundedRectangle(pos=drawing_shell.pos, size=drawing_shell.size, radius=[dp(16)])
        drawing_shell.bind(
            pos=lambda w, *_: setattr(drawing_shell_bg, 'pos', w.pos),
            size=lambda w, *_: setattr(drawing_shell_bg, 'size', w.size)
        )
        drawing = FrameCanvas()
        drawing_shell.add_widget(drawing)
        drawing_anchor.add_widget(drawing_shell)
        box.add_widget(drawing_anchor)
        status = L(
            text='Kayıtlı çerçeve var.' if has_saved_frame else 'Henüz kayıtlı bir çerçeve yok.',
            color=YESIL if has_saved_frame else SOLUK,
            size_hint_y=None, height=dp(28), halign='center'
        )
        box.add_widget(status)
        row_buttons = GridLayout(cols=2, spacing=dp(8), size_hint_y=None, height=dp(48))
        clear_draft = B(text='Çizimi Temizle', bg=KART_ACIK)
        save = B(text='Çerçeveyi Kaydet', bg=MOR)
        row_buttons.add_widget(clear_draft)
        row_buttons.add_widget(save)
        box.add_widget(row_buttons)
        remove_saved = B(
            text='Kayıtlı Çerçeveyi Temizle',
            bg=KIRMIZI,
            size_hint_y=None,
            height=dp(46)
        )
        remove_saved.disabled = not has_saved_frame
        box.add_widget(remove_saved)
        close = B(text='Kapat', bg=KART_ACIK, size_hint_y=None, height=dp(42))
        box.add_widget(close)
        p = Popup(title='Çerçeve Tasarım Alanı', content=box, size_hint=(0.94, 0.86))
        clear_draft.bind(on_release=lambda *_: drawing.clear_drawing())
        save.bind(on_release=lambda *_: self.save_frame(drawing, p))
        remove_saved.bind(on_release=lambda *_: confirm(
            'Çerçeveyi Temizle',
            'Profilinde kayıtlı olan çerçeve ve içindeki bütün çizimler silinecek. Profil fotoğrafın ve hesabın etkilenmeyecek. Devam edilsin mi?',
            lambda: self.clear_saved_frame(p)
        ))
        close.bind(on_release=p.dismiss)
        p.open()




    def clear_saved_frame(self, editor_popup=None):
        app = App.get_running_app()
        with dbopen() as d:
            row = d.execute(
                'SELECT cerceve_yolu FROM profil_ozellikleri WHERE kullanici_adi=?',
                (app.user,)
            ).fetchone()
            d.execute(
                'UPDATE profil_ozellikleri SET cerceve_yolu=NULL WHERE kullanici_adi=?',
                (app.user,)
            )
        old_path = row[0] if row else None
        if old_path:
            try:
                media_root = os.path.realpath(app.media_dir)
                file_path = os.path.realpath(old_path)
                if os.path.commonpath([media_root, file_path]) == media_root and os.path.isfile(file_path):
                    os.remove(file_path)
            except (OSError, ValueError):
                pass
        if editor_popup:
            editor_popup.dismiss()
        self.on_pre_enter()
        popup('Çerçeve Temizlendi', 'Kayıtlı çerçeven ve önceki çizimlerin kaldırıldı. Profil fotoğrafın ve diğer hesap verilerin korundu.')




    def save_frame(self, drawing, popup_window, layer_state=None):
        if not drawing.has_drawing:
            popup('Çerçeve', 'Önce çizim alanına bir çerçeve çiz.')
            return
        app = App.get_running_app()
        path = os.path.join(app.media_dir, 'cerceve_' + uuid.uuid4().hex + '.png')
        try:
            drawing.export_to_png(path)
            with dbopen() as d:
                d.execute(
                    'INSERT INTO profil_ozellikleri(kullanici_adi,cerceve_yolu) VALUES(?,?) '
                    'ON CONFLICT(kullanici_adi) DO UPDATE SET cerceve_yolu=excluded.cerceve_yolu',
                    (app.user, path)
                )
                if layer_state is not None and app.has_pack('Duo'):
                    row = d.execute(
                        'SELECT duo_yolu FROM profil_ozellikleri WHERE kullanici_adi=?',
                        (app.user,)
                    ).fetchone()
                    values = {'scale': 1.0, 'x': 0.0, 'y': 0.0}
                    try:
                        if row and row[0]:
                            import json
                            values.update(json.loads(row[0]))
                    except Exception:
                        pass
                    values['frame_front'] = True
                    import json
                    d.execute(
                        'UPDATE profil_ozellikleri SET duo_yolu=? WHERE kullanici_adi=?',
                        (json.dumps(values), app.user)
                    )
            popup_window.dismiss()
            self.on_pre_enter()
            popup('Çerçeve', 'Profil çerçeven kaydedildi.')
        except Exception as e:
            popup('Kaydetme hatası', str(e))




    def duo_popup(self):
        app = App.get_running_app()
        if not app.has_pack('Duo'):
            popup('Duo gerekli', 'Bu özellik için Duo paketi gerekir.')
            return
        with dbopen() as d:
            row = d.execute('SELECT duo_yolu FROM profil_ozellikleri WHERE kullanici_adi=?', (app.user,)).fetchone()
        values = {'scale': 1.0, 'x': 0.0, 'y': 0.0, 'frame_front': True}
        if row and row[0]:
            try:
                import json
                values.update(json.loads(row[0]))
            except Exception:
                pass
        box = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(8))
        box.add_widget(L(text='Profil fotoğrafı katman ayarları', bold=True))
        controls = {}
        for key, label, low, high in [('scale', 'Fotoğraf ölçeği', 0.5, 2.0), ('x', 'Yatay konum', -1.0, 1.0), ('y', 'Dikey konum', -1.0, 1.0)]:
            box.add_widget(L(text=label, color=SOLUK, size_hint_y=None, height=dp(24)))
            slider = Slider(min=low, max=high, value=float(values[key]), size_hint_y=None, height=dp(38))
            controls[key] = slider
            box.add_widget(slider)
        p = Popup(title='Duo Katman Düzenleyici', content=box, size_hint=(0.92, 0.72))
        save = B(text='Ayarları Kaydet', bg=MOR)
        save.bind(on_release=lambda *_: self.save_duo({**{k: round(w.value, 2) for k, w in controls.items()}, 'frame_front': True}, p))
        box.add_widget(save)
        p.open()




    def save_duo(self, values, popup_window):
        import json
        app = App.get_running_app()
        with dbopen() as d:
            d.execute('INSERT OR REPLACE INTO profil_ozellikleri(kullanici_adi,duo_yolu) VALUES(?,?)', (app.user, json.dumps(values)))
        popup_window.dismiss()
        self.on_pre_enter()
        popup('Duo', 'Fotoğraf konumu ve ölçeği kaydedildi. Çerçeve her zaman fotoğrafın önünde görünür.')








class Packages(Base):
    title = 'Paketler'




    def on_pre_enter(self, *_):
        self.clear()
        app = App.get_running_app()
        with dbopen() as d:
            r = d.execute("SELECT deger FROM sistem_ayarlar WHERE anahtar='satis_acik'").fetchone()
            sale = not r or r[0] == '1'
            role = d.execute('SELECT rol FROM kullanicilar WHERE kullanici_adi=?', (app.user,)).fetchone()[0]
            owned = {x[0] for x in d.execute('SELECT paket_adi FROM kullanici_paketleri WHERE kullanici_adi=?', (app.user,))}
        if role == 'Admin':
            b = B(text='Satış (' + ('Açık' if sale else 'Kapalı') + ')', bg=YESIL if sale else KIRMIZI)
            b.bind(on_release=self.toggle_sale)
            self.body.add_widget(b)
        v = self.scrollbox()
        for name, price, desc in PAKETLER:
            c = Card(orientation='vertical', padding=dp(11), spacing=dp(5), size_hint_y=None, height=dp(145))
            c.add_widget(L(text=f'{name} · {price} TL', font_size='18sp', bold=True))
            c.add_widget(L(text=desc, color=SOLUK, font_size='12sp'))
            b = B(text='Bu pakete sahipsin' if name in owned else 'Satın Al (Deneme)' if sale else 'Satış kapalı', bg=YESIL if name in owned else MOR)
            b.disabled = name in owned or not sale
            b.bind(on_release=lambda _b, n=name, p=price: self.buy(n, p))
            c.add_widget(b)
            v.add_widget(c)
        self.body.add_widget(L(text='Deneme satın alımıdır; gerçek ödeme alınmaz.', color=SOLUK, font_size='11sp', size_hint_y=None, height=dp(30)))




    def buy(self, n, p):


        def yes():
            try:
                with dbopen() as d:
                    d.execute('INSERT INTO kullanici_paketleri(kullanici_adi,paket_adi,fiyat) VALUES(?,?,?)', (App.get_running_app().user, n, p))
                popup('Paket', n + ' hesabına deneme amaçlı tanımlandı. Ödeme alınmadı.')
                self.on_pre_enter()
            except sqlite3.IntegrityError:
                popup('Bilgi', 'Bu pakete zaten sahipsin.')
        confirm('Paket Satın Alma', f'{n} paketini deneme amaçlı hesabına ekleyelim mi? Gerçek para çekilmeyecek.', yes)




    def toggle_sale(self, *_):
        with dbopen() as d:
            r = d.execute("SELECT deger FROM sistem_ayarlar WHERE anahtar='satis_acik'").fetchone()
            new = '0' if r and r[0] == '1' else '1'
            d.execute("UPDATE sistem_ayarlar SET deger=? WHERE anahtar='satis_acik'", (new,))
        self.on_pre_enter()








class Community(Base):
    title = 'Topluluk'




    def on_pre_enter(self, *_):
        self.clear()
        app = App.get_running_app()
        v = self.scrollbox()
        with dbopen() as d:
            groups = d.execute('SELECT id,ad FROM gruplar ORDER BY id').fetchall()
            role, level = d.execute('SELECT rol,seviye FROM kullanicilar WHERE kullanici_adi=?', (app.user,)).fetchone()
        for gid, name in groups:
            c = self.card(name, 'Grup sohbetini aç.')
            b = B(text='Gruba Gir', bg=TURKUAZ)
            b.bind(on_release=lambda _b, i=gid, n=name: self.open_group(i, n))
            c.add_widget(b)
            v.add_widget(c)
        if role == 'Admin' or level in ('Mini-Bilgiler Ustası', 'XP Yöneticisi'):
            b = B(text='Yeni Grup Oluştur')
            b.bind(on_release=self.create_group)
            self.body.add_widget(b)




    def create_group(self, *_):
        app = App.get_running_app()
        role, level = app.user_info()
        with dbopen() as d:
            count = d.execute('SELECT COUNT(*) FROM gruplar WHERE olusturan=?', (app.user,)).fetchone()[0]
        limit = 999 if role == 'Admin' else 1 if level == 'Mini-Bilgiler Ustası' else 3
        if role != 'Admin' and level not in ('Mini-Bilgiler Ustası', 'XP Yöneticisi'):
            popup('Yetki', 'Grup oluşturmak için Mini-Bilgiler Ustası seviyesine ulaşmalısın.')
            return
        if count >= limit:
            popup('Grup sınırı', f'Bu seviyede en fazla {limit} grup oluşturabilirsin.')
            return
        self.input_popup('Yeni Grup', 'Grup adı', lambda n: self.insert_group(n, role, level))




    def insert_group(self, n, role, level):
        if not n.strip():
            return
        try:
            with dbopen() as d:
                d.execute('INSERT INTO gruplar(ad,simge,olusturan,olusturan_rol) VALUES(?,?,?,?)', (n.strip(), '', 'Sistem' if role == 'Admin' else App.get_running_app().user, role if role == 'Admin' else level))
            self.on_pre_enter()
        except sqlite3.IntegrityError:
            popup('Hata', 'Bu grup adı zaten var.')




    def input_popup(self, title, hint, callback, multi=False):
        box = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(8))
        inp = I(hint, multi=multi)
        box.add_widget(inp)
        row = BoxLayout(size_hint_y=None, height=dp(44))
        p = Popup(title=title, content=box, size_hint=(0.9, 0.36))
        ok = B(text='Kaydet')
        ok.bind(on_release=lambda *_: (p.dismiss(), callback(inp.text)))
        row.add_widget(ok)
        box.add_widget(row)
        p.open()




    def open_group(self, gid, name):
        self.manager.get_screen('chat').set_group(gid, name)
        self.go('chat')








class Chat(Base):
    title = 'Grup Sohbeti'




    def set_group(self, gid, name):
        self.gid = gid
        self.title = name
        self.on_pre_enter()




    def on_pre_enter(self, *_):
        self.clear()
        s = ScrollView()
        self.messages = BoxLayout(orientation='vertical', spacing=dp(5), size_hint_y=None)
        self.messages.bind(minimum_height=self.messages.setter('height'))
        s.add_widget(self.messages)
        self.body.add_widget(s)
        self.reload()
        self.entry = I('Mesajını yaz')
        self.body.add_widget(self.entry)
        b = B(text='Mesaj Gönder')
        b.bind(on_release=self.send)
        self.body.add_widget(b)
        if App.get_running_app().user_info()[0] == 'Admin':
            bot = B(text='Bot Mesajı (Admin)', bg=KART_ACIK)
            bot.bind(on_release=self.bot_message)
            self.body.add_widget(bot)




    def reload(self):
        self.messages.clear_widgets()
        with dbopen() as d:
            rows = d.execute('SELECT kullanici_adi,mesaj,tarih FROM mesajlar WHERE grup_id=? ORDER BY id', (self.gid,)).fetchall()
        for n, m, t in rows:
            self.messages.add_widget(L(text=f'{n}: {m}\n{t}', size_hint_y=None, height=dp(52), color=BEYAZ))




    def send(self, *_):
        m = self.entry.text.strip()
        if not m:
            return
        with dbopen() as d:
            d.execute('INSERT INTO mesajlar(grup_id,kullanici_adi,mesaj) VALUES(?,?,?)', (self.gid, App.get_running_app().user, m))
        self.entry.text = ''
        self.reload()




    def bot_message(self, *_):
        with dbopen() as d:
            bot = d.execute('SELECT kullanici_adi FROM kullanicilar WHERE bot=1 ORDER BY RANDOM() LIMIT 1').fetchone()
        if not bot:
            popup('Bot Mesajı', 'Henüz bot hesabı yok.')
            return
        m = random.choice(['Merhaba, nasılsınız?', 'Bugün hangi konuyu konuşalım?', 'Bilim hakkında konuşalım mı?', 'Yeni bilgiler öğrenmek güzel!'])
        with dbopen() as d:
            d.execute('INSERT INTO mesajlar(grup_id,kullanici_adi,mesaj) VALUES(?,?,?)', (self.gid, bot[0], m))
        self.reload()








class Notes(Base):
    title = 'Kişisel Not Defterim'




    def on_pre_enter(self, *_):
        self.clear()
        self.head = I('Not başlığı')
        self.content = I('Not içeriği', multi=True)
        self.body.add_widget(self.head)
        self.body.add_widget(self.content)
        b = B(text='Notu Kaydet')
        b.bind(on_release=self.add)
        self.body.add_widget(b)
        self.list = self.scrollbox()
        self.reload()




    def add(self, *_):
        n, m = (self.head.text.strip(), self.content.text.strip())
        if not n or not m:
            popup('Eksik Bilgi', 'Başlık ve içerik gerekli.')
            return
        with dbopen() as d:
            d.execute('INSERT INTO notlar(kullanici_adi,baslik,icerik) VALUES(?,?,?)', (App.get_running_app().user, n, m))
        self.head.text = ''
        self.content.text = ''
        App.get_running_app().badge('ilk_not', 'Not Tutucu')
        self.reload()




    def reload(self):
        self.list.clear_widgets()
        with dbopen() as d:
            rows = d.execute('SELECT id,baslik,icerik FROM notlar WHERE kullanici_adi=? ORDER BY id DESC', (App.get_running_app().user,)).fetchall()
        for i, n, m in rows:
            c = self.card(n, m)
            row = BoxLayout(size_hint_y=None, height=dp(38), spacing=dp(6))
            a = B(text='Notu Aç', bg=KART_ACIK)
            a.bind(on_release=lambda _b, x=n, y=m: popup(x, y))
            z = B(text='Sil', bg=KIRMIZI)
            z.bind(on_release=lambda _b, x=i: self.delete(x))
            row.add_widget(a)
            row.add_widget(z)
            c.add_widget(row)
            self.list.add_widget(c)




    def delete(self, i):
        with dbopen() as d:
            d.execute('DELETE FROM notlar WHERE id=? AND kullanici_adi=?', (i, App.get_running_app().user))
        self.reload()








class Quiz(Base):
    title = 'Bilgi Yarışması'




    def on_pre_enter(self, *_):
        self.clear()
        self.start_button = B(text='7 Soruluk Yarışmaya Başla')
        self.start_button.bind(on_release=self.start)
        self.body.add_widget(self.start_button)
        self.info = L(text='Doğru cevap başına 5 XP kazanırsın.', color=SOLUK)
        self.body.add_widget(self.info)




    def start(self, *_):
        self.questions = random.sample(SORULAR, 7)
        self.index = 0
        self.correct = 0
        self.render_question()




    def render_question(self):
        self.clear()
        q = self.questions[self.index]
        self.body.add_widget(L(text=f'Soru {self.index + 1}/7\n{q[0]}', bold=True, font_size='18sp', size_hint_y=None, height=dp(100)))
        self.choice = None
        for i, x in enumerate(q[1]):
            b = B(text=x, bg=KART_ACIK)
            b.bind(on_release=lambda _b, j=i: self.answer(j))
            self.body.add_widget(b)
        self.info = L(text='Bir cevap seç.', color=SOLUK)
        self.body.add_widget(self.info)




    def answer(self, j):
        if self.index >= 7:
            return
        if j == self.questions[self.index][2]:
            self.correct += 1
        self.index += 1
        if self.index < 7:
            Clock.schedule_once(lambda *_: self.render_question(), 0.15)
        else:
            app = App.get_running_app()
            reward = self.correct * 5
            with dbopen() as d:
                d.execute('INSERT INTO yarismalar_sonuclari(kullanici_adi,dogru,toplam) VALUES(?,?,7)', (app.user, self.correct))
            if reward:
                app.add_xp(reward)
            app.badge('ilk_yarisma', 'İlk Yarışma')
            self.clear()
            self.body.add_widget(L(text=f'Yarışma tamamlandı!\nDoğru: {self.correct}/7\nKazandığın XP: {reward}', font_size='20sp', halign='center'))
            b = B(text='Keşfet’e Dön')
            b.bind(on_release=lambda *_: self.go('discover'))
            self.body.add_widget(b)








class Discover(Base):
    title = 'Keşfet'




    def on_pre_enter(self, *_):
        self.clear()
        v = self.scrollbox()
        ozellikler = [
            ('Rozet Koleksiyonu', 'badges', 'rozet'),
            ('Bilgi Yarışması', 'quiz', 'kupa'),
            ('Genel XP Sıralaması', 'ranking', 'sirala'),
            ('Haftanın Konusu', 'weekly', 'konu'),
            ('Bilgi Laboratuvarı', 'lab', 'laboratuvar'),
            ('Hesaplar', 'accounts', 'hesap'),
            ('Arkadaşlık İstekleri', 'requests', 'arkadas'),
        ]
        for name, target, rozet in ozellikler:
            row = Card(orientation='horizontal', padding=dp(7), spacing=dp(9),
                       size_hint_y=None, height=dp(62), bg=KART_ACIK)
            row.add_widget(BadgeIcon(kind=rozet, size_hint_x=None, width=dp(48)))
            b = B(text=name, bg=KART_ACIK, size_hint_x=1, height=dp(48))
            b.bind(on_release=lambda _b, n=target: self.go(n))
            row.add_widget(b)
            v.add_widget(row)








class Weekly(Base):
    title = 'Haftanın Konusu'




    def on_pre_enter(self, *_):
        self.clear()
        topics = [('Uzay ve kara delikler', 'Kara delikler, kütle çekiminin çok güçlü olduğu uzay bölgeleridir.'), ('Okyanusların derinlikleri', 'Okyanusların derin bölgelerine güneş ışığı çok az ulaşır.'), ('Yapay zekâ', 'Yapay zekâ, bilgisayarların örüntüleri öğrenerek görev yapmasını sağlayan yöntemler bütünüdür.'), ('Antik uygarlıklar', 'Eski uygarlıklar mimari, matematik ve yazı alanlarında izler bırakmıştır.'), ('Hücrelerin dünyası', 'Hücre, canlıların yapı ve görev bakımından temel birimidir.'), ('Gezegenimiz ve iklim', 'İklim, bir bölgenin uzun yıllar boyunca gözlenen hava koşullarının ortalamasıdır.'), ('Matematiğin gizemi', 'Matematik sayıları, şekilleri, ilişkileri ve değişimi inceler.')]
        week = date.today().isocalendar().week
        name, desc = topics[(date.today().year * 53 + week) % len(topics)]
        self.body.add_widget(self.card(name, desc))
        b = B(text='Bu Konuyu İnceledim (+5 XP)')
        b.bind(on_release=self.claim)
        self.body.add_widget(b)




    def claim(self, *_):
        app = App.get_running_app()
        app.add_xp(5)
        app.badge('haftalik_konu', 'Meraklı Kaşif')
        popup('XP', '+5 XP kazandın!')








class Lab(Base):
    title = 'Bilgi Laboratuvarı'




    def on_pre_enter(self, *_):
        self.clear()
        hero = Card(orientation='horizontal', padding=dp(12), spacing=dp(12),
                    size_hint_y=None, height=dp(112), bg=PANEL)
        art = BoxLayout(orientation='vertical', size_hint_x=None, width=dp(82),
                        padding=dp(5))
        art.add_widget(L(text='LAB', font_size='23sp', bold=True, color=TURKUAZ, halign='center'))
        hero.add_widget(art)
        hero_text = BoxLayout(orientation='vertical', spacing=dp(3))
        hero_text.add_widget(L(text='KEŞİF VE DENEY ALANI', color=TURKUAZ, bold=True, font_size='13sp'))
        hero_text.add_widget(L(text='Merak et. Hesapla. Yeni şeyler keşfet.', color=BEYAZ, font_size='12sp'))
        hero.add_widget(hero_text)
        self.body.add_widget(hero)
        self.entry = I('Örnek: (12 + 8) * 3')
        self.body.add_widget(L(text='Matematik Hesaplayıcı', bold=True))
        self.body.add_widget(self.entry)
        self.result = L(text='Sonuç burada görünür.', color=SOLUK)
        self.body.add_widget(self.result)
        b = B(text='Hesapla')
        b.bind(on_release=self.calculate)
        self.body.add_widget(b)
        n = B(text='Kişisel Not Defterim', bg=KART_ACIK)
        n.bind(on_release=lambda *_: self.go('notes'))
        self.body.add_widget(n)




    def calculate(self, *_):
        ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow, ast.UAdd: operator.pos, ast.USub: operator.neg}


        def ev(node):
            if isinstance(node, ast.Expression):
                return ev(node.body)
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value
            if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
                return ops[type(node.op)](ev(node.operand))
            if isinstance(node, ast.BinOp) and type(node.op) in ops:
                a, b = (ev(node.left), ev(node.right))
                if isinstance(node.op, ast.Pow) and abs(b) > 8:
                    raise ValueError('Üs değeri en fazla 8 olabilir.')
                x = ops[type(node.op)](a, b)
                if abs(x) > 10 ** 15:
                    raise ValueError('Sonuç çok büyük.')
                return x
            raise ValueError('Yalnızca sayılar ve +, -, *, /, //, %, ** işlemleri kullanılabilir.')
        try:
            x = ev(ast.parse(self.entry.text, mode='eval'))
            self.result.text = f'Sonuç: {x}'
            self.result.color = TURKUAZ
            App.get_running_app().badge('laboratuvar', 'Laboratuvar Araştırmacısı')
        except Exception as e:
            self.result.text = str(e)
            self.result.color = KIRMIZI








class Badges(Base):
    title = 'Rozet Koleksiyonum'




    def on_pre_enter(self, *_):
        self.clear()
        v = self.scrollbox()
        with dbopen() as d:
            rows = d.execute('SELECT rozet_adi,tarih FROM rozetler WHERE kullanici_adi=? ORDER BY id DESC', (App.get_running_app().user,)).fetchall()
        if not rows:
            v.add_widget(L(text='Henüz rozet kazanmadın.', color=SOLUK, size_hint_y=None, height=dp(45)))
        for n, t in rows:
            v.add_widget(self.card(n, t))








class Ranking(Base):
    title = 'Genel XP Sıralaması'




    def on_pre_enter(self, *_):
        self.clear()
        v = self.scrollbox()
        app = App.get_running_app()
        with dbopen() as d:
            rows = d.execute('SELECT kullanici_adi,xp,seviye FROM kullanicilar WHERE COALESCE(bot,0)=0 ORDER BY xp DESC,kullanici_adi COLLATE NOCASE').fetchall()
        for i, (n, x, l) in enumerate(rows, 1):
            v.add_widget(self.card(f'{i}. {n}', f'{x} XP • {l}' + ('  ← SEN' if n == app.user else '')))








class Accounts(Base):
    title = 'Hesaplar'




    def on_pre_enter(self, *_):
        self.clear()
        v = self.scrollbox()
        with dbopen() as d:
            self.people = d.execute('SELECT kullanici_adi,xp,seviye,rol FROM kullanicilar WHERE COALESCE(bot,0)=0 AND kullanici_adi<>? ORDER BY kullanici_adi', (App.get_running_app().user,)).fetchall()
        for n, x, l, r in self.people:
            c = self.card(n, f'{l} • {x} XP • {r}')
            b = B(text='Profili Aç')
            b.bind(on_release=lambda _b, u=n: self.manager.get_screen('friendprofile').show_user(u) or self.go('friendprofile'))
            c.add_widget(b)
            v.add_widget(c)
        b = B(text='Arkadaşlık İstekleri', bg=KART_ACIK)
        b.bind(on_release=lambda *_: self.go('requests'))
        self.body.add_widget(b)








class FriendProfile(Base):
    title = 'Kullanıcı Profili'




    def show_user(self, n):
        self.person = n
        self.on_pre_enter()




    def on_pre_enter(self, *_):
        self.clear()
        n = getattr(self, 'person', '')
        with dbopen() as d:
            row = d.execute('SELECT xp,seviye,rol FROM kullanicilar WHERE kullanici_adi=? AND COALESCE(bot,0)=0', (n,)).fetchone()
            exists = d.execute('SELECT 1 FROM arkadaslar WHERE (kullanici1=? AND kullanici2=?) OR (kullanici1=? AND kullanici2=?)', (App.get_running_app().user, n, n, App.get_running_app().user)).fetchone()
            sent = d.execute('SELECT durum FROM arkadaslik_istekleri WHERE gonderen=? AND alici=?', (App.get_running_app().user, n)).fetchone()
            incoming = d.execute("SELECT id FROM arkadaslik_istekleri WHERE gonderen=? AND alici=? AND durum='Bekliyor'", (n, App.get_running_app().user)).fetchone()
        if not row:
            return
        self.body.add_widget(self.card(n, f'{row[1]} • {row[0]} XP • {row[2]}'))
        if exists:
            self.body.add_widget(L(text='Bu kullanıcı arkadaş listende.', color=YESIL))
        elif incoming:
            self.body.add_widget(L(text='Bu kullanıcı sana istek gönderdi. İstekler ekranından kabul edebilirsin.', color=SOLUK))
        elif sent and sent[0] == 'Bekliyor':
            self.body.add_widget(L(text='Arkadaşlık isteği gönderilmiş.', color=SOLUK))
        else:
            b = B(text='Arkadaşlık İsteği Gönder')
            b.bind(on_release=lambda *_: self.send(n))
            self.body.add_widget(b)




    def send(self, n):
        try:
            with dbopen() as d:
                d.execute("INSERT INTO arkadaslik_istekleri(gonderen,alici,durum) VALUES(?,?,'Bekliyor')", (App.get_running_app().user, n))
            popup('İstek', 'Arkadaşlık isteği gönderildi.')
            self.on_pre_enter()
        except sqlite3.IntegrityError:
            popup('İstek', 'Bu kişiye daha önce istek gönderilmiş.')








class Requests(Base):
    title = 'Arkadaşlık İstekleri'




    def on_pre_enter(self, *_):
        self.clear()
        v = self.scrollbox()
        app = App.get_running_app()
        with dbopen() as d:
            self.incoming = d.execute("SELECT id,gonderen FROM arkadaslik_istekleri WHERE alici=? AND durum='Bekliyor' ORDER BY id DESC", (app.user,)).fetchall()
            out = d.execute('SELECT alici,durum FROM arkadaslik_istekleri WHERE gonderen=? ORDER BY id DESC', (app.user,)).fetchall()
        v.add_widget(L(text='GELEN İSTEKLER', bold=True, size_hint_y=None, height=dp(30)))
        for rid, n in self.incoming:
            c = self.card(n, 'Arkadaşlık isteği gönderdi.')
            row = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(5))
            a = B(text='Kabul Et', bg=YESIL)
            a.bind(on_release=lambda _b, i=rid, u=n: self.respond(i, u, True))
            b = B(text='Reddet', bg=KIRMIZI)
            b.bind(on_release=lambda _b, i=rid, u=n: self.respond(i, u, False))
            row.add_widget(a)
            row.add_widget(b)
            c.add_widget(row)
            v.add_widget(c)
        if not self.incoming:
            v.add_widget(L(text='Bekleyen istek yok.', color=SOLUK, size_hint_y=None, height=dp(30)))
        v.add_widget(L(text='GÖNDERİLEN İSTEKLER', bold=True, size_hint_y=None, height=dp(30)))
        for n, s in out:
            v.add_widget(self.card(n, s))




    def respond(self, rid, n, yes):
        app = App.get_running_app()
        with dbopen() as d:
            cur = d.execute("UPDATE arkadaslik_istekleri SET durum=? WHERE id=? AND alici=? AND durum='Bekliyor'", ('Kabul' if yes else 'Reddedildi', rid, app.user))
            updated = cur.rowcount
            if yes and updated:
                a, b = sorted([app.user, n])
                d.execute('INSERT OR IGNORE INTO arkadaslar(kullanici1,kullanici2) VALUES(?,?)', (a, b))
        self.on_pre_enter()
        if not updated:
            popup('Arkadaşlık', 'Bu istek artık beklemede değil. İstek listesini yeniledim.')
            return
        popup('Arkadaşlık', f'{n} artık arkadaş listende.' if yes else 'İstek reddedildi.')








class Friends(Base):
    title = 'Arkadaşlarım'




    def on_pre_enter(self, *_):
        self.clear()
        v = self.scrollbox()
        app = App.get_running_app()
        with dbopen() as d:
            rows = d.execute('SELECT u.kullanici_adi,u.xp,u.seviye FROM arkadaslar a JOIN kullanicilar u ON u.kullanici_adi=CASE WHEN a.kullanici1=? THEN a.kullanici2 ELSE a.kullanici1 END WHERE (a.kullanici1=? OR a.kullanici2=?) AND COALESCE(u.bot,0)=0 ORDER BY u.kullanici_adi', (app.user, app.user, app.user)).fetchall()
        for n, x, l in rows:
            c = self.card(n, f'{l} • {x} XP')
            b = B(text='Profili Gör')
            b.bind(on_release=lambda _b, u=n: self.open_profile(u))
            c.add_widget(b)
            v.add_widget(c)
        if not rows:
            v.add_widget(L(text='Henüz arkadaşın yok.', color=SOLUK))
        b = B(text='Hesapları Keşfet', bg=KART_ACIK)
        b.bind(on_release=lambda *_: self.go('accounts'))
        self.body.add_widget(b)




    def open_profile(self, n):
        self.manager.get_screen('friendprofile').show_user(n)
        self.go('friendprofile')








class Admin(Base):
    title = 'Yönetici Paneli'




    def on_pre_enter(self, *_):
        self.clear()
        app = App.get_running_app()
        if app.user_info()[0] != 'Admin':
            self.body.add_widget(L(text='Bu alana erişim yetkin yok.', color=KIRMIZI))
            return
        v = self.scrollbox()
        with dbopen() as d:
            self.accounts = d.execute('SELECT kullanici_adi,xp,seviye,rol FROM kullanicilar ORDER BY kullanici_adi').fetchall()
            groups = d.execute('SELECT id,ad FROM gruplar ORDER BY ad').fetchall()
            logs = d.execute('SELECT admin,islem,hedef,tarih FROM islem_kayitlari ORDER BY id DESC LIMIT 100').fetchall()
        heading = L(text='YÖNETİCİ ARAÇLARI', bold=True, color=TURKUAZ, size_hint_y=None, height=dp(32))
        v.add_widget(heading)
        v.add_widget(L(text='Bir hesabın kartına normal şekilde dokun. Açılan pencereden hesabı silme işlemini başlatabilirsin.', color=SOLUK, size_hint_y=None, height=dp(48)))
        create_group = B(text='Yönetici Olarak Grup Oluştur', bg=MOR)
        create_group.bind(on_release=self.admin_create_group)
        v.add_widget(create_group)
        create_bot = B(text='Bot Hesabı Oluştur', bg=KART_ACIK)
        create_bot.bind(on_release=self.create_bot_account)
        v.add_widget(create_bot)
        bot_message = B(text='Bot Mesajı Gönder', bg=TURKUAZ)
        bot_message.bind(on_release=self.admin_bot_message)
        v.add_widget(bot_message)
        for n, x, l, r in self.accounts:
            if n != app.user:
                c = B(
                    text=f'{n}\n{l} • {x} XP • {r}',
                    bg=KART,
                    height=dp(76),
                    halign='left'
                )
                c.bind(on_release=lambda _b, u=n: self.show_account_actions(u))
            else:
                c = self.card(n, f'{l} • {x} XP • {r} • Aktif yönetici hesabın')
            v.add_widget(c)
        v.add_widget(L(text='GRUP YÖNETİMİ', bold=True, size_hint_y=None, height=dp(32)))
        for gid, n in groups:
            b = B(text='Grubu Sil: ' + n, bg=KART_ACIK)
            b.bind(on_release=lambda _b, i=gid, u=n: confirm('Grup Sil', u + ' ve mesajları silinsin mi?', lambda: self.delete_group(i, u)))
            v.add_widget(b)
        v.add_widget(L(text='SON İŞLEM KAYITLARI', bold=True, size_hint_y=None, height=dp(32)))
        for row in logs:
            v.add_widget(L(text=' | '.join((str(x) for x in row)), color=SOLUK, font_size='11sp', size_hint_y=None, height=dp(45)))




    def show_account_actions(self, username):
        app = App.get_running_app()
        if app.user_info()[0] != 'Admin':
            popup('Yetki', 'Bu işlem yalnızca yönetici tarafından yapılabilir.')
            return
        if username == app.user:
            popup('Hesap', 'Giriş yaptığın yönetici hesabı bu panelden silinemez.')
            return
        box = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(10))
        box.add_widget(L(text=username + ' hesabı için işlem', halign='center'))
        delete_button = B(text='Hesabı Sil', bg=KIRMIZI)
        close_button = B(text='Kapat', bg=KART_ACIK)
        box.add_widget(delete_button)
        box.add_widget(close_button)
        action_popup = Popup(
            title='Hesap İşlemleri',
            content=box,
            size_hint=(0.86, 0.34)
        )
        close_button.bind(on_release=action_popup.dismiss)
        delete_button.bind(
            on_release=lambda *_: (
                action_popup.dismiss(),
                confirm(
                    'Hesap kalıcı olarak silinsin mi?',
                    username + ' hesabı, profil bilgileri ve ilişkili uygulama verileri kalıcı olarak silinecek. Bu işlem geri alınamaz. Devam etmek istiyor musun?',
                    lambda: self.delete_user(username)
                )
            )
        )
        action_popup.open()




    def admin_create_group(self, *_):
        if App.get_running_app().user_info()[0] != 'Admin':
            popup('Yetki', 'Bu işlem yalnızca yönetici tarafından yapılabilir.')
            return
        box = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(8))
        name = I('Grup adı')
        symbol = I('Grup simgesi (isteğe bağlı)')
        box.add_widget(name)
        box.add_widget(symbol)
        p = Popup(title='Yeni Grup Oluştur', content=box, size_hint=(0.9, 0.38))
        save = B(text='Grubu Oluştur', bg=MOR)
        save.bind(on_release=lambda *_: self._save_admin_group(name.text, symbol.text, p))
        box.add_widget(save)
        p.open()




    def _save_admin_group(self, name, symbol, popup_window):
        name = name.strip()
        if len(name) < 2:
            popup('Grup adı', 'Grup adı en az 2 karakter olmalı.')
            return
        app = App.get_running_app()
        try:
            with dbopen() as d:
                d.execute('INSERT INTO gruplar(ad,simge,olusturan,olusturan_rol) VALUES(?,?,?,?)', (name, symbol.strip(), app.user, 'Admin'))
                d.execute('INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)', (app.user, 'Grup oluşturuldu', name))
            popup_window.dismiss()
            self.on_pre_enter()
            popup('Grup', 'Yeni grup oluşturuldu.')
        except sqlite3.IntegrityError:
            popup('Grup', 'Bu isimde bir grup zaten var.')




    def create_bot_account(self, *_):
        if App.get_running_app().user_info()[0] != 'Admin':
            popup('Yetki', 'Bot hesabı yalnızca Admin tarafından oluşturulabilir.')
            return
        box = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(8))
        username = I('Bot kullanıcı adı')
        box.add_widget(username)
        p = Popup(title='Bot Hesabı Oluştur', content=box, size_hint=(0.9, 0.32))
        save = B(text='Botu Oluştur', bg=MOR)
        save.bind(on_release=lambda *_: self._save_bot_account(username.text, p))
        box.add_widget(save)
        p.open()




    def _save_bot_account(self, username, popup_window):
        username = username.strip()
        if len(username) < 3:
            popup('Bot hesabı', 'Bot adı en az 3 karakter olmalı.')
            return
        app = App.get_running_app()
        salt = secrets.token_hex(16)
        bot_password = secrets.token_urlsafe(24)
        try:
            with dbopen() as d:
                d.execute('INSERT INTO kullanicilar(kullanici_adi,tuz,sifre_ozeti,rol,bot) VALUES(?,?,?,?,1)', (username, salt, hash_pw(bot_password, salt), 'Bot'))
                d.execute('INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)', (app.user, 'Bot hesabı oluşturuldu', username))
            popup_window.dismiss()
            self.on_pre_enter()
            popup('Bot Hesabı', username + ' oluşturuldu. Bot hesabı normal giriş yapamaz; yönetici bot mesajı gönderebilir.')
        except sqlite3.IntegrityError:
            popup('Bot Hesabı', 'Bu kullanıcı adı zaten kullanılıyor.')




    def admin_bot_message(self, *_):
        if App.get_running_app().user_info()[0] != 'Admin':
            popup('Yetki', 'Bot mesajı yalnızca Admin tarafından gönderilebilir.')
            return
        with dbopen() as d:
            groups = d.execute('SELECT id,ad FROM gruplar ORDER BY ad').fetchall()
            bots = d.execute('SELECT kullanici_adi FROM kullanicilar WHERE bot=1 ORDER BY kullanici_adi').fetchall()
        if not groups:
            popup('Bot Mesajı', 'Önce bir grup oluşturmalısın.')
            return
        if not bots:
            popup('Bot Mesajı', 'Veritabanında bot hesabı yok. Önce bot hesabı oluşturulmalı.')
            return
        box = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(8))
        group_input = I('Grup ID: ' + ', '.join(f'{i}={n}' for i, n in groups))
        bot_input = I('Bot kullanıcı adı: ' + ', '.join(x[0] for x in bots))
        message_input = I('Bot mesajı', multi=True)
        box.add_widget(group_input)
        box.add_widget(bot_input)
        box.add_widget(message_input)
        p = Popup(title='Bot Mesajı Gönder', content=box, size_hint=(0.94, 0.62))
        send = B(text='Mesajı Gönder', bg=TURKUAZ)
        send.bind(on_release=lambda *_: self._send_admin_bot(group_input.text, bot_input.text, message_input.text, groups, bots, p))
        box.add_widget(send)
        p.open()




    def _send_admin_bot(self, group_text, bot_text, message, groups, bots, popup_window):
        try:
            gid = int(group_text.strip())
        except ValueError:
            popup('Grup', 'Grup alanına listede görünen grup numarasını yaz.')
            return
        bot_name = bot_text.strip()
        message = message.strip()
        if gid not in [g[0] for g in groups] or bot_name not in [b[0] for b in bots] or not message:
            popup('Eksik bilgi', 'Geçerli grup, bot adı ve mesaj girmelisin.')
            return
        app = App.get_running_app()
        with dbopen() as d:
            d.execute('INSERT INTO mesajlar(grup_id,kullanici_adi,mesaj) VALUES(?,?,?)', (gid, bot_name, message))
            d.execute('INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)', (app.user, 'Bot mesajı gönderildi', bot_name + ' / grup ' + str(gid)))
        popup_window.dismiss()
        popup('Bot Mesajı', 'Mesaj seçtiğin gruba gönderildi.')




    def change_role(self, username, current_role):
        if App.get_running_app().user_info()[0] != 'Admin':
            popup('Yetki', 'Bu işlem yalnızca yönetici tarafından yapılabilir.')
            return
        new_role = 'Kullanıcı' if current_role == 'Admin' else 'Admin'


        def apply():
            with dbopen() as d:
                d.execute('UPDATE kullanicilar SET rol=? WHERE kullanici_adi=?', (new_role, username))
                d.execute('INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)', (App.get_running_app().user, 'Yetki değiştirildi: ' + new_role, username))
            self.on_pre_enter()
            popup('Yönetici', username + ' hesabının yetkisi güncellendi.')
        confirm('Yetki Değiştir', username + ' hesabı ' + new_role + ' olsun mu?', apply)




    def edit_xp(self, username):
        box = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(8))
        field = I('Yeni toplam XP', input_filter='int')
        box.add_widget(field)
        p = Popup(title=username + ' — XP Düzenle', content=box, size_hint=(0.88, 0.32))
        save = B(text='Kaydet')
        save.bind(on_release=lambda *_: self.save_xp(username, field.text, p))
        box.add_widget(save)
        p.open()




    def save_xp(self, username, value, popup_window):
        try:
            xp = int(value)
            if xp < 0 or xp > 10000000:
                raise ValueError
        except ValueError:
            popup('Geçersiz XP', '0 ile 10.000.000 arasında tam sayı gir.')
            return
        with dbopen() as d:
            d.execute('UPDATE kullanicilar SET xp=?,seviye=? WHERE kullanici_adi=?', (xp, level_for(xp), username))
            d.execute('INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)', (App.get_running_app().user, 'XP güncellendi: ' + str(xp), username))
        popup_window.dismiss()
        self.on_pre_enter()
        popup('XP', username + ' hesabının XP değeri güncellendi.')




    def delete_user(self, n):
        app = App.get_running_app()
        if app.user_info()[0] != 'Admin':
            popup('Yetki', 'Hesap silme işlemini yalnızca Admin yapabilir.')
            return
        if n == app.user:
            popup('Hesap silme', 'Giriş yaptığın yönetici hesabını bu panelden silemezsin.')
            return
        photo_path = None
        try:
            with dbopen() as d:
                account = d.execute(
                    'SELECT fotograf FROM kullanicilar WHERE kullanici_adi=?', (n,)
                ).fetchone()
                if not account:
                    popup('Hesap bulunamadı', 'Silinecek hesap artık veritabanında bulunmuyor.')
                    self.on_pre_enter()
                    return
                photo_path = account[0]
                for table, column in [
                    ('mesajlar', 'kullanici_adi'),
                    ('ayarlar', 'kullanici_adi'),
                    ('kullanici_paketleri', 'kullanici_adi'),
                    ('profil_ozellikleri', 'kullanici_adi'),
                    ('rozetler', 'kullanici_adi'),
                    ('yarismalar_sonuclari', 'kullanici_adi'),
                    ('notlar', 'kullanici_adi'),
                    ('arkadaslik_istekleri', 'gonderen'),
                    ('arkadaslik_istekleri', 'alici'),
                ]:
                    columns = {row[1] for row in d.execute(f'PRAGMA table_info({table})')}
                    if column in columns:
                        d.execute(f'DELETE FROM {table} WHERE {column}=?', (n,))
                friend_columns = {row[1] for row in d.execute('PRAGMA table_info(arkadaslar)')}
                for column in ('kullanici1', 'kullanici2'):
                    if column in friend_columns:
                        d.execute(f'DELETE FROM arkadaslar WHERE {column}=?', (n,))
                d.execute('DELETE FROM gruplar WHERE olusturan=?', (n,))
                d.execute('DELETE FROM kullanicilar WHERE kullanici_adi=?', (n,))
                d.execute(
                    'INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)',
                    (app.user, 'Hesap silindi', n)
                )
            if photo_path:
                try:
                    if os.path.isfile(photo_path):
                        os.remove(photo_path)
                except OSError:
                    pass
            self.on_pre_enter()
            popup('Hesap silindi', n + ' hesabı ve ilişkili uygulama verileri silindi.')
        except sqlite3.Error as error:
            popup('Silme hatası', 'Hesap silinemedi: ' + str(error))




    def delete_group(self, i, n):
        with dbopen() as d:
            d.execute('DELETE FROM mesajlar WHERE grup_id=?', (i,))
            d.execute('DELETE FROM gruplar WHERE id=?', (i,))
            d.execute('INSERT INTO islem_kayitlari(admin,islem,hedef) VALUES(?,?,?)', (App.get_running_app().user, 'Grup silindi', n))
        self.on_pre_enter()
# ============================================================
# UYGULAMA BAŞLANGICI VE OTURUM YÖNETİMİ
# ============================================================








class MiniBilgilerApp(App):
    title = 'Mini-Bilgiler'




    def build(self):
        init_db()
        self.user = ''
        self.media_dir = os.path.join(self.user_data_dir, 'profil_fotograflari')
        os.makedirs(self.media_dir, exist_ok=True)
        Window.clearcolor = ARKA
        self.sm = ScreenManager(transition=FadeTransition(duration=0.12))
        screens = [Login(name='login'), Home(name='home'), Facts(name='facts'), Community(name='community'), Chat(name='chat'), Profile(name='profile'), Packages(name='packages'), Quiz(name='quiz'), Friends(name='friends'), Notes(name='notes'), Discover(name='discover'), Weekly(name='weekly'), Lab(name='lab'), Badges(name='badges'), Ranking(name='ranking'), Accounts(name='accounts'), FriendProfile(name='friendprofile'), Requests(name='requests'), Admin(name='admin')]
        for s in screens:
            self.sm.add_widget(s)
        return self.sm




    def login_user(self, n):
        self.user = n
        self.apply_saved_background()
        self.sm.current = 'home'




    def set_background_image(self, path):
        if not path or not os.path.isfile(path):
            popup('Arka Plan', 'Seçilen fotoğraf bulunamadı.')
            return
        self.current_background_image = path
        self.current_background = ARKA
        self.apply_background_to_screens()




    def apply_background_to_screens(self):
        path = getattr(self, 'current_background_image', None)
        for screen in self.sm.screens:
            if isinstance(screen, Base):
                if path and os.path.isfile(path):
                    try:
                        screen.photo_rect.texture = Image(source=path).texture
                        screen.photo_color.a = 0.28
                    except Exception:
                        screen.photo_color.a = 0
                else:
                    screen.photo_rect.texture = None
                    screen.photo_color.a = 0
                screen.bg.rgba = getattr(self, 'current_background', ARKA)
        Window.clearcolor = getattr(self, 'current_background', ARKA)




    def set_background(self, color):
        self.current_background_image = None
        self.current_background = color
        with dbopen() as d:
            hex_color = '#%02X%02X%02X' % tuple(int(max(0, min(1, c)) * 255) for c in color[:3])
            d.execute('INSERT OR REPLACE INTO ayarlar(kullanici_adi,arka_plan) VALUES(?,?)', (self.user, hex_color))
        self.apply_background_to_screens()




    def apply_saved_background(self):
        self.current_background = ARKA
        self.current_background_image = None
        if self.user:
            with dbopen() as d:
                row = d.execute('SELECT arka_plan FROM ayarlar WHERE kullanici_adi=?', (self.user,)).fetchone()
            if row and row[0]:
                value = row[0]
                if value.startswith('#') and len(value) in (7, 9):
                    try:
                        raw = value.lstrip('#')[:6]
                        rgb = tuple(int(raw[i:i+2], 16) / 255 for i in (0, 2, 4))
                        self.current_background = (*rgb, 1)
                    except ValueError:
                        pass
                elif os.path.isfile(value):
                    self.current_background_image = value
        self.apply_background_to_screens()




    def logout(self):
        self.user = ''
        self.sm.current = 'login'




    def user_info(self):
        with dbopen() as d:
            return d.execute('SELECT rol,seviye FROM kullanicilar WHERE kullanici_adi=?', (self.user,)).fetchone() or ('Kullanıcı', 'Yeni Kaşif')




    def add_xp(self, amount):
        with dbopen() as d:
            d.execute('UPDATE kullanicilar SET xp=xp+? WHERE kullanici_adi=?', (amount, self.user))
            x = d.execute('SELECT xp FROM kullanicilar WHERE kullanici_adi=?', (self.user,)).fetchone()[0]
            d.execute('UPDATE kullanicilar SET seviye=? WHERE kullanici_adi=?', (level_for(x), self.user))
        if x >= 5:
            self.badge('ilk_xp', 'İlk Adım')
        if x >= 100:
            self.badge('bilgi_ustasi', 'Bilgi Biriktiricisi')




    def badge(self, code, name):
        if not self.user:
            return
        with dbopen() as d:
            c = d.execute('INSERT OR IGNORE INTO rozetler(kullanici_adi,rozet_kodu,rozet_adi) VALUES(?,?,?)', (self.user, code, name))
        if c.rowcount:
            popup('Yeni Rozet', name + ' rozetini kazandın!')




    def has_pack(self, p):
        with dbopen() as d:
            rows = [r[0] for r in d.execute('SELECT paket_adi FROM kullanici_paketleri WHERE kullanici_adi=?', (self.user,))]
        rank = {'Premium': 1, 'Pro': 2, 'Duo': 3}
        return any((rank.get(x, 0) >= rank[p] for x in rows))




    def delete_account(self):
        with dbopen() as d:
            for t, c in [('mesajlar', 'kullanici_adi'), ('ayarlar', 'kullanici_adi'), ('kullanici_paketleri', 'kullanici_adi'), ('profil_ozellikleri', 'kullanici_adi'), ('rozetler', 'kullanici_adi'), ('yarismalar_sonuclari', 'kullanici_adi'), ('notlar', 'kullanici_adi')]:
                d.execute(f'DELETE FROM {t} WHERE {c}=?', (self.user,))
            d.execute('DELETE FROM arkadaslik_istekleri WHERE gonderen=? OR alici=?', (self.user, self.user))
            d.execute('DELETE FROM arkadaslar WHERE kullanici1=? OR kullanici2=?', (self.user, self.user))
            d.execute('DELETE FROM gruplar WHERE olusturan=?', (self.user,))
            d.execute('DELETE FROM kullanicilar WHERE kullanici_adi=?', (self.user,))
        self.logout()
        popup('Hesap', 'Hesabın silindi.')




    def file_popup(self, callback):
        if platform == 'android':
            try:
                from plyer import filechooser
                filechooser.open_file(
                    on_selection=lambda selection: callback(selection[0] if selection else None),
                    filters=['*.png', '*.jpg', '*.jpeg', '*.webp']
                )
                return
            except Exception as error:
                popup('Fotoğraf seçilemedi', 'Android dosya seçicisi açılamadı: ' + str(error))
                return

        box = BoxLayout(orientation='vertical', spacing=dp(6))
        start_path = '/storage/emulated/0/Download'
        if not os.path.isdir(start_path):
            start_path = '/storage/emulated/0'
        if not os.path.isdir(start_path):
            start_path = str(Path.home())
        chooser = FileChooserListView(path=start_path, filters=['*.png', '*.jpg', '*.jpeg', '*.webp'])
        box.add_widget(chooser)
        row = BoxLayout(size_hint_y=None, height=dp(45), spacing=dp(6))
        p = Popup(title='Fotoğraf seç', content=box, size_hint=(0.95, 0.85))
        ok = B(text='Seç')
        cancel = B(text='İptal', bg=KART_ACIK)
        row.add_widget(ok)
        row.add_widget(cancel)
        box.add_widget(row)
        ok.bind(on_release=lambda *_: (p.dismiss(), callback(chooser.selection[0] if chooser.selection else None)))
        cancel.bind(on_release=p.dismiss)
        p.open()
if __name__ == '__main__':
    MiniBilgilerApp().run()
