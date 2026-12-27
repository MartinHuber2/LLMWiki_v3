---

type: system-update project: Berge-3D target\_files:

- 60-PARA/Projects/Berge-3D.md  
- 60-PARA/Tasks/Berge-3D - LED-Quelle recherchieren.md created: 2026-12-09

---

# System-Update: Beleuchtungs- & Gehäuseentscheidung für Berge 3D

## Getroffene Architekturentscheidung (Stand 2026-12-09)

- **Beleuchtung:** Wiederaufladbares, flaches LED-Element mit integriertem Akku und außenliegendem USB-C-Ladeanschluss (statt wechselbarer Batterien).  
- **Gehäuse & Wartungszugang (`box_dxf.py`):**  
  - Die 4,0 mm Sperrholzbox wird als geschlossene, stabile Einheit in sich verleimt (kein eigener Revisionsboden nötig).  
  - Das 3D-gedruckte Lithophane-Relief bleibt oben **abnehmbar** (Passung/Auflage ohne Verklebung), wodurch im Wartungsfall (z. B. Tausch des LED-Elements oder Schalters) ein direkter Zugang von oben gewährleistet ist.  
  - In `box_dxf.py` wird eine passgenaue Lasercut-Aussparung für den USB-C-Ladeanschluss (sowie ggf. den Ein-/Ausschalter) in einer Seiten-/Rückwand ergänzt.

## Anweisungen für Antigravity beim Ingest

1. Dokumentiere diese Architekturentscheidung samt Begründung in `60-PARA/Projects/Berge-3D.md` (unter Ist-Stand / Aktive Arbeitsschritte).  
2. Aktualisiere den zugehörigen Task (`60-PARA/Tasks/Berge-3D - LED-Quelle recherchieren.md`) auf die konkreten Suchkriterien: flaches USB-C-Akku-LED-Panel (max. \~165–170 mm Außenmaß für 180 × 180 mm Innenmaß, homogene Ausleuchtung mit Diffusor, zugänglicher Schalter).  
3. Ergänze die konstruktiven Anpassungen für `box_dxf.py` (abnehmbare Auflage für das 3D-Relief \+ USB-C-Aussparung).