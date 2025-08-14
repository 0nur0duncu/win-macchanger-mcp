# Windows MAC Changer MCP Server

Sprachen: [English](README.en.md) | [Türkçe](README.tr.md) | [Deutsch](README.de.md)

### Deutsch

Dies ist ein FastMCP-Server, der Tools zum Verwalten von MAC-Adressen unter Windows bereitstellt, entwickelt für die Nutzung mit KI-Assistenten wie Claude. Er fungiert als Windows-Äquivalent zum beliebten Linux-Tool `macchanger`.

Der Server kapselt native Windows PowerShell-Befehle und bietet folgende Funktionen:

- **Netzwerkschnittstellen auflisten**: Verfügbare Netzwerkadapter ermitteln.
- **MAC-Adresse anzeigen**: Aktuelle MAC-Adresse einer Schnittstelle anzeigen.
- **Zufällige MAC setzen**: Neue, zufällig generierte MAC-Adresse zuweisen.
- **Spezifische MAC setzen**: Eine von Ihnen angegebene MAC-Adresse zuweisen.
- **MAC zurücksetzen**: Ursprüngliche, werksseitige Hardware-MAC-Adresse wiederherstellen.

#### 🚨 WICHTIG: Administratorrechte erforderlich 🚨

Zum Ändern einer MAC-Adresse muss dieses Skript **mit Administratorrechten** ausgeführt werden.

Wenn Sie diesen Server mit einem KI-Assistenten wie Claude Desktop verwenden, müssen Sie die Client-Anwendung (z. B. `Claude.exe`) als Administrator ausführen, damit die Tools korrekt funktionieren.

- **Als Administrator ausführen**: Klicken Sie mit der rechten Maustaste auf das Anwendungssymbol und wählen Sie "Als Administrator ausführen".

Lesevorgänge (z. B. `show_mac` oder `list_interfaces`) erfordern keine besonderen Rechte.

#### Einrichtung & Verwendung

1.  **Code speichern**: Speichern Sie die Datei `windows_macchanger_mcp.py` auf Ihrem Computer.
2.  **FastMCP installieren**: Installieren Sie die Bibliothek `fastmcp`, falls noch nicht vorhanden.
    ```bash
    pip install fastmcp
    ```
3.  **Server in Claude installieren**: Verwenden Sie das `fastmcp`-Kommandozeilentool, um den Server für Claude Desktop zu installieren. Öffnen Sie ein Terminal (nach Möglichkeit als Administrator) und führen Sie aus:
    ```bash
    fastmcp install claude-desktop path\to\your\windows_macchanger_mcp.py
    ```
4.  **Claude neu starten**: Schließen Sie die Anwendung Claude Desktop vollständig und starten Sie sie neu (führen Sie sie als Administrator aus, wenn Sie MAC-Adressen ändern möchten).

Sie können die Tools in Claude nun verwenden, indem Sie Aufgaben wie "meine Netzwerkschnittstellen auflisten" oder "eine zufällige MAC-Adresse für meinen WLAN-Adapter setzen" anfordern.


