---

type: project-note status: active created: 2026-12-15 03:32:00 updated: 2026-12-15 03:32:00 tags:

- meta/project  
- informatik/softwarearchitektur  
- business/produktentwicklung summary: Detaillierte Feature-Liste und Produktkonzept für die Buchempfehlungs-WebApp inklusive mehrdimensionaler Bewertung, E-Mail-Digest, Kaufhistorien-Import und E-Book-Bibliotheksabgleich. Rel\_AI: 2 Rel\_User: links: related:  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/\_Uebersicht\_Buchempfehlungen-WebApp]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Konkurrenzanalyse]]"  
  - "[[60-PARA/Projects/Buchempfehlungen-WebApp/Technische-Umsetzung]]"

---

# Features & Produktkonzept

> Gehört zu: [[60-PARA/Projects/Buchempfehlungen-WebApp/\_Uebersicht\_Buchempfehlungen-WebApp\|Projekt: KI-Buchempfehlungen & Bewertungs-WebApp]]

---

## 1. Kernfunktionen (MVP)

### A. Tägliche / wöchentliche Buchempfehlungen nach Kategorien

* Auswahl und Gewichtung konkreter Buchkategorien (z. B. **Science-Fiction**, **Krimi**, **Non-Fiction**).  
* Generierung von z. B. 3–5 kuratierten Vorschlägen pro Durchlauf inklusive kurzer Begründung, warum der Titel zum bisherigen Profil passt.  
* **Lückenlose Historie (`seen_books`):** Jede Empfehlung wird mit Datum und Status (*neu\_empfohlen*, *in\_lektuere*, *gelesen*, *abgelehnt*) gespeichert, sodass kein Titel doppelt vorgeschlagen wird.

### B. Getrennte, mehrdimensionale Bewertung (*Empfehlung* vs. *Buch selbst*)

Um das Empfehlungsmodell präzise zu trainieren, werden zwei Bewertungsebenen strikt getrennt erfasst:

1. **Bewertung der Empfehlung (Proposal-Rating):**  
   * Bewertet, wie gut der *Vorschlag* zum eigenen Profil und Anspruch passt (unabhängig davon, ob das Buch sofort gelesen wird).  
   * **Sterne nach Kriterien** (z. B. *Themenpassung*, *Anspruchsniveau*, *Stil/Format*) \+ **Freitext** (Warum passt/passt der Vorschlag nicht?).  
2. **Bewertung des Buchs selbst (Book-Rating):**  
   * Wird zeitversetzt nach der Lektüre ausgefüllt, ohne die ursprüngliche Vorschlagsbewertung zu überschreiben.  
   * **Sterne nach Kriterien** (z. B. *Argumentation/Story*, *Schreibstil*, *Erkenntnisgewinn/Unterhaltung*) \+ **Freitext**.

### C. E-Mail-Digest mit direkten Bewertungs-Deep-Links

* Automatischer Versand (täglich oder wöchentlich je nach gewähltem Tarif) mit strukturierter Übersicht der neuen Empfehlungen.  
* **Ein-Klick-Deep-Links** unter jedem Buch (*„Empfehlung bewerten"* / *„Buch nach dem Lesen bewerten"*), die mit einem signierten Token direkt das passende Bewertungsformular in der Web-App öffnen.  
* Einfache Steuerung für Frequenzwechsel, Pause und Abmeldung (Double-Opt-in & One-Click-Unsubscribe).

---

## 2. Geplante Mehrwert-Features (Ausbaustufen)

### A. Kaltstart-Profil & Import bestehender Buchkäufe

* **Realitäts-Check:** Plattformen wie Amazon bieten für fremde Web-Apps keinen offenen Live-API-Zugriff auf private Bestellhistorien.  
* **Umsetzung im Produkt:**  
  * **Schneller Start-Fragebogen (Cold-Start):** Neue Nutzer nennen beim Onboarding 3–5 Referenzbücher in ihren Wunschkategorien und bewerten kurz deren Stärken (liefert oft sauberere Signale als ungefilterte Bestelllisten mit Geschenken/Fehlkäufen).  
  * **Freiwilliger Datei-Import:** Upload eigener Exportlisten (CSV/JSON/Tabellen aus Shops oder Lesetrackern), die das Backend auf Buchtitel, Autoren und Genres filtert.

### B. Abgleich mit E-Book-Online-Bibliotheken

* **Nutzer-Mehrwert:** Nutzer hinterlegen ihre genutzten Online-Bibliotheken (z. B. Onleihe, AK-Bibliothek / OverDrive / Libby) und erhalten gezielt Titel, die dort nutzbar sind.  
* **Zweistufiges Verfügbarkeitsmodell:**  
  * *Stufe 1 (Grundsätzlich im Bestand):* Prüfung, ob der Titel im Katalog der gewählten Bibliothek überhaupt geführt wird.  
  * *Stufe 2 (Aktuell ausleihbar):* Live-Status nur dort, wo eine verlässliche Schnittstelle/Abfrage stabil funktioniert (um falsche Zusagen zu vermeiden).  
  * *Fallback:* Anzeige der Suchbegriffe/ISBN für die Bibliothek \+ Checkbox im Formular, ob die Ausleihe geklappt hat.