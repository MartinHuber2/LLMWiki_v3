---

type: system-update project: Berge-3D target\_files:

- 60-PARA/Projects/Berge-3D.md  
- 60-PARA/Tasks/Berge-3D - LED-Quelle recherchieren.md created: 2026-12-09

---

# System-Update: Beleuchtungs-Erkenntnisse & Optionen (ohne Bewegungsmelder) für Berge 3D

## Konstruktive & funktionale Erkenntnisse (Stand 2026-12-09)

- **Gehäuse & Wartungszugang (`box_dxf.py`):** Die 4,0 mm Sperrholzbox (180 × 180 mm) wird als geschlossene Einheit in sich verleimt; das 3D-gedruckte Lithophane-Relief bleibt oben **abnehmbar** und dient als Wartungszugang (kein gesonderter Wartungsdeckel erforderlich).  
- **Kein Bewegungsmelder erforderlich:** Ein PIR-/Bewegungsmelder wird für das Projekt **nicht benötigt** (und wäre hinter dem 3D-Relief ohnehin ungeeignet).  
- **Farbwiedergabe bei Mehrfarben-/Puck-Lösungen:** Bei Farb-/Puck-Lösungen ist **RGBW** oder **RGB \+ CCT (einstellbares Weiß)** einem reinen RGB vorzuziehen, damit Weißtöne für Schnee und Fels nicht unnatürlich wirken und dennoch Stimmungsfarben möglich sind. Für eine gleichmäßige Ausleuchtung der 180 × 180 mm Fläche sind mehrere Lichtpunkte (z. B. 2–3 Pucks) oder ein flaches Backlight-/Diffusor-Panel mit ausreichend Abstand/Streuung sinnvoll.

## Offener Entscheidungspunkt

- Noch offen ist die finale Entscheidung zwischen den drei Betriebsarten:  
  1. **Akku \+ Schalter (+ USB-C-Laden)**  
  2. **Fernsteuerung** (inkl. wiederaufladbarer RGB/RGBW-Puck-Lights)  
  3. **Verkabelte 5V-USB-Stromversorgung** (besonders flach und preisgünstig)

## Günstige Optionen (ohne Bewegungsmelder)

1. **Akku \+ Schalter (+ USB-C):**  
   - *LED Unterbauleuchte Mobina 15 cm (Akku, USB)* (ca. 7,98 €)  
   - *Runde USB-C Akku-Puck-Lights* (ab ca. 7,99 € einzeln / ca. 13–15 € im 3er-Set)  
   - *Ulanzi VL120 LED-Panel (Akku, USB-C)* (ab ca. 33,60 €)  
2. **Fernsteuerung (inkl. wiederaufladbarer Mehrfarben-/RGBW-Puck-Lights):**  
   - *GOODEA.fun Aufladbare RGBW Puck Lights (2er-/3er-Set, 13 Farben inkl. Warmweiß, Fernbedienung \+ Touch, magnetisch)* (ab ca. 12,09 €)  
   - *3er-Set Unterbauleuchte LED Akku RGB & CCT (3000K–6000K, USB-C, Fernbedienung, Timer, magnetisch)* (ca. 22–31 €)  
   - *Bambu Lab Remote Controlled 16-color RGBW Puck Lights (2er-Set, KC007, Fernbedienung, Dimmung, Timer)* (ca. 8,99 € zzgl. 3× AAA)  
3. **Verkabelte 5V-USB-Stromversorgung:**  
   - *Roboter-Bausatz Lithophane LED Panel USB-C 5V dimmbar (120 LEDs, RBS18805)* (ab ca. 4,65–6,38 €)  
   - *Bambu Lab Lithophane LED Backlight Board Kit (KC010, bis 156 × 156 × 3,2 mm, USB mit Dimmer/Schalter)* (ab ca. 9,31 € für 2 Stk. / ca. 15,53–18,99 € für 4 Stk.)  
   - *Bambu Lab LED Lamp Kit-001 (MH001, 5V USB mit Kabelschalter & 3 Farbtemperaturen)* (ca. 10,40–12,79 €)

## Anweisungen für Antigravity beim Ingest

1. Übernimm diese Erkenntnisse und Optionen (ausdrücklich ohne Bewegungsmelder-Optionen) in `60-PARA/Projects/Berge-3D.md` sowie in `60-PARA/Tasks/Berge-3D - LED-Quelle recherchieren.md`.  
2. Halte fest, dass kein Bewegungsmelder benötigt wird und dass bei Mehrfarben-/Puck-Optionen RGBW/CCT-Varianten und eine gleichmäßige Ausleuchtung der 180 × 180 mm Fläche berücksichtigt werden sollen.