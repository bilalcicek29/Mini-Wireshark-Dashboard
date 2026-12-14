# Traffic Radar

Python ve Flask ile yapılmış, bilgisayarındaki aktif ağ bağlantılarını izleyen ve tarayıcıda koyu temalı canlı panelde gösteren ağ izleme aracı.

## Özellikler
- **Canlı Bağlantı Takibi:** Aktif ağ bağlantılarını okur ve her hedef IP'nin kaç kez görüldüğünü sayar.
- **IP Konum ve Kurum Bilgisi:** `ip-api.com` üzerinden ülke ve kurum bilgisini çeker, aynı IP için tekrar istek atmamak adına önbellekte (cache) tutar.
- **Yerel / Özel IP Ayrımı:** Yerel ağ (`LAN` / `Local`) adresleriyle dış internet IP'lerini ayırır.
- **Otomatik Yenilenen Web Paneli:** Tarayıcıdaki tabloyu her 2 saniyede bir günceller.

## Ekran Görüntüsü
![Traffic Radar Paneli](ekran-goruntusu/image.png)

## Proje Yapısı
```text
traffic-radar/
├── app.py
├── geo_helper.py
├── sniffer.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```

## Kurulum
Proje klasöründe terminal açıp gerekli paketleri kur:

```bash
pip install -r requirements.txt
```

## Çalıştırma
Uygulamayı başlat:

```bash
python app.py
```

Ardından tarayıcıda şu adresi aç:

```text
http://127.0.0.1:5000
```

## Not
Bu proje öğrenme ve kişisel ağ trafiğini inceleme amaçlıdır.
