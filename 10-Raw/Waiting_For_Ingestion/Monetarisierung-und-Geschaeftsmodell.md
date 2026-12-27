---

type: project-note status: active created: 2026-12-15 03:32:00 updated: 2026-12-15 03:32:00 tags:

- meta/project  
- business/geschaeftsmodell  
- business/produktentwicklung summary: Preismodell, Kostenkontrolle und Monetarisierungsstrategie für die Buchempfehlungs-WebApp auf Basis eines gestaffelten Frequenz-Abos. Rel\_AI: 2 Rel\_User: links: related:  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/\_Uebersicht\_Buchempfehlungen-WebApp]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Konkurrenzanalyse]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Technische-Umsetzung]]"

---

# Monetarisierung & Geschäftsmodell

> Gehört zu: [[60-PARA/Projects/Buchempfehlungen-WebApp/\_Uebersicht\_Buchempfehlungen-WebApp\|Projekt: KI-Buchempfehlungen & Bewertungs-WebApp]]

---

## 1. Gewähltes Preismodell: Gestaffeltes Frequenz-Abo (Tiered Subscription)

Für ein gewohnheitsbasiertes Empfehlungs-Tool mit laufenden API- und E-Mail-Kosten ist ein **gestaffeltes Abo nach Versandfrequenz** deutlich besser geeignet als ein kompliziertes Token-Metering für Endkunden.

| Tarifstufe | Leistungsumfang | Zielgruppe | Kostenlogik |
| :---- | :---- | :---- | :---- |
| **Basis (Wöchentlich)** | 1x pro Woche E-Mail-Digest (3–5 Bücher), Kategorie-Filter, getrennte Bewertung (*Empfehlung* vs. *Buch*), Anti-Duplikat-Historie | Gelegenheits- und Genussleser, die in Ruhe auswählen und nachpflegen | Nur \~1/7 der API- und Versandkosten im Vergleich zum täglichen Tarif; hohe Marge bei niedrigem Einstiegspreis |
| **Plus (Täglich)** | Täglicher E-Mail-Digest, erweiterte Kategorie-Gewichtung, begrenztes Kontingent für manuelle Extra-Vorschläge | Vielleser und aktive Kuratoren | Höherer Monatspreis deckt die 7-fache Digest-Frequenz sicher ab |

*Einstieg statt Dauer-Gratis-Tarif:* Ein zeitlich begrenzter Testzeitraum oder Probe-Digest verhindert dauerhafte ungedeckte API-Kosten durch kostenlose Accounts.

---

## 2. Stellschrauben zur Kosten- & Margensicherung

1. **Kontext-Verdichtung im Prompt:** Statt bei jedem Durchlauf alle jemals geschriebenen Freitexte und die gesamte Buchliste ungekürzt an die Gemini API zu senden, übergibt das Backend ein **verdichtetes Präferenz-Profil** plus eine **kompakte Sperrliste** (`seen_books`). Das hält Input-Tokens niedrig und stabilisiert die Antwortqualität.  
2. **Nutzungsobergrenzen (Fair-Use-Caps):** Auch im täglichen Tarif begrenzt ein klares Kontingent (z. B. 1 automatischer Digest/Tag \+ max. X manuelle Nach-Empfehlungen/Monat) das Risiko durch Extremnutzer.  
3. **Gezielte Modellwahl:** Schnelle, kosteneffiziente Modelle (z. B. Gemini Flash-Klasse) für die strukturierte Generierung nutzen; teurere Zusatzfunktionen nur dort aktivieren, wo sie messbar besseren Nutzen bringen.  
4. **Zahlungs- und Steuerabwicklung:** Einsatz eines *Merchant of Record* (z. B. Lemon Squeezy) oder von Stripe mit EU-Umsatzsteuer-/OSS-Abwicklung für den Verkauf an Privatkunden in Österreich und der EU.