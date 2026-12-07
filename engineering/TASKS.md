# Ajan görev kuyruğu
Durumlar: TODO / IN_PROGRESS / BLOCKED / DEVICE_PENDING / DONE. 2026-12-07: tüm uygulama görevleri TODO, sadece plan yazıldı.
| ID | Görev | Owner | Bağımlılık | Durum | Kabul |
|---|---|---|---|---|---|
| P00-01 | Motor sürümü/renderer seç, boş proje | architecture | - | TODO | headless import + Android export spike |
| P00-02 | CI ve benchmark iskeleti | QA/performance | P00-01 | TODO | smoke + ölçüm schema |
| P01-01 | Girdi/kamera/yürüme | physics/UX | P00-02 | TODO | multitouch ve kontrol |
| P01-02 | Kayma, eğim, çarpışma, toparlanma | physics | P01-01 | TODO | tekrar testleri |
| P02-01 | Oda ve otoriteli snapshot | network | P01-02 | TODO | iki istemci, RTT/kayıp |
| P02-02 | Mikrofon codec/transport spike | voice | P02-01 | TODO | iki cihaz ve mute |
| P03-01 | Yumurta fizik/hasar/sıcaklık | physics | P02-01 | TODO | durum ve darbe testi |
| P03-02 | Hassas transfer ve kurtarma | physics/network | P03-01,P02-02 | TODO | tek sahiplik ve 100 aktarım |
| P03-03 | Vertical slice playtest | QA | P03-02 | TODO | iki oyuncu eğlence + mobil ölçüm |
| P04-01 | Taş ve yuva | physics/design | P03-03 | TODO | fizik ve kayıt |
| P05-01 | Buz, fırtına, ısı | world | P04-01 | TODO | ortak tehlike |
| P06-01 | Yüzme ve av | physics/AI | P05-01 | TODO | su, oksijen, balık |
| P07-01 | NPC ve yırtıcılar | AI | P06-01 | TODO | pusu/kaçış |
| P08-01 | Yavru ve aile | design/AI | P07-01 | TODO | büyüme ve bakım |
| P09-01 | Dünya, içerik, release hazırlığı | integration | P08-01 | TODO | QA ve cihaz gate |
Her fazın alt görevleri başlamadan ayrıştırılır. Sıradaki tek görev P00-01.
