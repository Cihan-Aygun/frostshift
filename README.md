# FrostShift

Altı mağazada üç ürünün yedi günlük stok durumunu karşılaştıran Python denemesi. Sorusu basit: mağazalar arasında ürün taşımak, hiçbir şey yapmamaktan daha iyi mi?

```sh
python3 -m frostshift
python3 -m unittest discover -s tests -v
python3 -m frostshift.experiment
```

Python 3.11+, ek paket yok. Arayüz: http://127.0.0.1:8002. Farklı port: `python3 -m frostshift --port 8012`.

## Denenen yöntemler

- Mevcut stokla devam etme.
- Sınırsız örnek depodan iki günlük tahmini talebe tamamlama.
- Üç günlük rezervi olan mağazalardan diğerlerine transfer. Günlük en fazla 50 kutu taşınabilir.

Mağaza kapasitesi 240 kutu. Transfer; sabit ücret, sentetik mesafe ve kutu sayısına göre maliyetlenir. Beklenen katkı maliyeti aşmıyorsa yapılmaz. Katkı, satılan kutu × örnek ₺18 eksi lojistik gideridir; net kâr değildir. Bütün politikalar aynı gerçekleşen talep örneğini kullanır.

Talep artışı, gönderi ücreti ve rastgelelik tohumu değiştirilebilir. Son başarılı karşılaştırmanın günlük satış, kaçan talep, taşıma maliyeti ve toplam kalan stoğu CSV indirilebilir. Hatalı istek son geçerli grafiği silmez.

`experiment` komutu farklı talep ve ücret koşullarını karşılaştırır. Arayüzdeki 100 tohumlu deney de sentetik bir duyarlılık çalışmasıdır; gerçek başarı olasılığı vermez.

Teslimat aynı gün varsayılır. Raf ömrü, sıcaklık, satın alma maliyeti ve gerçek yol süreleri yok. Transfer yöntemi sezgiseldir, küresel optimum garanti edilmez. Herhangi bir markayla bağlantısı yoktur.
