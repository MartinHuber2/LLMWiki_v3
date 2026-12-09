---
type: project
status: auto
project_status: active
local_repo: "C:\\Users\\Martin Huber\\Documents\\Antigravity Projekte\\Berge 3D"
created: 2026-12-09 20:23:00
updated: 2026-12-09 20:28:00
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

### Modul A — Standalone-CLI (`build_brandjoch_stl.py`)
- Erzeugt ein exakt Nord-Süd-ausgerichtetes, quadratisches 3D-Reliefmodell (980 m × 980 m, skaliert auf 180,0 mm × 180,0 mm) rund um das Vordere Brandjoch (2.559 m, Nordkette, Tirol) im Koordinatensystem `EPSG:31254` (MGI / Austria GK West).
- Automatischer Abruf der Höhendaten über den offenen OGC-WCS-2.0.1-Dienst des Landes Tirol (`tiris` / Open Data Österreich, CC BY 4.0 AT) mit lokaler Ablage (`brandjoch_dgm.tif`), 3D-Vorschau (`brandjoch_vorschau.png`), topografischer Karte (`brandjoch_karte.png`) und druckfertiger STL (`vorderes_brandjoch_3d.stl`).

### Modul B — Interaktives 3D-Relief-Studio (`relief_studio/`)
- **Flask-Backend (`app.py`):** Lokaler Webserver mit automatischem Browserstart, CORS-Header-Unterstützung, In-Memory-Terrain-Cache (8 letzte Ausschnitte), Ortssuche über Komoot Photon (OSM-basiert, auf Tirol/Alpen optimiert) sowie Preset-Verwaltung in `presets.json` (u. a. *Brandjoch Box*, *Brandjoch Rock*).
- **Höhendaten & STL-Engine (`terrain_processor.py`):**
  - Dreistufige Datenquellen-Priorität: (1) lokale GeoTIFF-Dateien inkl. automatischer CRS-Reprojektion (`EPSG:4326` ↔ `EPSG:31254`), (2) Land-Tirol-WCS (`Coverage1` 5 m / `Coverage7` 50 cm), (3) Open-Meteo Elevation API als weltweiter Fallback.
  - Erzeugt wasserdichte STL-Dateien (`build_watertight_stl_bytes`) sowohl für klassische Reliefs als auch für **Lithophane-Modelle** (z. B. 180 mm, konfigurierbare Überhöhung, Sockelhöhe und Helligkeit) und speichert Exporte unter `relief_studio/output/`.
- **Lasercut-Kästchen-Generator (`box_dxf.py`):**
  - Berechnet 5 verzinkte Bauteile (Boden + Nord-/Süd-/Ost-/West-Wand) für konfigurierbare Materialstärke (Standard: 4,0 mm Sperrholz), wobei alle vier Seitenwände exakt der Geländekontur des 3D-Modells folgen.
  - Exportiert Laserschneider-DXF (`Layer 'SCHNEIDEN'` Rot, `Layer 'GRAVUR'` Blau) sowie eine maßstabsgetreue 2D-SVG-Vorschau inkl. optionaler Vektor-Textgravur pro Wand (`DejaVu Sans`, `DejaVu Serif`, `DejaVu Sans Mono`, fett).
- **Weboberfläche (`static/index.html`):** Interaktive Kartenselektion, 3D-Vorschau (inkl. optionaler Kästchen-Vorschau, Flat-Shading, Snow/Rock- und Lithophane-Modus), Preset-Steuerung sowie direkter STL-/DXF-Export.

---

## 2. Aktive Arbeitsschritte (Current Scope)

> Neue Aufgaben werden als atomare `type: task`-Notizen in `60-PARA/Tasks/` mit `project: "Berge-3D"` angelegt (Vorlage: [[99-System/Templates/Template_Task|Template_Task.md]]) und hier live über [[99-System/Views/Tasks.base|Tasks.base]] eingeblendet.

![[99-System/Views/Tasks.base#Berge-3D]]

---

## 3. Feature-Backlog (Geplante Ideen & Architektur-Horizont)

- **Wechselbare LED-Quelle (wartbare Kästchen-Konstruktion):** Konstruktive Lösung im 4-mm-Sperrholzkästchen (`box_dxf.py`), damit die LED-Quelle ohne Zerstörung des Gehäuses getauscht werden kann (z. B. verschraubter/geklemmter Boden, Einschub- oder Magnethalterung statt vollflächig verleimtem Boden; inklusive Kabel-/USB-C-Durchführung).
- **Akku-Integration (kabelloser Betrieb):** Einbau einer wiederaufladbaren Stromversorgung im Kästchen (inkl. USB-C-Ladebuchse, Ein-/Ausschalter und Schutzschaltung/BMS). Konstruktive Abwägung gegenüber USB-Netzbetrieb: Bauraum, Laufzeit, Wärmeabfuhr/Sicherheit im Holzkästchen; ggf. kombinierbar mit wartbarem Boden über geschützte 18650-Zelle oder flache Standard-Powerbank.
- **Optimale Kastentiefe & Beleuchtungsabstand:** Berechnung bzw. Vorgabe eines sinnvollen Abstands zwischen LED-Ebene und Lithophane-Unterseite abhängig von Reliefhöhe und Abstrahlwinkel (gegen Hotspots).
- **Erweiterter DXF-Export (Montage & Aufstellung):** Optionale Aussparungen für Wandhalterung (Schlüsselloch-Aufhängung) oder steckbare Aufsteller direkt in `box_dxf.py`.
- **Farb- / Multi-Material-Lithophane:** Perspektivische Erweiterung für mehrfarbige Drucke oder kombinierte Geländetexturen.
