---

type: project status: active project\_status: active created: 2026-12-15 03:32:00 updated: 2026-12-15 03:32:00 tags:

- meta/project  
- informatik/softwarearchitektur  
- informatik/ki/agenten  
- business/produktentwicklung summary: Projektübersicht für eine kommerzielle Web-App zur täglichen/wöchentlichen KI-gestützten Buchempfehlung mit getrennter Vorschlags- und Buchbewertung, E-Mail-Digest und Bibliotheks-/Historienabgleich. Rel\_AI: 1 Rel\_User: links: related:  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Konkurrenzanalyse]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Features-und-Produktkonzept]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Technische-Umsetzung]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Monetarisierung-und-Geschaeftsmodell]]"  
  - "[[Home]]"

---

# Projekt: KI-Buchempfehlungen & Bewertungs-WebApp

> **Ziel:** Entwicklung und Vermarktung einer Web-App, die Nutzern regelmäßig (täglich oder wöchentlich, auch per E-Mail-Digest) kuratierte Buchempfehlungen liefert, Duplikate strikt vermeidet und durch eine getrennte Sterne- und Freitext-Bewertung (*Empfehlung* vs. *Buch selbst*) kontinuierlich dazulernt – ohne dass Endkunden selbst einen API-Key einrichten müssen.

---

## Projektstruktur & Teilbereiche

* **[[60-PARA/Projects/Buchempfehlungen-WebApp/Konkurrenzanalyse\|Konkurrenzanalyse]]** – Einordnung gegenüber Goodreads, The StoryGraph, KI-Bookfindern, allgemeinen KI-Chats und DIY-Lösungen; Bewertung des Nischenpotenzials.  
* **[[60-PARA/Projects/Buchempfehlungen-WebApp/Features-und-Produktkonzept\|Features & Produktkonzept]]** – Kernfunktionen (Kategorien, getrennte Bewertung von Vorschlag und Buch, Anti-Duplikat-Historie, E-Mail-Digest) sowie Ausbauideen (Kaufhistorien-Import, E-Book-Online-Bibliotheken).  
* **[[60-PARA/Projects/Buchempfehlungen-WebApp/Technische-Umsetzung\|Technische Umsetzung]]** – Architekturvergleich (Webseite vs. Chrome Extension, Companion-Workflow, Backend-Proxy mit eigenem API-Key vs. BYOK/Colab, Datenspeicherung in eigener DB vs. Kunden-Google-Drive).  
* **[[60-PARA/Projects/Buchempfehlungen-WebApp/Monetarisierung-und-Geschaeftsmodell\|Monetarisierung & Geschäftsmodell]]** – Gestaffeltes Frequenz-Abo (Wöchentlich vs. Täglich), API-Kostenkontrolle, Token-Verdichtung und Zahlungsabwicklung.

---

## Ist-Stand (Erarbeitet im Brainstorming vom 2026-12-15)

- [x] Grundkonzept und Kernproblem (kein API-Key-Zwang für Endkunden) geklärt  
- [x] Architektur-Entscheidung zugunsten einer **Web-App mit Backend-Proxy** (statt Chrome Extension oder Colab-Backend) getroffen  
- [x] Speicher-Strategie für automatische E-Mail-Digests (**kompakte eigene Datenbank** statt nächtlichem Google-Drive-OAuth-Zugriff) herausgearbeitet  
- [x] Konkurrenzlandschaft, Nischenpotenzial und gestaffeltes Frequenz-Abo-Modell definiert  
- [x] Erweiterte Mehrwert-Ideen (Kaufhistorie/Onboarding-Profil sowie Verfügbarkeit in E-Book-Online-Bibliotheken) auf Machbarkeit geprüft

---

## Aktive Arbeitsschritte (Nächste Meilensteine)

- [ ] **Datenmodell & Bewertungsmatrizen finalisieren:** Konkrete Sterne-Kategorien für *Empfehlungsbewertung* und *Buchbewertung* (jeweils für Science-Fiction, Krimi, Non-Fiction) festlegen.  
- [ ] **MVP-Tech-Stack & Hosting bestimmen:** Auswahl von Frontend/Backend, Datenbank, Cronjob-Runner, Transactional-Email-Dienst und Gemini-API-Anbindung.  
- [ ] **Prompt-Verdichtungslogik entwerfen:** Struktur für die kompakte Übergabe von Historie (`seen_books`), Kategorie-Sternen und Freitexten an die Gemini API definieren.  
- [ ] **Ersten Prototyp & Testleser-Validierung starten:** Web-App \+ wöchentlichen/täglichen E-Mail-Digest mit Deep-Links zum Bewertungsformular aufsetzen und mit einer kleinen Testgruppe prüfen.

---

## Feature-Backlog (Ausbaustufen)

- [ ] Optionaler Import von Buch-Exportlisten (CSV/JSON) bzw. strukturiertes Cold-Start-Onboarding über 3–5 Referenzbücher  
- [ ] Integration von E-Book-Online-Bibliotheken (z. B. Onleihe / OverDrive/Libby) inkl. zweistufiger Verfügbarkeitsprüfung (*im Bestand* vs. *aktuell ausleihbar*) und manuellem Fallback  
- [ ] Optionaler BYOK-Modus (Bring Your Own Key) für technikaffine Power-User