# Windows MAC Changer MCP Server

Diller: [English](README.en.md) | [Türkçe](README.tr.md) | [Deutsch](README.de.md)

### Türkçe

Bu, Windows'ta MAC adreslerini yönetmek için araçlar sağlayan ve Claude gibi yapay zekâ asistanlarıyla kullanım için tasarlanmış bir FastMCP sunucusudur. Popüler Linux `macchanger` aracının Windows karşılığı olarak çalışır.

Sunucu, aşağıdaki işlevleri sağlamak için yerel Windows PowerShell komutlarını sarmalar:

- **Ağ arayüzlerini listele**: Mevcut ağ bağdaştırıcılarını keşfeder.
- **MAC adresini göster**: Bir arayüzün mevcut MAC adresini görüntüler.
- **Rastgele MAC ata**: Yeni, rastgele oluşturulmuş bir MAC adresi atar.
- **Belirli MAC ata**: Sizin belirttiğiniz belirli bir MAC adresini atar.
- **MAC'i sıfırla**: Orijinal, fabrika çıkışlı donanım MAC adresini geri yükler.

#### 🚨 ÖNEMLİ: Yönetici Ayrıcalıkları Gerekir 🚨

Bir MAC adresini değiştirmek için bu betik **Yönetici ayrıcalıklarıyla çalıştırılmalıdır**.

Bu sunucuyu Claude Desktop gibi bir yapay zekâ asistanıyla kullanırken, araçların doğru çalışması için istemci uygulamasını (örn. `Claude.exe`) Yönetici olarak çalıştırmalısınız.

- **Yönetici olarak çalıştırmak için**: Uygulama simgesine sağ tıklayın ve "Yönetici olarak çalıştır" seçeneğini seçin.

Yalnızca bilgi okuma işlemleri (örn. `show_mac` veya `list_interfaces`) özel ayrıcalık gerektirmez.

#### Kurulum ve Kullanım

1.  **Kodu Kaydedin**: Verilen `windows_macchanger_mcp.py` dosyasını bilgisayarınıza kaydedin.
2.  **FastMCP'yi Kurun**: Henüz kurulu değilse `fastmcp` kütüphanesini yükleyin.
    ```bash
    pip install fastmcp
    ```
3.  **Sunucuyu Claude'a Kurun**: `fastmcp` komut satırı aracını kullanarak sunucuyu Claude Desktop'a kurun. Bir terminal açın (tercihen Yönetici olarak) ve şunu çalıştırın:
    ```bash
    fastmcp install claude-desktop path\to\your\windows_macchanger_mcp.py
    ```
4.  **Claude'u Yeniden Başlatın**: Claude Desktop uygulamasını tamamen kapatıp yeniden başlatın (MAC adreslerini değiştirmeyi planlıyorsanız Yönetici olarak çalıştırdığınızdan emin olun).

Artık Claude'a "ağ arayüzlerimi listele" veya "Wi‑Fi bağdaştırıcım için rastgele bir MAC adresi ata" gibi görevler yaptırabilirsiniz.


