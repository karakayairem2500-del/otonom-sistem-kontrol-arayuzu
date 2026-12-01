# Otonom Sistem Kamera Akışı ve Görev Takip Arayüzü (GUI)

Python, Tkinter ve OpenCV kullanılarak geliştirilmiş; gerçek zamanlı kamera görüntüsü aktarımı ile sıralı otonom görev adımlarının durum takibini tek ekranda birleştiren masaüstü kontrol arayüzü.

## Özellikler
- OpenCV ve Pillow entegrasyonu ile düşük gecikmeli canlı kamera akışı
- Sıralı görev yürütme ve anlık durum bildirimi (10 aşamalı görev döngüsü)
- Pencere kapatıldığında kamera kaynağını güvenli şekilde serbest bırakma

## Kullanılan Teknolojiler
- **Dil:** Python 3
- **Arayüz:** Tkinter
- **Görüntü İşleme:** OpenCV, Pillow (PIL)

## Kurulum ve Çalıştırma
```bash
git clone [https://github.com/karakayairem2500-del/otonom-sistem-kontrol-arayuzu.git](https://github.com/karakayairem2500-del/otonom-sistem-kontrol-arayuzu.git)
cd otonom-sistem-kontrol-arayuzu
pip install -r requirements.txt
python kontrol_paneli.py
