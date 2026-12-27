---
type: task
title: "Stützfreier Lithophane-Export (Option B & C) + Live-Materialschätzung"
project: "Berge-3D"
status: "Erledigt"
priority: "hoch"
due: ""
assignee: ""
source_note: "[[60-PARA/Projects/Berge-3D]]"
created: 2026-12-10
---

# Stützfreier Lithophane-Export (Option B & C) + Live-Materialschätzung

## Ziel & Kontext

- **Quelle / Kontext:** [[60-PARA/Projects/Berge-3D|Projekt: Berge 3D]] (`relief_studio`, PrusaSlicer-Workflow)
- **Erwarteter Nachweis / Ergebnis:** Wahlmöglichkeit zwischen Option B (herausbrechbare Minimal-Stützsäulen direkt in der wasserdichten STL) und Option C (2-Körper-3MF mit für PrusaSlicer vorkonfiguriertem Lightning-Infill-Kern) inkl. kurzer verbaler Beschreibung und Live-Schätzung des zusätzlichen PLA-Materialbedarfs für das aktuell geladene Relief.

## Notizen & Verlauf

- **2026-12-10:** Umgesetzt in `relief_studio/terrain_processor.py`, `relief_studio/app.py` und `relief_studio/static/index.html`.
- **Verifikation:** Automatisierter Testlauf bestanden — Option B erzeugt wasserdichte STL (`is_closed: True`) mit minimalen Hohlsäulen (0,20 mm Sollbruch-Spalt), Option C erzeugt valides 3MF-Archiv inkl. `Metadata/Slic3r_PE_model.config` (100 % Infill für Schale, 8 % Lightning-Infill / 0 Boden- & Decklayer / 1 Perimeter für Stützkern), Live-Schätzung stimmt auf < 1 % mit dem realen Mesh-Volumen überein.
