---
type: task
title: "LED-Quelle für Lithophane-Box recherchieren"
project: "Berge-3D"
status: "Backlog"
priority: "mittel"
due: ""
assignee: ""
source_note: "[[60-PARA/Projects/Berge-3D]]"
created: 2026-12-09
---

# LED-Quelle für Lithophane-Box recherchieren

## Ziel & Kontext

- **Quelle / Kontext:** [[60-PARA/Projects/Berge-3D|Projekt: Berge 3D]] (180 mm × 180 mm Lithophane-Relief in in sich verleimter 4,0-mm-Sperrholzbox mit oben abnehmbarem 3D-Druck-Relief als Wartungszugang)
- **Suchkriterien:** Flaches LED-Element (max. ~165–170 mm Außenmaß für 180 × 180 mm Innenmaß), homogene Ausleuchtung mit Diffusor ohne Hotspots, geringe Wärmeentwicklung, zugänglicher Schalter bzw. Fernbedienung sowie definierte Maße für die Lasercut-Aussparung (USB-C / Schalter) in `box_dxf.py`.
- **Offene Entscheidung & Ergebnis:** Festlegung der Betriebsart — **(1) Akku + Schalter + USB-C**, **(2) Fernsteuerung (IR/Funk)** oder **(3) verkabelte 5V-USB-Stromversorgung** — und Auswahl des konkreten Modells.

## Recherchierte Kandidaten (Stand 2026-12-09)

1. **Akku + Schalter + USB-C:**
   - *LED Unterbauleuchte Akku USB-C 15 cm* (z. B. Mobina Sensor/Schalter 15 cm, ca. 8–10 €)
   - *Runde USB-C Akku-Puck-Lights (3er-Set)* (ca. 9–15 € pro Set, magnetisch/klebend)
   - *Ulanzi VL120* (kompaktes USB-C-Akku-LED-Panel mit Diffusor, ab ca. 33–35 €)
2. **Mit Fernsteuerung (IR/Funk):**
   - *3er-Set wiederaufladbare USB-C Puck Lights mit Fernbedienung & Timer* (ca. 9–17 € pro Set)
   - *Bambu Lab Remote Controlled 16-color RGBW Puck Lights (2er-Set, KC007)* (ca. 9 € zzgl. 3× AAA, mit Fernbedienung, Dimmung & Timer)
   - *3er-Set LED-Unterbauleuchten mit Fernbedienung & Timer* (ca. 13–15 €, dimmbar, mit 30-Min.-Timer)
3. **Verkabelte 5V-USB-Stromversorgung (besonders flach & günstig):**
   - *Roboter-Bausatz Lithophane LED Panel USB-C 5V dimmbar (120 LEDs, RBS18805)* (ab ca. 4,65–6,38 €, dimmbar mit direkter USB-C-Buchse)
   - *Bambu Lab Lithophane LED Backlight Board Kit (KC010, 4er-Set)* (ca. 15,50–18,99 € für 4 Boards / ab ca. 9,30 € für 2 Boards, bis 156 × 156 × 3,2 mm, USB-Kabel mit Dimmer/Schalter)
   - *Bambu Lab LED Lamp Kit-001 (MH001) / kompatible 5V-USB-LED-Boards* (ca. 10,40–12,80 €, 5V USB mit Kabelschalter & 3 Farbtemperaturen)

## Notizen & Verlauf

- **2026-12-09:** Als Task im Status `Backlog` (Priorität `mittel`) angelegt.
- **2026-12-09 (System-Updates eingearbeitet):** Suchkriterien präzisiert (max. 165–170 mm, Diffusor, abnehmbares Relief als oberer Wartungszugang) und 9 Kandidaten aus 3 Betriebsarten übernommen. Offener Punkt: Auswahl der Betriebsart definiert endgültige Aussparungen in `box_dxf.py`.
