---

type: project-note status: active created: 2026-12-15 03:32:00 updated: 2026-12-15 03:32:00 tags:

- meta/project  
- informatik/softwarearchitektur  
- informatik/ki/agenten summary: Vergleich der technischen Architektur-Optionen (Web-App vs. Chrome Extension, Backend-Proxy mit eigenem API-Key vs. BYOK/Colab, Datenspeicherung in eigener DB vs. Kunden-Google-Drive). Rel\_AI: 2 Rel\_User: links: related:  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/\_Uebersicht\_Buchempfehlungen-WebApp]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Features-und-Produktkonzept]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Monetarisierung-und-Geschaeftsmodell]]"

---

# Technische Umsetzung & Architekturentscheidungen

> Gehört zu: [[60-PARA/Projects/Buchempfehlungen-WebApp/\_Uebersicht\_Buchempfehlungen-WebApp\|Projekt: KI-Buchempfehlungen & Bewertungs-WebApp]]

---

## 1. Plattformwahl: Webseite (Web-App) statt Chrome Extension

| Kriterium | Webseite / Web-App (Gewählte Lösung) | Chrome Extension |
| :---- | :---- | :---- |
| **Bedienung & UI** | Viel Platz für Sterne-Matrizen (*Empfehlung* vs. *Buch*), Kategorie-Filter und Freitext-Historie; funktioniert auf Desktop, Tablet und Smartphone. | Begrenzter Platz im Popup; auf den Chrome-Browser am Desktop beschränkt. |
| **Wartung & Stabilität** | Unabhängig von fremden Web-Oberflächen und Browser-Store-Reviews. | Greift oft auf DOM fremder Seiten zu – brüchig bei UI-Änderungen von `gemini.google.com`; Manifest-V3-Prüfungen erforderlich. |
| **Onboarding & Zahlung** | Direktes Login, Abo-Verwaltung und E-Mail-Deep-Links ohne Installation. | Zusätzliche Installationshürde \+ externe Zahlungsanbindung nötig. |

*Hinweis zum Companion-Workflow:* Für die Web-App `gemini.google.com` existiert keine offizielle Extension-API zum programmatischen Senden und Auslesen von Chat-Prompts ohne DOM-Manipulation. Daher wird für das kommerzielle Produkt kein brüchiges DOM-Scraping auf Gemini eingesetzt, sondern ein eigenes Backend mit API-Anbindung.

---

## 2. KI-Ausführung: Eigener Backend-Proxy statt Kunden-API-Key oder Colab

* **Warum kein Pflicht-API-Key für Kunden:** Endkunden abbrechen zu lassen, weil sie zuerst einen API-Key beantragen und Abrechnung einrichten müssen, verhindert Akzeptanz. (Ein freiwilliger **BYOK-Modus** – *Bring Your Own Key*, inkl. Gemini API Free Tier – kann höchstens als optionale Power-User-Funktion ergänzt werden.)  
* **Warum nicht Google Colab aus dem Pro-Abo:** Colab (200 Compute Units/Monat im Google AI Pro-Abo) ist eine interaktive Einzelplatz-Umgebung mit Sitzungs-Timeouts und Startlatenz – ungeeignet als dauerhafter Multi-User-Server für Kundenanfragen.  
* **Gewählte Lösung (Backend-Proxy):**  
  * Das eigene Backend verwaltet den **Gemini-API-Key (Paid Tier)** sicher auf dem Server (niemals im Frontend-Code).  
  * Da Buchempfehlungen kurze strukturierte Text-/JSON-Anfragen sind (keine GPU-Jobs), entstehen pro Kunde nur sehr geringe Token-Kosten.  
  * Vor dem Versand/Anzeigen prüft das Backend Titel-Plausibilität und gleicht gegen die Historie ab.

---

## 3. Datenspeicherung: Kompakte eigene Datenbank vs. Kunden-Google-Drive

| Aspekt | Kompakte eigene Datenbank (Gewählt für E-Mail-Digests) | Google Drive des Kunden (OAuth2 `drive.file`) |
| :---- | :---- | :---- |
| **Hintergrund-E-Mails (Cronjobs)** | **Sehr stabil:** Der Server hat jederzeit Zugriff auf E-Mail-Adresse, Frequenz, Sperrliste und verdichtetes Bewertungsprofil. | **Aufwendig & fehleranfällig:** Erfordert Offline-OAuth (`refresh_token`) auf dem Server; Widerruf oder Token-Ablauf stoppt den Versand. |
| **Datenschutz & Verantwortung** | Daten liegen auf eigener Infrastruktur (DSGVO-Pflichten, Backups, Zugriffsschutz nötig). | Daten bleiben im Konto des Kunden, aber OAuth-Verifizierung bei Google ist erforderlich. |
| **Fazit** | Für tägliche/wöchentliche Hintergrund-E-Mails und Deep-Link-Formulare die deutlich wartungsärmere Architektur. | Sinnvoll nur bei rein clientseitigen Tools ohne serverseitige Hintergrund-Jobs. |

---

## 4. Bausteine der Zielarchitektur

1. **Frontend (Web-App):** Login/Konto, Kategorie-Auswahl, Dashboard mit Historie, Bewertungsformulare (*Empfehlung* & *Buch*), Abo-Einstellungen.  
2. **Backend & API-Proxy:** Authentifizierung, Lizenz-/Kontingentprüfung, Prompt-Generator (mit verdichtetem Bewertungsprofil \+ Anti-Duplikat-Liste), Gemini-API-Client, Plausibilitätsprüfung.  
3. **Datenbank:** Nutzerprofil, Abo-Status/Frequenz, `seen_books` (Historie), `proposal_ratings` (Sterne \+ Freitext), `book_ratings` (Sterne \+ Freitext).  
4. **Scheduler & E-Mail-Versand:** Zeitgesteuerter Job (täglich/wöchentlich) \+ Transactional-Email-Dienst (z. B. Resend, Postmark, Brevo oder Amazon SES mit SPF/DKIM/DMARC) und signierte Deep-Links.