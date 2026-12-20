---
type: project
status: auto
project_status: active
local_repo: "C:\\Users\\Martin Huber\\Documents\\Antigravity Projekte\\Berge 3D"
github_repo: "https://github.com/MartinHuber2/Berge-3D.git"
created: 2026-12-09 20:23:00
updated: 2026-12-16 15:31:16
tags:
  - meta/project
  - informatik/softwarearchitektur
  - geowissenschaften/regionen/tirol
  - u/berge-3d
links:
  related:
    - "[[99-System/Config/KI-Anweisungen]]"
    - "[[Home]]"
---

# Projekt: Berge 3D (3D-Relief-Studio)

> **Zweck:** Lokales Python-/Web-Projekt zur Erzeugung 3D-druckbarer Bergreliefs (STL), Lithophane-Modelle (STL) und passgenauer, verzinkter 4-mm-Sperrholz-Kästchen (Lasercut-DXF & SVG-Vorschau) aus hochaufgelösten Geländemodellen (u. a. DGM Tirol). Geführt nach dem **Single-File-Steuerungsmuster** gemäß [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]].
> **Lokaler Code-Ordner (bewusst außerhalb von Google Drive):** `C:\Users\Martin Huber\Documents\Antigravity Projekte\Berge 3D` (inkl. lokalem `.venv` und großen GeoTIFF-/STL-/DXF-Dateien).

---

## 1. Ist-Stand (Implementierte Architektur & Features)

### Architektur & Laufzeitumgebung
- **Lokale Python-Umgebung:** Eigenes `.venv` im Projektordner mit `requirements.txt` (`numpy`, `rasterio`, `pyproj`, `scipy`, `numpy-stl`, `matplotlib`, `requests`) sowie `relief_studio/requirements.txt` (zusätzlich `flask`, `pillow`, `ezdxf`).
- **Brücke zum Vault:** Lokale `AGENTS.md` im Code-Ordner verweist jede KI-Session verbindlich auf diese Steuerungsdatei (Scope-Lock) und auf [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]].
- **Versionsverwaltung:** Git-Repository lokal initialisiert (`.gitignore` schließt `.venv/`, `relief_studio/output/` und große Binärdaten aus) und auf GitHub gespiegelt: https://github.com/MartinHuber2/Berge-3D.git (`main`).

### Modul A — Standalone-CLI (`build_brandjoch_stl.py`)
- Erzeugt ein exakt Nord-Süd-ausgerichtetes, quadratisches 3D-Reliefmodell (980 m × 980 m, skaliert auf 180,0 mm × 180,0 mm) rund um das Vordere Brandjoch (2.559 m, Nordkette, Tirol) im Koordinatensystem `EPSG:31254` (MGI / Austria GK West).
- Automatischer Abruf der Höhendaten über den offenen OGC-WCS-2.0.1-Dienst des Landes Tirol (`tiris` / Open Data Österreich, CC BY 4.0 AT) mit lokaler Ablage (`brandjoch_dgm.tif`), 3D-Vorschau (`brandjoch_vorschau.png`), topografischer Karte (`brandjoch_karte.png`) und druckfertiger STL (`vorderes_brandjoch_3d.stl`).

