import requests

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
HAVA_URL = "https://api.open-meteo.com/v1/forecast"

KODLAR = {
    0: "Açık", 1: "Çoğunlukla açık", 2: "Parçalı bulutlu", 3: "Kapalı",
    45: "Sisli", 48: "Kırağılı sis",
    51: "Hafif çise", 53: "Çise", 55: "Yoğun çise",
    61: "Hafif yağmur", 63: "Yağmur", 65: "Şiddetli yağmur",
    71: "Hafif kar", 73: "Kar", 75: "Yoğun kar",
    80: "Hafif sağanak", 81: "Sağanak", 82: "Şiddetli sağanak",
    95: "Gök gürültülü fırtına",
}


def sehir_bul(ad):
    """Şehir adından koordinat bulur."""
    cevap = requests.get(
        GEOCODE_URL,
        params={"name": ad, "count": 1, "language": "tr"},
        timeout=10,
    )
    cevap.raise_for_status()
    sonuclar = cevap.json().get("results")
    if not sonuclar:
        raise ValueError(f"Şehir bulunamadı: {ad}")
    s = sonuclar[0]
    return s["name"], s.get("country", ""), s["latitude"], s["longitude"]


def hava_getir(lat, lon):
    """Koordinata göre anlık hava durumunu getirir."""
    cevap = requests.get(
        HAVA_URL,
        params={"latitude": lat, "longitude": lon, "current_weather": True},
        timeout=10,
    )
    cevap.raise_for_status()
    return cevap.json()["current_weather"]


def main():
    while True:
        ad = input("Şehir (çıkmak için boş bırak): ").strip()
        if not ad:
            print("Görüşürüz!")
            break
        try:
            sehir, ulke, lat, lon = sehir_bul(ad)
            h = hava_getir(lat, lon)
            durum = KODLAR.get(h["weathercode"], "Bilinmiyor")
            print(f"\n{sehir}, {ulke}")
            print(f"Durum   : {durum}")
            print(f"Sıcaklık: {h['temperature']}°C")
            print(f"Rüzgar  : {h['windspeed']} km/s\n")
        except ValueError as hata:
            print("Hata:", hata)
        except requests.RequestException:
            print("Bağlantı hatası, internetini kontrol et.")


if __name__ == "__main__":
    main()
