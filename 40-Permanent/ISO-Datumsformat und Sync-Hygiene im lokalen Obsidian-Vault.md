---
type: permanent
tags:
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
summary: Technische Basisregeln für Obsidian-Vaults: ISO-Datumsformat YYYY-MM-DD für chronologische Sortierung, verpflichtende Daily-Note-Template-Header, Attachments-Ordner und strenge Trennung zwischen Obsidian Sync und Cloud-Ordnern.
tier: core
Rel_AI: 5
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)]]"
  related:
    - "[[Capture Now, Organize Later und tägliche Planungs-Review-Routine]]"
    - "[[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]"
created: 2026-12-05 08:55:00
updated: 2026-12-05 08:55:00
status: auto
---

# ISO-Datumsformat und Sync-Hygiene im lokalen Obsidian-Vault

Für einen störungsfreien Betrieb zwischen Mensch, Obsidian und KI-Skripten definiert Paul O'Malley (2026) vier technische Konfigurationsregeln im Core-Setup ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=621s" title="00:10:21">(V)</a>):

1. **ISO-Datumsformat (`YYYY-MM-DD`) in Daily Notes:** Da Dateisysteme alphabetisch sortieren, stimmt die lexikographische Reihenfolge bei konsequenter Jahr-Monat-Tag-Notation exakt mit der chronologischen Abfolge überein — Tagesnotizen ordnen sich ohne manuelle Pflege von alt nach neu ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=630s" title="00:10:30">(V)</a>).
2. **Verbindliche Template-Header & zentrale Speicherorte:** Daily Notes werden gesammelt in `Inbox/Daily Notes` unter Verwendung von `Metadata/Templates/Daily Note` angelegt, weil KI-Befehle wie *Morning Plan* gezielt nach fest definierten Überschriften in dieser Vorlage suchen und ohne sie fehlschlagen. Neue Notizen landen standardmäßig in `Inbox/`, neue Medien in `Attachments/`, damit Inhaltsordner sauber bleiben ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=658s" title="00:10:58">(V)</a>).
3. **Strikte Sync-Trennung (Entweder-Oder):** Für die Synchronisation zwischen Desktop und Smartphone (iPhone/Android/Mac/Windows) stehen *Obsidian Sync* (kostenpflichtig, nahtlos) oder das Ablegen des Vault-Ordners in *Google Drive / iCloud Drive* (kostenlos) zur Wahl. **Kritisches Verbot:** Niemals beides parallel aktivieren (z. B. Vault in iCloud legen und zusätzlich Obsidian Sync einschalten), da konkurrierende Synchronisationsdienste zu Datenkorruption führen ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=746s" title="00:12:26">(V)</a>).