### Modul B — Interaktives 3D-Relief-Studio (`relief_studio/`)
- **Flask-Backend (`app.py`):** Lokaler Webserver mit automatischem Browserstart, CORS-Header-Unterstützung, In-Memory-Terrain-Cache (8 letzte Ausschnitte), **STL-Cache (`STL_CACHE`) & persistente Preset-STL-Ablage (`relief_studio/preset_stls/<id>.stl`, sofortige Wiederverwendung ohne Neuberechnung zwischen STL-Vorschau, Export und gespeicherten Presets via `X-Cache-Hit`)**, Ortssuche mit Multi-Provider-Fallback (Open-Meteo / Nominatim / Photon) sowie Preset-Verwaltung in `presets.json` (inkl. Gelände-Ausschnitt, Drehung, Regler, Box-Gravur und optionaler gespeicherter STL).
- **Höhendaten & STL-Engine (`terrain_processor.py`):**
  - Dreistufige Datenquellen-Priorität: (1) lokale GeoTIFF-Dateien inkl. automatischer CRS-Reprojektion (`EPSG:4326` ↔ `EPSG:31254`), (2) Land-Tirol-WCS (`Coverage1` 5 m / `Coverage7` 50 cm), (3) Open-Meteo Elevation API als weltweiter Fallback; **idempotente Mittelpunkt-/Kantenmittelpunkt-Normalisierung (`normalize_selection_bounds`) ohne Positions-/Größensprung durch Meridiankonvergenz**.
  - Erzeugt wasserdichte STL-Dateien (`build_watertight_stl_bytes`) sowohl für klassische Reliefs als auch für **Lithophane-Modelle** (z. B. 180 mm, konfigurierbare Überhöhung, Sockelhöhe und Helligkeit) und speichert Exporte unter `relief_studio/output/`.
  - **Stützfreier Lithophane-Export (PrusaSlicer-optimiert) & Live-Materialschätzung (`estimate_lithophane_support`, `build_prusa_organic_3mf_bytes`, `build_prusa_3mf_bytes`):**
    - *Einstellbare Seitenwandstärke & Mindestwinkel:* Seitenwandstärke standardmäßig **1,2 mm** (einstellbar `0,8–5,0 mm` statt starrer 3,0 mm), Mindestwinkel zur Horizontalen $\alpha_{\min}$ (`20°–65°`, Standard **`25°`**) steuert Support-Schwellenwert, Innengewölbe-Algorithmus und optionale **blaue 3D-Überhang-Markierung** im Viewer.
    - *Stützfreie Innengewölbe-STL (`support_mode="vault"`, Standardoption) + Tiefengruben-Erkennung:* Formt flache Zonen ($< \alpha_{\min}$) und lokale Mulden ($\le 1{,}5\text{ mm}$) auf der Innenhaut per **Multigrid (80 → 160 → Originalauflösung) + exakter Dreiecks-Steigungs-Projektion** (`_project_triangles_level`, geschützte Mindestwandstärke `0,80 mm`) zu selbsttragenden $\alpha_{\min}$-Gewölben um (`0,00 %` Dreiecke unter `25°` am `320×320`-Brandjoch-DGM). Eine integrierte **Barnes-Priority-Flood-Analyse** (`_detect_floating_islands`) prüft auf isolierte hängende Tiefengruben ($> 1{,}5\text{ mm}$ bzw. unterhalb `min_shell_mm` nicht anhebbar) und bietet bei Bedarf direkt **Option A (Hybrid-STL: gezielte Einzel-Hohlsäulen mit 0,8-mm-Standfußflansch nur unter den Tiefengruben, `vault_island_mode="hybrid_pillars"`)** oder **Option B (Wechsel auf PrusaSlicer-3MF + Organic Support)**.
    - *PrusaSlicer-3MF + Organic Support:* Exportiert die reine hohle Schale als `.3mf` (`slic3rpe:Version3mf = 1`) mit vorkonfiguriertem Organic Support (`support_material_style=organic`, `buildplate_only=1`, `support_material_threshold=α_min`, `contact_distance=0.2`, `interface_layers=2`).
    - *2-Körper-3MF + Lightning-Infill:* Exportiert `Lithophane_Schale` (100 % Infill) + komplementären `Stuetzkern_Lightning` (8 % Lightning-Infill, 0 Boden-/Decklayer, 1 Perimeter) über `Metadata/Slic3r_PE_model.config`.
    - *Herausbrechbare Minimal-Stützsäulen (STL):* Analysiert lokale Minima und Überhänge $> 45^\circ$ auf der Innenhaut und erzeugt wasserdichte, konische Hohlsäulen (unten bis Ø 9,6 mm, oben Ø 5 mm, 0,55 mm Wandstärke, 0,20 mm Sollbruch-Spalt) auf einem **0,8 mm flachen Bodengitter** (2,0 mm breite Stege, ~22 mm Raster + Säulen-Ankerstege, 2,0 mm Luftspalt zur Schaleninnenwand → am Stück nach unten herausziehbar).
    - *Live-Materialschätzung (`/api/lithophane-support-estimate`):* Berechnet für das aktuell geladene Relief Schalengewicht (PLA), Überhanganteil (%) sowie den zusätzlichen PLA-Bedarf (g & %) für Innengewölbe (inkl. Tiefengruben-Diagnose & Hybrid-Säulenabschätzung), Organic Support, Option B (inkl. Säulenanzahl) und Option C.
