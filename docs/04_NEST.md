# Yuva ve taş ekonomisi
Owner: design/physics. Bağımlılık: 02, 03, 05.
Küçük taş hafif/kolay taşınır; yassı taş sağlam taban; yuvarlak taş yuvarlanır; nadir renkli taş estetik ve takas değeri. Her taşın şekil, kütle, sürtünme, fizik collider, tutma noktası vardır. Oyuncu gagasıyla alır, taşır, fiziksel yerleştirir. Yuva hazır model değil, oyuncunun düzenlediği yapı. Dengesiz istif çöker; duvarlar rüzgârı azaltır, yuva su tahliyesi ve çevre güvenliği sağlayabilir. NPC komşular taş toplar/çalabilir, takas veya geri alma/itme mümkün. Alan seçimi risk/av uzaklığı/taş erişimi dengesi.
Performans: sadece aktif taşlar rigid; uyuyan taşlar uyandırılır, sabitlenen taşlar uygun güvenli statik temsil ve kayıt; sahiplik/transform sunucu doğrular. Kaydet/yükle pozisyon ve ID.
Kabul: küçük/yassı/yuvarlak taş davranışı farklı; yuva iki oyuncu tarafından birlikte yapılır; yanlış istif düşer; bir taş iki kere oluşmaz; yuva yeniden yüklenir.
