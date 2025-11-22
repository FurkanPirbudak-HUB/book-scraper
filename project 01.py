import requests
from bs4 import BeautifulSoup
import pandas as pd
import time  # Botun çok hızlı gidip siteyi yormaması için zamanlayıcı ekledik

# Verileri biriktireceğimiz boş sepet
veriler = []

# Toplam 50 sayfa olduğu için 1'den 51'e kadar dönüyoruz
# (Python'da son sayı dahil edilmediği için 51 yazıyoruz)
for sayfa_no in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/category/books_1/page-{sayfa_no}.html"

    print(f"--- Taranıyor: Sayfa {sayfa_no} / 50 ---")

    # İsteği gönderiyoruz
    response = requests.get(url)

    # Eğer sayfa başarılı açıldıysa işleme devam et
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            # Kitap Adı
            book_element = book.find("h3").find("a")
            book_name = book_element["title"]

            # Fiyat (Temizlenmiş Sayısal Hali)
            book_price_element = book.find("p", class_="price_color")
            fiyat = float(book_price_element.text[1:])

            # Fiyat (Orijinal Metin Hali - Para birimi görünsün diye)
            fiyat_orijinal = book_price_element.text

            # Her kitabı koşulsuz şartsız listeye ekliyoruz
            veriler.append({
                "Kitap Adı": book_name,
                "Etiket Fiyatı": fiyat_orijinal
            })
    else:
        print(f"Sayfa {sayfa_no} açılmadı!")

# İşlem bitti, CSV dosyasına kaydediyoruz
df = pd.DataFrame(veriler)
df.to_csv("tum_kitaplar.csv", index=False)

print(f"\nİşlem Tamamlandı! Toplam {len(veriler)} kitap 'tum_kitaplar.csv' dosyasına kaydedildi. ✅")