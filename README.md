<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-tr-dark.svg"><img alt="trade-bot-starter: Trading bot yapacaklar için başlangıç noktası" src="assets/banner-tr-light.svg" width="100%"></picture>
</p>

<p align="center">
  <a href="README.md"><img alt="Türkçe (ana sayfa)" src="https://img.shields.io/badge/T%C3%BCrk%C3%A7e-FF7200?style=for-the-badge"></a>
  <a href="README.en.md"><img alt="English" src="https://img.shields.io/badge/English-0E0F18?style=for-the-badge"></a>
  <br>
  <img alt="46 GitHub repo" src="https://img.shields.io/badge/GitHub%20repo-46-FF7200?style=flat-square&labelColor=0E0F18">
  <img alt="Son tam kontrol: 2026-12-04" src="https://img.shields.io/badge/son%20tam%20kontrol-2026--12--04-FF7200?style=flat-square&labelColor=0E0F18">
  <img alt="Lisans: CC0" src="https://img.shields.io/badge/lisans-CC0-FF7200?style=flat-square&labelColor=0E0F18">
</p>

**Kendi trading bot'unu yapmak isteyenler** için elle kontrol edilmiş bir başlangıç noktası: açık kaynak framework'ler, AI ajan desk'leri, backtest ve quant kütüphaneleri, veri kaynakları, 7 günlük öğrenme planı ve gerçek bir edge'i şanslı bir backtest'ten ayıran doğrulama alışkanlıkları.

> **Yatırım tavsiyesi değildir.** Buradaki her şey öğrenmek ve geliştirmek içindir. Komisyon, slippage ve overfit hesaba katıldığında stratejilerin çoğu para kaybettirir. Önce paper trading yap, sonra sadece kaybetmeyi göze alabileceğin parayı riske at.