- **Lasercut-Kästchen-Generator (`box_dxf.py`):**
  - Berechnet 5 verzinkte Bauteile (Boden + Nord-/Süd-/Ost-/West-Wand) für konfigurierbare Materialstärke (Standard: 4,0 mm Sperrholz), wobei alle vier Seitenwände exakt der Geländekontur des 3D-Modells folgen.
  - Exportiert Laserschneider-DXF (`Layer 'SCHNEIDEN'` Rot, `Layer 'GRAVUR'` Blau) sowie eine maßstabsgetreue 2D-SVG-Vorschau inkl. optionaler Vektor-Textgravur pro Wand (`DejaVu Sans`, `DejaVu Serif`, `DejaVu Sans Mono`, fett).
- **Weboberfläche (`static/index.html`):** Kompakt gegliedertes 5-Reiter-Bedienfeld (**Karte**, **3D**, **Druck**, **Box**, **Presets**) ohne langes Scrollen; interaktive Kartenselektion mit **Echtzeit-Quadrat-Zwang beim Eck-Verschieben und Aufziehen** (`constrainSquareCorner` für `L.Edit.Rectangle`, `L.Draw.Rectangle` und gedrehte `L.Polygon`, plus automatische Übernahme offener Edits vor 3D-Erzeugung), 3D-Vorschau, **integrierter 360°-STL-Viewer** (`/api/preview-stl`, frei drehbar inkl. Unterseite/Innenraum, Rechtsklick-Schwenken/Verschieben in Bildschirmebene analog zum 3D-Modell-Viewer, blaue Überhang-Markierung $< \alpha_{\min}$, horizontaler Schnitt-Slider, lokaler `.stl`-Upload), **globales Fortschritts-Overlay mit Live-% und ETA-Restzeitschätzung** (`/api/progress/<job_id>` für STL-/3MF-/DXF-/Gelände-Berechnungen), Warn- & Entscheidungsbox für ausgeprägte Tiefengruben (Option A Hybrid-STL / Option B Organic Support), Preset-Steuerung (inkl. `vaultIslandMode` und STL-Cache-Anzeige) sowie direkter STL-/3MF-/DXF-Export.

### Architekturentscheidungen — Gehäuse & Wartung (Stand 2026-12-09)
- **Verleimte Sperrholzbox mit oberem Wartungszugang (`box_dxf.py`):** Die 4,0-mm-Sperrholzbox wird als geschlossene, stabile Einheit in sich verleimt (kein eigener Revisionsboden nötig).
- **Abnehmbares Lithophane-Relief:** Das 3D-gedruckte Lithophane-Relief bleibt oben abnehmbar (Passung/Auflage ohne Verklebung), wodurch im Wartungsfall (z. B. Tausch von LED-Element oder Schalter) ein direkter Zugang von oben gewährleistet ist.
- **Geplante `box_dxf.py`-Anpassungen:** Abnehmbare Auflage für das 3D-Relief sowie passgenaue Lasercut-Aussparung für den USB-C-Anschluss (und ggf. Ein-/Ausschalter, abhängig von der gewählten Beleuchtungs-Betriebsart).

---

## 2. Aktive Arbeitsschritte (Current Scope)

