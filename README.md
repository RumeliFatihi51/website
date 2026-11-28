# website

Kişisel portfolyom, üzerinde çalıştığım projeler ve teknik araştırma notlarımı tuttuğum web sitesi.

Canlı adres: https://rumelifatihi51.github.io/website/

Herhangi bir framework (React, Vue vb.) ya da harici paket kurmakla uğraşmamak için projeyi tek bir Python dosyasında (`site.py`), sadece Python'ın standart kütüphanesini kullanarak yazdım. Harici bir bağımlılığı (`pip install` vs.) yoktur.

### Nasıl çalıştırılır?

Bilgisayarınızda Python 3.10 veya üzeri varsa doğrudan terminalden çalıştırabilirsiniz:

```bash
python site.py
```

Çalıştırdıktan sonra tarayıcıdan `http://localhost:8000` adresine girmeniz yeterli.

### Diğer komutlar

Statik HTML çıktısı almak için (GitHub Pages vb. yerlerde barındırmak isterseniz):
```bash
python site.py --export
```
Bu komut tüm sayfaları `portfolio_export/` klasörüne statik HTML olarak çıkartır.

Sayfaların düzgün derlendiğini kontrol etmek için:
```bash
python site.py --check
```

Farklı bir portta açmak için:
```bash
python site.py --port 8080
```

### Neler var?
- **Projeler:** AgroMax, Yakamoz ROV, RoboSerpentis ve BinaryLab detayları ve konsept çizimleri.
- **Etkileşimli Lab:** NDVI hesaplayıcı ve çift yıldız kütleçekim geometrisi simülasyonu.
- **Araştırma Arşivi:** Projelere ait çalışma protokolleri ve yerel kontrol listeleri.
- Sayfa içinde tek tıkla Türkçe / İngilizce dil değişimi ve koyu/açık tema seçeneği.
