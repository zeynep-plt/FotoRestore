# 📸 FotoRestore – Eski Fotoğraf Restorasyon ve Görüntü İyileştirme Sistemi

## 📌 Proje Hakkında

FotoRestore, eski, yıpranmış veya görüntü kalitesi düşük fotoğrafların dijital ortamda iyileştirilmesini amaçlayan Python tabanlı bir görüntü işleme projesidir.

Proje, OpenCV ve NumPy gibi görüntü işleme teknolojilerinden yararlanarak kullanıcıların fotoğrafları üzerinde farklı düzenleme ve iyileştirme işlemleri gerçekleştirmesine olanak tanır. Streamlit kullanılarak geliştirilen arayüz sayesinde işlemler kolay ve anlaşılır bir şekilde gerçekleştirilebilir.

## ✨ Projenin Özellikleri

- **Fotoğraf Yükleme:** JPG, JPEG ve PNG formatlarında fotoğraf yükleme.
- **Fotoğraf İyileştirme:** Parlaklık, kontrast, doygunluk ve keskinlik ayarları.
- **Görüntü İşleme:** Fotoğraflara farklı görüntü işleme tekniklerinin uygulanması.
- **Çizik ve Leke Azaltma:** Eski fotoğraflardaki çiziklerin ve küçük hasarların azaltılması.
- **Filtreler:** Siyah beyaz, sepya ve vintage efektleri.
- **Özel Efektler:** Glow, Vignette, Film Grain, Light Leak, Glitch, Chromatic Aberration, Bloom ve Noise efektleri.
- **Fotoğraf Düzenleme:** Döndürme ve yatay/dikey çevirme işlemleri.
- **Yüz Algılama:** Fotoğraflardaki yüzlerin tespit edilmesi.
- **Fotoğraf Karşılaştırma:** Orijinal ve düzenlenmiş fotoğrafların karşılaştırılması.
- **İndirme:** Düzenlenen fotoğrafları PNG formatında kaydetme.

## 🛠️ Kullanılan Teknolojiler

- Python
- OpenCV
- NumPy
- Streamlit
- Matplotlib
- Pillow

## ⚙️ Kurulum

Projeyi bilgisayarınıza indirdikten sonra proje klasörüne gidin.

Gerekli kütüphaneleri yükleyin:

```bash
pip install streamlit opencv-python numpy matplotlib pillow
```

Uygulamayı başlatmak için:

```bash
streamlit run app.py
```

Uygulama tarayıcıda otomatik açılmazsa aşağıdaki adres kullanılabilir:

```text
http://localhost:8501
```

## 📂 Proje Dosyaları

```text
FotoRestore/
│
├── app.py
├── FotoRestore_Main.ipynb
└── README.md
```

## 🎯 Projenin Amacı

FotoRestore projesinin temel amacı, dijital görüntü işleme tekniklerini kullanarak eski ve hasarlı fotoğrafların görsel kalitesini artırmak ve fotoğraf restorasyonu işlemlerini kullanıcılar için erişilebilir hâle getirmektir.

## 👩‍💻 Geliştirici

**Zeynep**

Python ve görüntü işleme teknolojileri kullanılarak geliştirilmiştir.