**Bu liste nasıl kontrol edildi (son tam kontrol: 2026-12-04):** Aşağıdaki her GitHub repo'sunun var olduğu doğrulandı; lisansı ve son commit tarihi repo'nun kendisinden okundu, her açıklama projenin kendi README'siyle karşılaştırıldı. "Son commit", o gün varsayılan branch'teki son commit'in tarihidir. Projeler hızlı değişiyor: güvenmeden önce repo'ya bak. Son değişiklikler: [Güncellemeler](#güncellemeler).

---

## Buradan başla

<table>
<tr><th>Yeni başlıyorum</th><th>Botum var, eksiklerim var</th></tr>
<tr><td>

1. [Algo ve quant farkı](#algo-trading-ve-quant-trading-farkı)
2. [7 günlük öğrenme planı](#öğrenme-7-günlük-başlangıç-planı)
3. [Önerilen yol](#önerilen-yol)
4. [Hangi aracı seçmeli?](#hangi-aracı-seçmeli)
5. [Güvenlik kontrol listesi](#herhangi-bir-botu-çalıştırmadan-önce-güvenlik-kontrol-listesi)

</td><td>

1. [Doğrulama kontrol listesi](#doğrulama-kontrol-listesi)
2. [Saha notları](#saha-notları-bot-geliştirirken-öğrenilen-dersler)
3. [Strateji fikirleri nerede bulunur](#strateji-fikirleri-nerede-bulunur)
4. [AI ajanları ve trading desk'leri](#ai-ajanları-ve-trading-deskleri)
5. [Uyarı işaretleri](#sosyal-medyadaki-trading-içeriklerinde-uyarı-işaretleri)

</td></tr>
</table>

## İçindekiler

**01 · Başla**

- [Algo trading ve quant trading farkı](#algo-trading-ve-quant-trading-farkı)
- [Önerilen yol](#önerilen-yol)
- [Öğrenme: 7 günlük başlangıç planı](#öğrenme-7-günlük-başlangıç-planı)

**02 · Araçlar**

- [Hangi aracı seçmeli?](#hangi-aracı-seçmeli)
- [Bot framework'leri ve execution motorları](#bot-frameworkleri-ve-execution-motorları)
- [Backtest](#backtest)
- [AI ajanları ve trading desk'leri](#ai-ajanları-ve-trading-deskleri)
- [Makine öğrenmesi, RL ve tahmin](#makine-öğrenmesi-rl-ve-tahmin)
- [Quant araştırma ve istatistik](#quant-araştırma-ve-istatistik)
- [Borsa bağlantısı ve veri kütüphaneleri](#borsa-bağlantısı-ve-veri-kütüphaneleri)
- [Borsa, broker ve veri API'leri](#borsa-broker-ve-veri-apileri)
- [Dashboard'lar ve terminaller](#dashboardlar-ve-terminaller)

**03 · Veri ve fikirler**

- [Piyasa verisi siteleri](#piyasa-verisi-siteleri)
- [Strateji fikirleri nerede bulunur](#strateji-fikirleri-nerede-bulunur)
- [Makaleler ve derleme listeler](#makaleler-ve-derleme-listeler)

**04 · Doğrula ve korun**

- [Doğrulama kontrol listesi](#doğrulama-kontrol-listesi)
- [Herhangi bir bot'u çalıştırmadan önce güvenlik kontrol listesi](#herhangi-bir-botu-çalıştırmadan-önce-güvenlik-kontrol-listesi)
- [Saha notları: bot geliştirirken öğrenilen dersler](#saha-notları-bot-geliştirirken-öğrenilen-dersler)
- [Sosyal medyadaki trading içeriklerinde uyarı işaretleri](#sosyal-medyadaki-trading-içeriklerinde-uyarı-işaretleri)

**05 · Ekler**

- [Proje fikirleri](#proje-fikirleri)
- [Lisans notları](#lisans-notları)
- [Güncellemeler](#güncellemeler)
- [Katkıda bulunma](#katkıda-bulunma)

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part1-tr-dark.svg"><img alt="01/05 Başla" src="assets/part1-tr-light.svg" width="100%"></picture>

## Algo trading ve quant trading farkı

Kaynakların çoğu iki işten birine hizmet eder:

| | **Algo trading** | **Quant trading** |
|---|---|---|
| Cevapladığı soru | "Bot kuralı güvenilir şekilde uyguluyor mu?" | "Kural gerçekten para kazandırıyor mu, yoksa şans mı?" |
| İşin doğası | Mühendislik | İstatistik ve araştırma |
| Tipik işler | Borsa bağlantısı, emir yönetimi, zamanlama, izleme, ajan orkestrasyonu | Hipotez, backtest, overfit kontrolü, belirsizlik, risk |
| Tipik hata | Bot çöker, çift emir gider, fill kaçar | Strateji backtest'te harika görünür, canlıda kaybeder |

İkisini de **veri** besler. Bir bot'un iki yarıya da ihtiyacı var: Edge'i olmayan bir kuralı kusursuz uygulamak yine para kaybettirir; gerçek bir edge de bozuk execution ile asla yakalanamaz.

## Önerilen yol

Fikirden canlı bot'a giden yol yedi adım. **05 bir kapı:** geçemeyen fikir 04'e döner ve yenisi denenir. Atlanan adım genelde en pahalısı olur.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/path-tr-dark.svg"><img alt="Önerilen yol: 01 Öğren, 02 Piyasa seç, 03 Veri topla, 04 Fikir bul ve backtest et, 05 Doğrula (geçmezse 04'e dön), 06 Paper trading, 07 Küçük başla" src="assets/path-tr-light.svg" width="100%"></picture>

**01 · Öğren.** Kavramlar oturmadan kod yazmak, hatayı nerede yaptığını göremeden yazmak demek. [7 günlük plan](#öğrenme-7-günlük-başlangıç-planı) bunun için var.

**02 · Piyasa seç.** Kripto 7/24 açık ve API'ye erişmek kolay. ABD hisseleri için bir broker hesabı gerekir. Tek bir piyasayla başla.

**03 · Veri topla.** Önce ücretsiz kaynaklar: [Piyasa verisi siteleri](#piyasa-verisi-siteleri). Backtest ancak verisi kadar güvenilir olur.

**04 · Fikir bul, backtest et.** [Strateji fikirleri nerede bulunur](#strateji-fikirleri-nerede-bulunur) bölümünden bir fikir al, hızlı bir araçla dene (örneğin vectorbt). Buradaki amaç fikri ucuza elemek, kanıtlamak değil.

**05 · Doğrula.** [Doğrulama kontrol listesini](#doğrulama-kontrol-listesi) uygula. Geçmezse 04'e dön. Stratejilerin çoğu burada elenir ve bu iyi bir şeydir: elenen fikir sana para kaybettirmemiş olur.

**06 · Paper trading yap.** Testnet ya da paper hesapta, canlıda çalıştıracağın kodun aynısıyla. Sonuçları backtest'le karşılaştır.

**07 · Canlıya küçük başla.** Pozisyon büyüklüğüne ve toplam kayba kesin limit koy. Önce [güvenlik kontrol listesine](#herhangi-bir-botu-çalıştırmadan-önce-güvenlik-kontrol-listesi) bak.

---

## Öğrenme: 7 günlük başlangıç planı

| Gün | Kaynak | Ne kazandırır |
|---|---|---|
| 1 | [Quantra: For Beginners in Quantitative Trading (YouTube playlist)](https://www.youtube.com/watch?v=7Ga8pSlsr8A&list=PLvoal9WEcFgIJXRLQrszAnSXDdiC5Sh9W) | Kantitatif trading nedir. 1. gün ilk videoları izle; playlist'te 35 video var. |
| 2–3 | [freeCodeCamp: Algorithmic Trading Using Python, tam kurs](https://www.youtube.com/watch?v=xfzGZB4HhEE) ([makale](https://www.freecodecamp.org/news/algorithmic-trading-using-python-course/), [kod](https://github.com/nickmccullum/algorithmic-trading-python)) | Python ile eşit ağırlıklı S&P 500 fonu, momentum stratejisi ve value taraması |
| 4 | [Quantra: Introduction to Machine Learning and AI for Trading (ücretsiz kurs)](https://quantra.quantinsti.com/course/introduction-to-machine-learning-for-trading) | Supervised, unsupervised ve reinforcement learning'in piyasa verisine nasıl uygulandığı |
| 5–6 | Kendi projen | Bir hisse evreni seç, momentum stratejisi kur, backtest et, sonra [doğrulama kontrol listesini](#doğrulama-kontrol-listesi) uygula |
| 7 | [Jane Street Real-Time Market Data Forecasting (Kaggle)](https://www.kaggle.com/competitions/jane-street-real-time-market-data-forecasting) | Gerçek piyasa verisiyle bir tahmin görevi; quant ML'e iyi bir ilk adım |

> ⚠️ freeCodeCamp kursu, 31 Ağustos 2024'te kapanan **IEX Cloud** API'sini kullanıyor. Takip ederken başka bir veri kaynağına geç (prototip için yfinance ya da broker'ının API'si).

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part2-tr-dark.svg"><img alt="02/05 Araçlar" src="assets/part2-tr-light.svg" width="100%"></picture>

## Hangi aracı seçmeli?

İhtiyacına göre listeden başlangıç noktası. Ayrıntılar aşağıdaki tablolarda.

| İhtiyacın | Bak |
|---|---|
| Kripto bot'u: backtest'ten canlı işleme tek araç | [Freqtrade](https://github.com/freqtrade/freqtrade) |
| Web arayüzlü, hazır stratejili kripto bot'u | [OctoBot](https://github.com/Drakkar-Software/OctoBot) |
| Hisse ve kripto, broker entegrasyonlarıyla | [Lumibot](https://github.com/Lumiwealth/lumibot), [LEAN](https://github.com/QuantConnect/Lean) |
| Backtest'te ve canlıda aynı strateji kodu | [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) |
| Çok sayıda parametreyi hızlıca taramak | [vectorbt](https://github.com/polakowo/vectorbt) |
| Market making ve arbitraj | [Hummingbot](https://github.com/hummingbot/hummingbot) |
| Emir kuyruğunu ve gecikmeyi modelleyen HFT backtest'i | [hftbacktest](https://github.com/nkaz001/hftbacktest) |
| AI ajanlarıyla araştırma ve karar süreci | [AI ajanları ve trading desk'leri](#ai-ajanları-ve-trading-deskleri) |

## Bot framework'leri ve execution motorları

| Proje | Ne yapar | Lisans | Son commit |
|---|---|---|---|
| [freqtrade/freqtrade](https://github.com/freqtrade/freqtrade) | Kripto bot'u: strateji geliştirme, backtest, hiperparametre optimizasyonu, canlı işlem ve Telegram kontrolü. İçinde **FreqAI** var: periyodik olarak yeniden eğitilen adaptif ML modelleri için bir modül. | GPL-3.0 | 2026-12-03 |
| [hummingbot/hummingbot](https://github.com/hummingbot/hummingbot) | Birçok merkezi ve merkeziyetsiz borsada market making ve arbitraj | Apache-2.0 | 2026-11-18 |
| [nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader) | Çekirdeği Rust, stratejileri Python olan event-driven platform. **Backtest'te ve canlıda aynı strateji kodu çalışır**; backtest ile canlı arasındaki bir dizi hata sınıfını ortadan kaldırır. | LGPL-3.0 | 2026-12-04 |
| [QuantConnect/Lean](https://github.com/QuantConnect/Lean) | QuantConnect'in açık kaynak motoru (C#); stratejiler Python ya da C#; hisse, opsiyon, futures, kripto | Apache-2.0 | 2026-12-02 |
| [jesse-ai/jesse](https://github.com/jesse-ai/jesse) | Sade sözdizimli, kripto stratejileri araştırmak ve backtest etmek için Python framework'ü | MIT | 2026-12-03 |
| [Lumiwealth/lumibot](https://github.com/Lumiwealth/lumibot) | Strateji yaz (AI ajanları dahil), backtest et, canlıya al; Alpaca, Interactive Brokers, Schwab, Tradier ve CCXT üzerinden kripto borsaları için entegrasyonlar | GPL-3.0 | 2026-12-02 |
| [Drakkar-Software/OctoBot](https://github.com/Drakkar-Software/OctoBot) | Web arayüzlü, hazır stratejili kripto bot'u | GPL-3.0 | 2026-11-19 |
| [alexanderwanyoike/the0](https://github.com/alexanderwanyoike/the0) | Self-hosted trading motoru (Docker/Kubernetes); bot'lar container olarak çalışır; AI coding ajanlarının bot'ları deploy ve debug edebilmesi için MCP server'ı var | Apache-2.0 | 2026-11-30 |
| [asavinov/intelligent-trading-bot](https://github.com/asavinov/intelligent-trading-bot) | ML tabanlı trading sinyalleri üretip Telegram'a gönderir | MIT | 2026-11-29 |

## Backtest

| Proje | Ne yapar | Lisans | Son commit |
|---|---|---|---|
| [polakowo/vectorbt](https://github.com/polakowo/vectorbt) | NumPy/Numba ile vektörize backtest: binlerce parametre kombinasyonunu saniyeler içinde tarar | Apache-2.0 + Commons Clause | 2026-11-28 |
| [nkaz001/hftbacktest](https://github.com/nkaz001/hftbacktest) | Yüksek frekanslı stratejiler için emir kuyruğundaki sırayı ve gecikmeyi modelleyen tick seviyesinde backtest; Rust çekirdek, Python arayüzü | MIT | 2025-12-23 |
| [mementum/backtrader](https://github.com/mementum/backtrader) | Klasik event-driven Python backtest kütüphanesi. ⚠️ **Fiilen bakımsız** (son commit 2023-04-19). Öğrenmek için hâlâ iyi. | GPL-3.0 | 2023-04-19 |

> **Tipik iş akışı:** Önce vektörize bir araçla (vectorbt) çok sayıda fikri hızlıca tara, sonra elemeden geçenleri execution'ı gerçekçi simüle eden event-driven bir motorda (Nautilus, LEAN) yeniden test et.

## AI ajanları ve trading desk'leri

| Proje | Ne yapar | Lisans | Son commit |
|---|---|---|---|
| [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | Terminalde ajan tabanlı finans araştırması: ana ajan araştırmayı planlar ve uzman ajanlara (hisse araştırması, makro strateji, quant araştırma, risk analizi) iş dağıtır; cevaptaki her rakam kaynağını gösterir. OpenAI, Anthropic, Google, DeepSeek, OpenRouter ya da kendi sunucundaki modellerle çalışır. ⚠️ Hızlı kurulum komutu bir script'i doğrudan `sh`'a aktarıyor: önce script'i oku. | Apache-2.0 | 2026-11-25 |
| [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) | Kişisel trading ajanı: araştırma, backtest ve veri araçları (SEC bildirimleri dahil) | MIT | 2026-12-03 |
| [galleonlabs/hypergrok-trading-desk](https://github.com/galleonlabs/hypergrok-trading-desk) | AI ajanları için 7 rollü Hyperliquid trading desk'i; **sadece bir rol emir verebilir, o da onaylanmış ticket'larla** | MIT | 2026-12-02 |
| [TraderAlice/OpenAlice](https://github.com/TraderAlice/OpenAlice) | Coding ajanlarını yerel trading ajanlarına çevirir; emirler git benzeri stage → commit → push onay akışından geçer | AGPL-3.0 | 2026-11-22 |
| [GiacomoGhi/ath-quant-desk](https://github.com/GiacomoGhi/ath-quant-desk) | AI ile yönetilen sistematik bir desk için rol playbook'ları: stratejiyi yazan onu doğrulamaz, hold-out verisi strateji kesinleşene kadar mühürlü kalır. Replay dashboard'u var. AlgoTradingHub gerektirir. | MIT | 2026-11-20 |
| [chrisworsey55/atlas-gic](https://github.com/chrisworsey55/atlas-gic) | Ajanlar piyasa geri bildirimine göre kendi prompt'larını yeniden yazar ("prompt'lar ağırlık, Sharpe loss function"). README ayrıca ücretli bir platformun tanıtımını yapıyor. | MIT | 2026-09-22 |
| [Superior-Trade/trading-terminal](https://github.com/Superior-Trade/trading-terminal) | Hyperliquid terminali: piyasa beklentini grafiğe çiz, ajan bunu bir kuruluma çevirip Freqtrade stratejisini yazar | Apache-2.0 | 2026-09-19 |
| [666ghj/MiroFish](https://github.com/666ghj/MiroFish) | Senaryo tahmini için çok ajanlı "sürü" (swarm) simülasyon motoru | AGPL-3.0 | 2026-10-02 |
| [zadescoxp/calibrain-harness](https://github.com/zadescoxp/calibrain-harness) | Modelin her tahminini gerçek piyasa sonucuna karşı puanlar; sadece demo/testnet hesaplar (Bybit) | MIT | 2026-12-01 |

## Makine öğrenmesi, RL ve tahmin

<details>
<summary>Listeyi aç (4 kayıt)</summary>

| Proje | Ne yapar | Lisans | Son commit |
|---|---|---|---|
| [microsoft/qlib](https://github.com/microsoft/qlib) | AI odaklı quant araştırma platformu: veri, faktörler, modeller ve backtest tek pipeline'da | MIT | 2026-10-08 |
| [AI4Finance-Foundation/FinRL](https://github.com/AI4Finance-Foundation/FinRL) | Finans için deep reinforcement learning framework'ü. README'si canlı işlem ve üretim kullanımı için [FinRL-X / FinRL-Trading](https://github.com/AI4Finance-Foundation/FinRL-Trading) (Apache-2.0) reposunu öneriyor. | MIT | 2026-11-27 |
| [tensortrade-org/tensortrade](https://github.com/tensortrade-org/tensortrade) | RL ajanlarını trading için eğit ("al ve tut stratejisini yenebilirler mi?") | Apache-2.0 | 2026-02-09 |
| [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos) | Mumları token'a çevirip sonrakileri tahmin eden foundation model; bir LLM'in sonraki kelimeyi tahmin etmesi gibi. Araştırma modelidir, sinyal değil. | MIT | 2026-04-13 |

</details>

## Quant araştırma ve istatistik

<details>
<summary>Listeyi aç (5 kayıt)</summary>

| Proje | Ne yapar | Lisans | Son commit |
|---|---|---|---|
| [bashtage/arch](https://github.com/bashtage/arch) | GARCH volatilite modelleri ve **Hansen'in SPA testi**: çok sayıda strateji arasından en iyisinin şanstan iyi olup olmadığını test eder | Serbest (NCSA tarzı) | 2026-12-03 |
| [scikit-learn-contrib/MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | Conformal prediction: herhangi bir ML modelinin tahminine istatistiksel garantili bir aralık ekler; model belirsizken pozisyonu küçültmeyi sağlar | BSD-3-Clause | 2026-11-30 |
| [skfolio/skfolio](https://github.com/skfolio/skfolio) | scikit-learn uyumlu portföy optimizasyonu (mean-variance, risk parity, hiyerarşik clustering) | BSD-3-Clause | 2026-12-02 |
| [astroautomata/PySR](https://github.com/astroautomata/PySR) | Symbolic regression: verine uyan formülün kendisini arar | Apache-2.0 | 2026-11-23 |
| [X-DataInitiative/tick](https://github.com/X-DataInitiative/tick) | Zamana bağlı istatistiksel modeller, özellikle Hawkes process (olayların başka olayları tetiklemesi, örneğin order flow) | BSD-3-Clause | 2026-11-10 |

</details>

## Borsa bağlantısı ve veri kütüphaneleri

<details>
<summary>Listeyi aç (7 kayıt)</summary>

| Proje | Ne yapar | Lisans | Son commit |
|---|---|---|---|
| [ccxt/ccxt](https://github.com/ccxt/ccxt) | 100'den fazla kripto borsası için tek ortak API; birçok bot arka planda bunu kullanır | MIT | 2026-12-03 |
| [ranaroussi/yfinance](https://github.com/ranaroussi/yfinance) | Yahoo Finance verisi. ⚠️ Resmi değil (Yahoo'yu kazıyor), bozulabilir; prototip için uygun, üretimde riskli. | Apache-2.0 | 2026-11-28 |
| [alpacahq/alpaca-py](https://github.com/alpacahq/alpaca-py) | Alpaca'nın resmi Python SDK'sı: ABD hisse işlemi (paper trading hesabı dahil) ve piyasa verisi | Apache-2.0 | 2026-12-01 |
| [hyperliquid-dex/hyperliquid-python-sdk](https://github.com/hyperliquid-dex/hyperliquid-python-sdk) | Hyperliquid borsasının resmi Python SDK'sı | MIT | 2026-12-03 |
| [rsheftel/pandas_market_calendars](https://github.com/rsheftel/pandas_market_calendars) | Borsa takvimleri (tatiller, erken kapanışlar); hisse bot'u kapalı piyasada "işlem yapmaz" | MIT | 2026-11-25 |
| [TA-Lib/ta-lib-python](https://github.com/TA-Lib/ta-lib-python) | TA-Lib için Python arayüzü: C ile yazılmış 150'den fazla teknik indikatör | BSD-2-Clause | 2026-11-27 |
| [lit26/finvizfinance](https://github.com/lit26/finvizfinance) | FinViz verisi: tarama, fundamental, insider işlemleri, haberler. ⚠️ Resmi olmayan kazıyıcı. | MIT | 2026-11-18 |

</details>

## Borsa, broker ve veri API'leri

<details>
<summary>Listeyi aç (9 kayıt)</summary>

Tek satır kod yazmadan önce bilinmesi gereken resmi dokümanlar ve ücretsiz veri kaynakları.

| Kaynak | Ne sunar |
|---|---|
| [Binance public data](https://data.binance.vision/) ([GitHub](https://github.com/binance/binance-public-data)) | Ücretsiz geçmiş arşivler: spot ve futures mumları, aggTrades ve futures `metrics` (open interest). API key gerekmez. Arşiv borsadan çıkarılmış sembolleri de tutar; bu da survivorship bias'tan kaçınmaya yardımcı olur. |
| [Binance Spot Testnet](https://testnet.binance.vision/) | Sahte bakiyelerle emir akışını prova etmek için ücretsiz sandbox |
| [Bybit V5 API: all-liquidation akışı](https://bybit-exchange.github.io/docs/v5/websocket/public/all-liquidation) | Likidasyonların herkese açık WebSocket akışı |
| [Hyperliquid API dokümanı](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/websocket/subscriptions) | Hyperliquid perpetual borsasının REST ve WebSocket API'si |
| [Alpaca](https://alpaca.markets/) | Trading API'si ve paper trading ortamı olan ABD hisse broker'ı; haberler dahil piyasa verisi API'si |
| [MetaTrader 5 Python paketi](https://www.mql5.com/en/docs/python_metatrader5) ([PyPI](https://pypi.org/project/MetaTrader5/)) | MetaQuotes'un resmî paketi (MIT). Bilgisayarda çalışan MT5 terminaline bağlanır: mum ve tick verisi çeker, hesap ve pozisyonları okur, `order_send` ile emir gönderir. Veri, terminalin bağlı olduğu aracı kurumun sunucusundan gelir. Paket sadece Windows için dağıtılıyor; macOS ve Linux'ta Wine gerekir. |
| [Massive (eski adıyla Polygon.io)](https://massive.com/) | Hisse, opsiyon, endeks, forex ve kripto için gerçek zamanlı ve geçmiş piyasa verisi. Polygon.io 30 Ekim 2025'te Massive adını aldı; `api.polygon.io` hâlâ `api.massive.com` ile birlikte çalışıyor. |
| [SEC `company_tickers.json`](https://www.sec.gov/files/company_tickers.json) | Ticker → CIK eşlemesi; her EDGAR API çağrısında gereken anahtar |
| [Telegram Bot API](https://core.telegram.org/bots/api) | Bot'tan telefona sinyal ve uyarı göndermenin en yaygın yolu |

> **Zor yoldan öğrenilmiş veri formatı tuzakları:** Binance `aggTrades`'te `is_buyer_maker=true`, agresif tarafın **satıcı** olduğu anlamına gelir; başlık satırları yeni arşiv dosyalarında var, eskilerde yok; spot verisinde zaman damgaları 1 Ocak 2025'ten itibaren milisaniyeden mikrosaniyeye geçiyor; futures `metrics` dosyalarında zaman damgası kuralları dosyadan dosyaya değişiyor ve bu, open interest feature'larına sessizce gelecek verisi sızdırabilir. Bybit likidasyon akışında taraf alanı **likide edilen pozisyonun** tarafıdır; Binance'teki emir tarafının tam tersi.

</details>

## Dashboard'lar ve terminaller

<details>
<summary>Listeyi aç (4 kayıt)</summary>

| Proje | Ne yapar | Lisans | Son commit |
|---|---|---|---|
| [ErTasselli/OpenTerminal](https://github.com/ErTasselli/OpenTerminal) | Sadece ücretsiz, herkese açık piyasa verisiyle çalışan, klavyeyle kullanılan terminal tarzı dashboard; veri kaynakları için yedek zinciri var | MIT | 2026-10-06 |
| [Open-Dev-Society/OpenStock](https://github.com/Open-Dev-Society/OpenStock) | Açık kaynak hisse dashboard'u (Next.js, Finnhub verisi, TradingView widget'ları) | AGPL-3.0 | 2026-12-02 |
| [Fincept-Corporation/FinceptTerminal](https://github.com/Fincept-Corporation/FinceptTerminal) | Açık kaynak finans terminali; ücretli bir Enterprise sürümü de var | AGPL-3.0 | 2026-11-19 |
| [cvxv666/fomo-robinhood-radar](https://github.com/cvxv666/fomo-robinhood-radar) | Robinhood Chain'de takip etmeye değer fomo.family trader'larını bulur, sinyalleri FOLLOW / WATCH / DROP olarak etiketler. ⚠️ Kurulumu tarayıcı oturumunu bir sunucuya aktarmanı istiyor: o script'leri anlamadan çalıştırma. | MIT | 2026-10-06 |

</details>

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part3-tr-dark.svg"><img alt="03/05 Veri ve fikirler" src="assets/part3-tr-light.svg" width="100%"></picture>

## Piyasa verisi siteleri

<details>
<summary>Listeyi aç (17 kayıt)</summary>

### Hisse, makro, fundamental

| Site | Ne sunar |
|---|---|
| [SEC EDGAR](https://www.sec.gov/edgar) | ABD şirketlerinin resmi bildirimleri: 10-K, 10-Q, Form 4 insider işlemleri. `data.sec.gov` adresinde ücretsiz JSON API (açıklayıcı bir `User-Agent` gönder; saniyede en fazla 10 istek). |
| [FRED](https://fred.stlouisfed.org) | 127 kaynaktan 850.000'den fazla ekonomik zaman serisi (faiz, enflasyon, istihdam), ücretsiz API key. Backtest'te sonradan yapılan revizyonlardan kaynaklanan look-ahead bias'tan kaçınmak için **ALFRED**'i (ilk yayımlanan değerler) kullan. |
| [Yahoo Finance News](https://finance.yahoo.com/news/) | Piyasa ve şirket haberleri; genelde sentiment girdisi olarak kullanılır. Backtest'te haberin tam yayın zamanını kullan. |
| [Finviz](https://finviz.com/) | Hisse tarayıcı (screener), heatmap, insider işlemleri |
| [London Strategic Edge](https://londonstrategicedge.com/) | Geniş ücretsiz geçmiş piyasa verisi arşivi (hisse, makro, tahvil, opsiyon) |
| [Artemis](https://www.artemis.ai/home) | Kripto, hisse ve stablecoin'ler için araştırma dashboard'ları |
| [Forex Factory](https://www.forexfactory.com/) | Ekonomik takvim ve forex forumu |
| [Myfxbook](https://www.myfxbook.com/) | Doğrulanmış forex hesap performansı ve sentiment |

### Kripto: on-chain, türev, sentiment

| Site | Ne sunar |
|---|---|
| [Coinalyze](https://coinalyze.net/) | Futures verisi: funding rate, open interest, likidasyonlar |
| [CryptoQuant](https://cryptoquant.com/) | On-chain ve borsa giriş-çıkış verisi |
| [Santiment](https://app.santiment.net/) | On-chain ve sosyal metrikler |
| [LunarCrush](https://lunarcrush.com/) | Sosyal medya sentiment'i |
| [Arkham](https://arkm.com/) | Zincir üstü cüzdan ve kurum takibi |
| [Buildix](https://www.buildix.trade/) | Hyperliquid order flow analitiği (CVD, balinalar, likidasyon haritaları); freemium |
| [Crypto Fundraising](https://crypto-fundraising.info/) | Kripto yatırım turları ve yatırımcı veritabanı |

### Paper trading ve copy trading platformları

| Site | Ne sunar |
|---|---|
| [UpsideOnly](https://upsideonly.com/) | Para yatırmadan, gerçek piyasalarda ücretsiz paper trading. Başarılı stratejilere şirket sermayesiyle işlem ve haftalık sıralama ödülü vaat ediyor (Perpetuals.com grubu); ödeme koşullarını oku. |
| [Invo](https://app.invoapp.com/) | DEX perpetual'larında sosyal ve copy trading |

> Bunlar keşif için listelendi, tavsiye değil. Herhangi bir hesap ya da para bağlamadan önce koşulları ve riskleri oku.

</details>

## Strateji fikirleri nerede bulunur

"Yeni" stratejilerin çoğunu birileri zaten test etmiştir. Bir strateji kurmadan önce orijinal makaleyi ya da script'i bul, nasıl test edildiğini oku, sonra [doğrulama kontrol listesinden](#doğrulama-kontrol-listesi) kendin geçir.

### Akademik makaleler

| Kaynak | Ne bulursun |
| --- | --- |
| [SSRN](https://papers.ssrn.com/) | Finans ve ekonomi makalelerinin ön baskıları, çoğu ücretsiz. Strateji makaleleri çoğu zaman bir dergide yayımlanmadan önce burada çıkar. Bir fikrin daha önce çalışılıp çalışılmadığını (ve çürütülüp çürütülmediğini) kontrol etmek için iyi bir yer. |
| [arXiv q-fin](https://arxiv.org/archive/q-fin) | Kantitatif finans alanında ücretsiz ön baskılar. q-fin.TR (Trading and Market Microstructure), q-fin.ST (Statistical Finance), q-fin.PM (Portfolio Management) ve q-fin.CP (Computational Finance) ile başla. |
| [IDEAS / RePEc](https://ideas.repec.org/) | Ekonomi ve finans araştırmalarının ücretsiz dizini: 2.400'den fazla arşivden 5,6 milyonun üzerinde kayıt, çoğu tam metin. |
| [NBER Working Papers](https://www.nber.org/papers) | 18 aydan eski makaleler açık erişimli. Daha yenileri abonelik olmadan yılda 3 makaleyle sınırlı. |
| [Google Scholar](https://scholar.google.com/) | Yukarıdakilerin hepsinde arama yapar. **Cited by** bir sonucu yeniden test eden (ya da çürüten) daha yeni makaleleri gösterir, **Since year** yeni çalışmaları süzer, zarf simgesi e-posta uyarısı kurar. |
| [Semantic Scholar](https://www.semanticscholar.org/) | Kâr amacı gütmeyen Ai2'nin yürüttüğü, 200 milyondan fazla makalede yapay zekâ destekli ücretsiz arama. |
| [Quantpedia](https://quantpedia.com/) | Akademik makalelerden çıkarılmış strateji fikirleri veritabanı. Yaklaşık 70 strateji ücretsiz; geri kalanı (kaynak makale linkleri, kurallar ve kodla) ücretli. |

### Makaleyi hızlı bulduran arama operatörleri

Google arama operatörleri PDF bulmanın hızlı bir yolu. Bu sorgular 2026-12-02'de çalıştırıldı ve her biri ilgili makaleler döndürdü:

```
filetype:pdf "momentum strategy" backtest
site:arxiv.org "trading strategy" cryptocurrency momentum
site:ssrn.com intitle:"pairs trading"
filetype:pdf "mean reversion" "trading strategy" site:edu after:2024-01-01
```

- `filetype:pdf` yalnızca PDF döndürür; tırnak işareti birebir ifade arar.
- `site:` sonuçları tek siteyle sınırlar (`site:edu` = üniversite siteleri); `intitle:` kelimelerin başlıkta geçmesini ister.
- `after:YYYY-MM-DD` eski sonuçları eler; `OR` aramayı genişletir, `-kelime` bir kelimeyi dışarıda bırakır.
- Bir makalenin getirilerine güvenmeden önce örneklem dönemini, işlem maliyetlerini ve elde tutma süresini oku. Yayımlanan etkiler küçülme eğiliminde: McLean & Pontiff (2016), "Does Academic Research Destroy Stock Return Predictability?", *Journal of Finance* 71(1), 5–32, yayımlanmış 97 getiri öngörücüsünü inceledi ve getirilerinin yayından sonra düştüğünü buldu.

### Topluluk stratejileri: TradingView

[TradingView Indicators and Strategies](https://www.tradingview.com/scripts/), kullanıcıların yayımladığı ve Pine Script ile yazılmış 100.000'den fazla script'ten oluşan bir kütüphane. Türü **Strategy** olarak süz ve sadece grafiği değil kodu da okumak için **Open-source only** seçeneğini aç.

- Yayımlanan bir backtest yazarın en iyi senaryosunu gösterir. Stratejinin ayarlarında komisyon ve slippage girilmiş mi bak, repainting'e (mum kapandıktan sonra değişen sinyaller) dikkat et.
- Bir script'i hazır bir bot olarak değil, kendi verinde yeniden test edeceğin bir fikir olarak gör.

---

## Makaleler ve derleme listeler

- [paperswithbacktest/awesome-systematic-trading](https://github.com/paperswithbacktest/awesome-systematic-trading): Sistematik trading için kütüphane, belgelenmiş strateji, kitap, video ve kurslardan oluşan büyük bir derleme liste.
- Tamamını okumaya değer temel makaleler:
  - Bailey & López de Prado (2014), "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality", *Journal of Portfolio Management* 40(5), 94–107.
  - Gao, Han, Li & Zhou (2018), "Market intraday momentum", *Journal of Financial Economics* 129(2). S&P 500 ETF'inin ilk yarım saatlik getirisi son yarım saati tahmin ediyor.
  - Heston, Korajczyk & Sadka (2010), "Intraday patterns in the cross-section of stock returns", *Journal of Finance* 65(4).
  - Lou, Polk & Skouras (2019), "A tug of war: overnight versus intraday expected returns", *Journal of Financial Economics* 134(1).
  - Bunlardan herhangi biriyle işlem yapmadan önce makalenin kendi elde tutma süresini maliyetlerinle karşılaştır: gün içi etkilerin çoğu bireysel yatırımcının gidiş-dönüş maliyetinden küçük.

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part4-tr-dark.svg"><img alt="04/05 Doğrula ve korun" src="assets/part4-tr-light.svg" width="100%"></picture>

## Doğrulama kontrol listesi

Backtest bir hipotezdir, kanıt değil. Para riske atmadan önce:

- [ ] **Out-of-sample test.** Bir dönemde optimize et, stratejiyi sadece hiç görmediği veride değerlendir.
- [ ] **Walk-forward analizi.** Yukarıdaki adımı kayan pencerelerle tekrarla: optimize et, sonra bir sonraki görülmemiş dilimde test et.
- [ ] **Parameter sensitivity.** Her parametreyi biraz oynat. Gerçek bir edge **plato** gibidir: komşu değerler de çalışır. Tek bir sivri tepe overfit'tir.
- [ ] **Monte Carlo reshuffle.** İşlemlerin sırasını defalarca karıştırarak equity eğrisinin ve drawdown'ın ne kadarının sıralamadaki şanstan geldiğini gör.
- [ ] **Mühürlü hold-out.** Strateji dondurulana kadar son bir veri dilimine hiç dokunma. Sadece bir kez kullan. Başarısız olursa stratejiyi yeniden ayarlama, emekliye ayır.
- [ ] **Çoklu test düzeltmesi.** Sen (ya da bir AI ajanı) 1.000 varyant denediysen bazıları tamamen şans eseri harika görünecektir. **Deflated Sharpe ratio** ya da **Hansen'in SPA testini** (`arch` içinde) kullan. İşe yarar bir kontrol: aynı aramayı saf rastgele yürüyüş (random walk) fiyatlarında çalıştır. Orada da "kazanan" buluyorsa süreç seni kandırıyor demektir.
- [ ] **Look-ahead bias yok.** Sadece o anda gerçekten mevcut olan veriyi kullan: haberler için yayın zamanı, makro veri için ilk açıklanan değerler (ALFRED), endeks üyeliği için o tarihteki liste.
- [ ] **Survivorship bias yok.** Borsadan çıkarılmış hisseleri ve ölü coin'leri de dahil et; yoksa sadece kazananlarda test etmiş olursun.
- [ ] **Gerçekçi maliyetler.** Komisyon, slippage, spread, funding ve gecikmeyi dahil et.
- [ ] **Backtest = canlı kod.** Backtest'te, paper'da ve canlıda aynı strateji kodunu çalıştır ya da her farkı açıkça listele.
- [ ] **Win rate'e değil expectancy'ye bak.** Küçük kazançlar ve büyük kayıplarla %70 kazanma oranı yine para kaybettirir. Win rate'i her zaman ortalama kazanç/kayıp ve expectancy ile birlikte raporla.

## Herhangi bir bot'u çalıştırmadan önce güvenlik kontrol listesi

Trading bot'ları paraya ve API key'lere dokunur. Bu yüzden hem saldırganların en sevdiği kılıf, hem de küçük bir dikkatsizliğin en pahalıya patladığı yerdir. Liste beş gruba ayrıldı ve her maddede nedeni de yazıyor. Bu listedeki ya da başka bir yerdeki bir şeyi çalıştırmadan önce gözden geçir.

### 1. Kodu çalıştırmadan önce

- [ ] **Çalıştırmadan önce oku.** Kurulum script'lerine (`curl … | sh`, npm `postinstall` hook'ları, `setup.py`), açık issue'lara ve son commit'lere bak.
- [ ] **Star, indirme sayısı ve YouTube anlatımı güvenlik kanıtı değildir.** Bunların hepsi sahte olabiliyor. Kaspersky'nin [GitVenom raporuna](https://securelist.com/gitvenom/115528/) göre saldırganlar yüzlerce sahte repo açtı; bunlardan biri Bitcoin cüzdanı yöneten bir Telegram bot'u gibi görünüyordu. SlowMist, Solana trading bot'u taklit eden bir reponun cüzdan bilgisi çaldığını [raporladı](https://cointelegraph.com/news/solana-trading-bot-github-malware-scam). Check Point de sahte star, şişirilmiş indirme sayısı ve YouTube videolarıyla güvenilir gösterilen trading araçları [buldu](https://www.helpnetsecurity.com/2026/06/19/fake-github-stars-crypto-stealing-malware/).
- [ ] **Taklitlere dikkat et.** Adı bir harf değiştirilmiş paketler (typosquatting) ve kopyalanmış fork'lar yaygın. PyPI'daki `cryptoaitools` paketi çalışan bir trading bot'u gibi görünüp cüzdan boşaltıyordu ([Checkmarx](https://checkmarx.com/blog/cryptocurrency-enthusiasts-targeted-in-multi-vector-supply-chain-attack/)). Resmî repodan ve README'de yazan tam paket adıyla kur.
- [ ] **Bağımlılıkların sürümünü sabitle.** `requirements.txt` içinde sürüm numarası yaz, mümkünse hash kontrolü kullan ([pip: secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/)). Böylece bir paketin yeni ve zararlı sürümü sessizce kurulmaz.
- [ ] **Güvenmediğin kodu izole et.** Container ya da sanal makinede, önce testnet ya da paper hesapta çalıştır.
- [ ] **"Bunu tarayıcı konsoluna yapıştır" bir uyarı işaretidir.** İsteyen araç gerçek olsa bile giriş yapılmış oturumunu karşı tarafa verebilir.

### 2. Key'ler ve cüzdan

- [ ] **Bir bot'a asla seed phrase'ini ya da ana cüzdanının private key'ini verme.** Sadece kaybetmeyi göze alabileceğin parayı tutan ayrı bir cüzdan kullan.
- [ ] **Borsa API key'lerini kilitle.** Sadece işlem izni ver, para çekme kapalı olsun. IP kısıtlaması koy, her bot için ayrı key aç, borsa hesabında 2FA açık olsun. Bazı borsalar bunu zaten zorunlu tutuyor: Binance, IP kısıtlaması olmayan HMAC key'lere okuma dışında izin vermiyor ([Binance](https://www.binance.com/en/support/faq/360002502072)). Normal işlem için para çekme izni isteyen bir araç ciddi bir uyarı işaretidir.
- [ ] **Sızan key'i önce iptal et, sonra temizle.** Commit'ten silmek yetmez (aşağıya bak). Binance de key git'e gittiyse silip yenisini oluşturmanı [öneriyor](https://www.binance.com/en/academy/articles/what-are-api-keys-and-security-types). GitGuardian'ın 2026 raporuna göre 2022'de geçerli olduğu doğrulanan sızıntıların %64'ü 2026'da hâlâ iptal edilmemişti ([GitGuardian](https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026-pr)).
- [ ] **Sadece borsa key'i değil, hepsi gizli bilgi.** Telegram bot token'ı, dashboard şifresi, JWT secret ve AI servis key'leri de aynı kurallara tabi.

### 3. Git ve GitHub

- [ ] **`.gitignore`'a sadece `.env` yazma, bütün varyasyonlarını yaz.** `.env.local` ve `.env.production` gibi dosyalar `.env` kuralına takılmaz. Baştaki `!` bir dosyayı geri dahil eder ([git belgesi](https://git-scm.com/docs/gitignore)); böylece şablon commit'lenmeye devam eder:

  ```gitignore
  # Gizli bilgiler: tüm .env varyasyonları, şablon hariç
  .env
  .env.*
  !.env.example
  *.pem
  *.key
  secrets/
  ```

- [ ] **`.gitignore` zaten commit'lenmiş dosyayı korumaz.** Git'in [belgesine](https://git-scm.com/docs/gitignore) göre takip edilen dosyalar bundan etkilenmez. Önce `git rm --cached .env` ile takipten çıkar, sonra commit'le.
- [ ] **Sonraki commit'te silmek, geçmişten silmez.** Key eski commit'lerde, fork'larda ve başkalarının klonlarında kalır. GitHub'ın [belgesine](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) göre de ilk adım key'i iptal etmek ya da yenilemek.
- [ ] **Config dosyaları da key taşır.** Freqtrade gibi framework'lerde key ve secret `config.json` içinde duruyor. O alanları boş bırak ve key'i ortam değişkeniyle ver (örneğin `FREQTRADE__EXCHANGE__KEY`, bkz. [Freqtrade](https://www.freqtrade.io/en/stable/configuration/)). Config'i paylaşmadan ya da ekran görüntüsünü almadan önce içine bak.
- [ ] **Commit'ten önce otomatik tarama kur.** [gitleaks](https://github.com/gitleaks/gitleaks) pre-commit hook olarak gizli bilgi içeren commit'i durdurur. `gitleaks git -v .` komutu da tüm geçmişi tarar. GitHub'da repo ayarlarından secret scanning'i aç. Kullanıcılar için push protection varsayılan olarak açık ve public repolara gizli bilgi gönderilmesini durduruyor ([GitHub](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)).
- [ ] **AI asistanıyla kod yazıyorsan commit'ten önce diff'i oku.** GitGuardian'ın 2026 raporuna göre public GitHub'da 2025'te 28,65 milyon yeni gizli bilgi sızdı. AI asistanının ortak yazar olduğu commit'lerde sızıntı oranı genel ortalamanın yaklaşık iki katıydı. MCP config dosyalarında da 24.008 gizli bilgi bulundu ([GitGuardian](https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/)). Key'i prompt'a ya da MCP config'ine düz yazma.

### 4. Sunucu, container ve log'lar

- [ ] **Docker kullanıyorsan `.dockerignore` yaz.** `COPY . .` komutu `.env`'i imajın içine kopyalar. Sonraki satırda silmek de işe yaramaz, dosya önceki katmanda kalır. Truffle Security'nin aktardığı bir araştırmada Docker Hub'daki yaklaşık 400.000 imajın %9'unda gizli bilgi bulundu ([Truffle Security](https://trufflesecurity.com/blog/how-secrets-leak-out-of-docker-images)). `.dockerignore`'a da yukarıdaki satırları ekle, key'i çalışma anında ortam değişkeniyle ver.
- [ ] **Log'a key yazma.** OWASP; access token, şifre ve şifreleme anahtarlarının log'a doğrudan yazılmamasını öneriyor ([OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)). Debug print'leri ve istek/yanıt dökümleri en sık kaçak noktası.
- [ ] **Ekran kaydı ve paylaşımda dikkat.** Açık bir `.env`, terminalde görünen bir key ya da bir commit mesajı videoda okunabilir. Kayda başlamadan önce o pencereleri kapat.

### 5. Çalışırken

- [ ] **Kodda kesin limitler koy.** Maksimum pozisyon büyüklüğü, bot'u durduran günlük kayıp limiti ve bunlardan biri tetiklendiğinde uyarı.
- [ ] **Bot'u elle durdurabileceğin bir yol olsun.** Tek komutla açık emirleri iptal edip bot'u kapatabilmelisin. Bunu bir kez paper hesapta dene.

## Saha notları: bot geliştirirken öğrenilen dersler

Gerçek bot projelerinden, zor yoldan öğrenilmiş dersler. Her biri günlere mal oldu.

- **Önce maliyet kapısını kontrol et.** Her şeyden önce yakalamaya çalıştığın hareketi gidiş-dönüş maliyetle (komisyon + spread + slippage) karşılaştır. Bir proje %0,04–0,10 gidiş-dönüş komisyona karşı %0,033'lük hareketleri hedefliyordu; bu matematiksel olarak imkânsız. R-multiple hesabı yanlış olduğu için kimse fark etmedi. Basit kural: beklenen hareket gidiş-dönüş maliyetin birkaç katı değilse sinyal tetiklenmez.
- **Bir sinyal gerçek olup yine de ekonomik olmayabilir.** Yüksek işlem sıklığına sahip bir sinyal tüm istatistiksel testleri geçip maliyetlerden sonra yine kaybedebilir. İşlem başına başabaş maliyetini ölç.
- **Paper fill gerçek fill değildir.** Çoğu paper modu sinyal fiyatından anında doldurur; "%100 fill oranı" piyasayı değil simülatörü ölçer. Emir açıkken piyasanın senin limit fiyatından gerçekten işlem görüp görmediğini ölç.
- **Limit emirleri adverse selection'a maruz kalır.** Hızlı piyasalarda indirimli bir limit alım emri çoğu zaman tam da fiyat senin aleyhine giderken dolar. Paper trading'deki anlık dolum bunu göstermez.
- **Yazılı bir deneme sayısı tut.** Test ettiğin her hipotez, varyant ve grid hücresi, saf gürültünün üretmesi beklenen Sharpe oranını yükseltir. Belgelenmiş bir çalışmada 102 deneme gürültü çıtasını yıllık yaklaşık 3,1 Sharpe'a çıkardı. Çıtayı sadece **yeni veri** ve **önceden kaydedilmiş (pre-registered) bir hipotez** düşürür.
- **Eleme kriterlerini önceden kaydet.** Fikri reddedecek eşikleri veriye bakmadan önce yaz ve sonradan ayarlama.
- **Her aramaya bir kontrol ekle.** Adaylarının yanında hiçbir şeyi tahmin edemeyecek bir feature'ı da (örneğin saatin dakikası) puanla. Kontrol de bulguların kadar "iyi" görünüyorsa bulguların bir şey ifade etmiyor.
- **Çarpık getirilerde bootstrap kullan.** Kaybın −1, kazancın +19 olduğu durumda (ucuz, düşük olasılıklı pozisyonlar) t-istatistiği yanlış soruya cevap verir. Bootstrap güven aralıkları normallik varsaymaz.
- **Sonuçları en iyi işlem olmadan da raporla.** Tek bir işlem tüm sonucu taşıyabilir. Toplamı her zaman "en iyi işlemi hariç" diye de yazdır.
- **Bir bulguya inanmadan önce onu parçala.** Zaman dilimleri, birini-dışarıda-bırak (leave-one-out) ve fiyat bantları: tesadüf parçalanınca işaret değiştirir, gerçek etki işaretini korur, sadece gücü azalır.
- **Grid başlangıcını tara.** 4 ya da 8 saatlik mumlara geçtiğinde sonuç, gridin hangi saatte başladığına bağlı olabilir. Her fazı yeniden çalıştır; sadece gece yarısı UTC'de çalışıyorsa bu bir artefakttır.
- **Sadece ileri doldur (forward-fill).** Yavaş güncellenen feature'lar (örneğin 5 dakikalık open interest) yalnızca ileri taşınmalı. Geriye doldurmak ya da interpolasyon, işlem yapılamayacak güzel bir backtest üretir ve hiçbir hata vermez.
- **Bayat veriyi reddet.** Her sinyale veri kaynağını, verinin geçerli olduğu zamanı ve sinyal anındaki fiyatı yaz; veri çok eskiyse işlem yapma.
- **Etikete göre eşle, asla sıraya göre değil.** Bir API eşli ID'ler döndürdüğünde (Up/Down sonuç token'ları gibi) onları sonuç etiketlerine göre eşle. Sıraya dayalı bir varsayım bir bot'un tüm işlemlerini ters çevirmişti.

## Sosyal medyadaki trading içeriklerinde uyarı işaretleri

- **"X yaz, bot'u DM'den atayım."** Değer bir kapının arkasında; çoğu zaman arkasında ücretli bir ürün var.
- **Yıllığa uzatılmış kısa testler.** 2–3 aylık bir backtest'ten yıllığa uzatılmış "+%250 ortalama". Kısa ve şanslı bir dönemi bileşik getiriyle yıllığa çevirmek rakamı devasa şişirir.
- **Hayatta kalan hesaplar.** "$1k → $263k." Kazananlar görünür; aynı yöntemle batan binlerce hesap görünmez.
- **Sonuç gibi sunulan backtest.** 100.000 varyantın backtest'inde her zaman muhteşem bir kazanan çıkar. Çoklu test düzeltmesi yoksa bu gürültüdür.
- **"Alpha'yı AI buldu."** AI fikir test etmeyi hızlandırır. Kötü fikri iyi yapmaz; overfit'i de hızlandırır.
- **Doğrulanamayan hikâyeler.** "Bir öğrenci $1'ı $400k yaptı." Kod yok, işlem kaydı yok, yöntem yok.

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part5-tr-dark.svg"><img alt="05/05 Ekler" src="assets/part5-tr-light.svg" width="100%"></picture>

## Proje fikirleri

Gerçek quant becerileri öğreten, portfolyoya konabilecek projeler:

1. **Sahte Bitcoin tuzağı.** Bir AI ajanına, saf gürültüden üretilmiş sentetik Bitcoin fiyatlarında strateji aratın. "Bulduğu" her şey, örtük olarak kaç fikir denediğini gösterir. Sonra gerçek veride bulduklarını deflated Sharpe ratio ile yargılayın. *(Python, vectorbt, Binance public data)*
2. **Order book zihin okuyucu.** Bitcoin order book verisinde küçük bir transformer'ı microprice'ı yenene kadar eğitin, sonra probe'lar ve sparse autoencoder'larla microprice'ı içeride yeniden icat edip etmediğine bakın. *(PyTorch, Binance public data)*
3. **Market maker korku göstergesi.** Gerçek bir Hyperliquid market maker'ının risk iştahını herkese açık kotasyonlarından, fill'lerinden ve envanterinden tahmin edin; ders kitabı modelinin (Avellaneda–Stoikov) nerede kırıldığını bulun. *(Hyperliquid API, SciPy, statsmodels)*
4. **Gizli AI faktörü.** Random matrix theory ile S&P 500 getirilerinden bir "AI faktörü" çıkarın ve onunla sessizce birlikte hareket eden teknoloji dışı hisseleri bulun. *(NumPy, pandas, günlük fiyat kaynağı)*

---

## Lisans notları

Kodu kendi ürününe kopyalayacaksan lisanslar önemlidir:

- **MIT / Apache-2.0 / BSD:** Serbest; lisans bildirimini koru.
- **GPL-3.0** (freqtrade, Lumibot, OctoBot, backtrader): Onların kodunu içeren bir yazılımı dağıtırsan, onu da GPL ile açman gerekir.
- **AGPL-3.0** (OpenAlice, OpenStock, FinceptTerminal, MiroFish): GPL gibi, ama **web servisi olarak çalıştırmak da dağıtım sayılır**. Kodlarını barındırılan (hosted) bir ürüne kopyalamak, o ürünü açık kaynak yapmak demektir.
- **LGPL-3.0** (NautilusTrader): Kütüphaneyi kapalı kaynak koddan kullanabilirsin; kütüphanenin kendisinde yaptığın değişiklikleri paylaşman gerekir.
- **Apache-2.0 + Commons Clause** (vectorbt): Kullanımı ücretsiz, ama değeri büyük ölçüde ondan gelen bir ürünü ya da hizmeti satamazsın.

Bu bir özettir, hukuki tavsiye değildir. Her projenin lisansını oku.

## Güncellemeler

Listedeki değişiklikler, en yenisi üstte. Ayrıntılar commit geçmişinde.

| Tarih | Değişiklik |
|---|---|
| 2026-12-04 | Eklendi: MetaTrader 5 Python paketi (Borsa, broker ve veri API'leri). |
| 2026-12-04 | Güvenlik kontrol listesi genişletildi ve beş gruba ayrıldı: sahte trading bot repoları, `.env.*` ve `.gitignore` tuzakları, git geçmişi, config dosyaları, gitleaks, AI asistanlı commit'ler, Docker, log'lar. Her madde kaynaklı. |
| 2026-12-04 | Yeni görünüm: marka renklerinde banner ve bölüm şeritleri (açık/koyu mod), rozetler, "Buradan başla", "Hangi aracı seçmeli?", önerilen yol diyagramı ve adım açıklamaları, uzun referans listeleri açılır-kapanır. Liste kayıtları değişmedi. |
| 2026-12-04 | Tam kontrol: 45 repo ve 38 link yeniden kontrol edildi. PySR'ın yeni adresi (astroautomata/PySR), iki son commit tarihi ve UpsideOnly açıklaması güncellendi. |
| 2026-12-04 | Tahmin piyasası (prediction market) platformları ve bunlarla ilgili öneriler çıkarıldı: Türkiye'de erişime kapalılar ve yasa dışı bahis kapsamında değerlendiriliyorlar. |
| 2026-12-04 | Ana sayfa Türkçe oldu; İngilizce sürüm artık [README.en.md](README.en.md). |
| 2026-12-03 | Yeni bölüm: [Strateji fikirleri nerede bulunur](#strateji-fikirleri-nerede-bulunur) (SSRN, arXiv, Google Scholar, Quantpedia, arama operatörleri, TradingView). |
| 2026-12-03 | Kontrol: silinen bir repo çıkarıldı, arşive alınan istemciler güncellendi, açıklamalar düzeltildi, [güvenlik kontrol listesi](#herhangi-bir-botu-çalıştırmadan-önce-güvenlik-kontrol-listesi) eklendi. |
| 2026-12-03 | Borsa, broker ve veri API'leri, SDK'lar, saha notları ve temel makaleler eklendi. |
| 2026-12-02 | İlk sürüm: framework'ler, AI desk'leri, quant kütüphaneleri, veri kaynakları, öğrenme planı. |

## Katkıda bulunma

Önerilerini issue ya da pull request olarak gönderebilirsin. Lütfen şunları ekle:

- link ve ne yaptığını anlatan tek satırlık açıklama
- lisans ve son commit tarihi
- birine trading bot yapmakta neden yardımcı olduğu (sadece "popüler" olması yetmez)

Ücretli sinyal, referans linki ve doğrulanamayan performans iddiası kabul edilmez.

## Lisans

Bu liste [CC0 1.0](LICENSE) ile yayınlanmıştır: dilediğin gibi kullanabilirsin. Linklenen projelerin kendi lisansları vardır.
