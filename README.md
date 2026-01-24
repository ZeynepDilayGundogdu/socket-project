Socket-Based Error Detection & Data Communication Simulation
Bu proje, Python Soket Programlama kullanılarak geliştirilmiş, veri iletimi sırasında oluşabilecek hataları tespit eden ve simüle eden bir istemci-sunucu (Client-Server) uygulamasıdır.

- Özellikler
Proje, verinin kaynaktan hedefe iletilirken bozulup bozulmadığını kontrol etmek için dört temel hata algılama algoritmasını destekler:

Parity Check (Tek/Çift Eşlik Denetimi)

2D Parity Check (İki Boyutlu Eşlik Denetimi)

CRC16 (Döngüsel Artıklık Denetimi)

Hamming Code (Hata Algılama ve Düzeltme)

- Çalışma Mantığı
Client1: Gönderilecek metni alır, seçilen yönteme göre kontrol bitlerini (checksum/parity) hesaplar ve sunucuya iletir.

Server: Aracı görevi görür. İletim sırasında veri bütünlüğünü test etmek amacıyla veriyi bilerek manipüle eder (bit seviyesinde bozma işlemi yapar).

Client2: Bozulmuş veriyi ve orijinal kontrol bitlerini alır. Aynı algoritma ile kendi hesaplamasını yapar ve verinin bozuk olup olmadığını (DATA CORRUPTED) kullanıcıya bildirir.

- Nasıl Çalıştırılır?
Aynı dizin içerisinde üç farklı terminal açarak şu komutları sırasıyla çalıştırın:

Bash
# 1. Sunucuyu başlatın
python server.py

# 2. Alıcı istemciyi başlatın
python client2.py

# 3. Gönderici istemciyi başlatın
python client1.py