> Neue Aufgaben werden als atomare `type: task`-Notizen in `60-PARA/Tasks/` mit `project: "Berge-3D"` angelegt (Vorlage: [[99-System/Templates/Template_Task|Template_Task.md]]) und hier live über [[99-System/Views/Tasks.base|Tasks.base]] eingeblendet.

![[99-System/Views/Tasks.base#Berge-3D]]

### Offener Entscheidungspunkt: Beleuchtungs-Betriebsart (Stand 2026-12-09)
Für die Beleuchtung des 180 × 180 mm Lithophane-Bergreliefs (max. ~165–170 mm Außenmaß für das LED-Element, homogene Ausleuchtung mit Diffusor) ist noch zwischen drei Betriebsarten zu entscheiden:

1. **Akku + Schalter + USB-C-Ladeanschluss** *(kabelloser Betrieb, Laden über USB-C-Aussparung in Seiten-/Rückwand)*
   - *LED Unterbauleuchte Akku USB-C 15 cm* (z. B. Mobina Sensor/Schalter 15 cm, ca. 8–10 €)
   - *Runde USB-C Akku-Puck-Lights (3er-Set)* (ca. 9–15 € pro Set, magnetisch/klebend)
   - *Ulanzi VL120* (kompaktes USB-C-Akku-LED-Panel mit Diffusor, ab ca. 33–35 €)
2. **Mit Fernsteuerung (IR/Funk)** *(komfortables Ein-/Ausschalten, Dimmen & Lichtfarbwechsel von außen ohne Schalter-Aussparung)*
   - *3er-Set wiederaufladbare USB-C Puck Lights mit Fernbedienung & Timer* (ca. 9–17 € pro Set)
   - *Bambu Lab Remote Controlled 16-color RGBW Puck Lights (2er-Set, KC007)* (ca. 9 € zzgl. 3× AAA, mit Fernbedienung, Dimmung & Timer)
   - *3er-Set LED-Unterbauleuchten mit Fernbedienung & Timer* (ca. 13–15 €, dimmbar, mit 30-Min.-Timer)
3. **Verkabelte 5V-USB-Stromversorgung** *(Dauerbetrieb am USB-Netzteil/Powerbank, extrem flach & besonders günstig)*
   - *Roboter-Bausatz Lithophane LED Panel USB-C 5V dimmbar (120 LEDs, RBS18805)* (ab ca. 4,65–6,38 €, dimmbar mit direkter USB-C-Buchse)
   - *Bambu Lab Lithophane LED Backlight Board Kit (KC010, 4er-Set)* (ca. 15,50–18,99 € für 4 Boards / ab ca. 9,30 € für 2 Boards, bis 156 × 156 × 3,2 mm, USB-Kabel mit Dimmer/Schalter)
   - *Bambu Lab LED Lamp Kit-001 (MH001) / kompatible 5V-USB-LED-Boards* (ca. 10,40–12,80 €, 5V USB mit Kabelschalter & 3 Farbtemperaturen)

---

## 3. Feature-Backlog (Geplante Ideen & Architektur-Horizont)

- **`box_dxf.py`-Konstruktion für abnehmbares Relief & Anschlüsse:** Umsetzung der abnehmbaren Auflage/Passung für das 3D-Lithophane-Relief sowie der passgenauen Lasercut-Aussparungen für USB-C-Anschluss (und ggf. Schalter), sobald die Beleuchtungs-Betriebsart entschieden ist.
- **Optimale Kastentiefe & Beleuchtungsabstand:** Berechnung bzw. Vorgabe eines sinnvollen Abstands zwischen LED-Ebene und Lithophane-Unterseite abhängig von Reliefhöhe und Abstrahlwinkel (gegen Hotspots).
- **Erweiterter DXF-Export (Montage & Aufstellung):** Optionale Aussparungen für Wandhalterung (Schlüsselloch-Aufhängung) oder steckbare Aufsteller direkt in `box_dxf.py`.
- **Farb- / Multi-Material-Lithophane:** Perspektivische Erweiterung für mehrfarbige Drucke oder kombinierte Geländetexturen.
