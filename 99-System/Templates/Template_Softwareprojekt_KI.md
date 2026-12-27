---
type: project
project: "" # Projekt-Slug in lower-kebab-case, z. B. notebooklm-podcast-producer
doc_role: ai-control
status: auto
project_status: active # active | paused | completed | archived
local_repo: "" # z. B. D:\Mein-Projekt
data_dir: "" # z. B. G:\Meine Ablage\Mein-Projekt (leer lassen, falls nicht zutreffend)
created: YYYY-MM-DD hh:mm:ss
updated: YYYY-MM-DD hh:mm:ss
tags:
  - meta/project
  - informatik/softwarearchitektur
links:
  related:
    - "[[99-System/Config/KI-Anweisungen]]"
    - "[[Home]]"
---

# Projekt: {{Projektname}}

> **Zweck:** Kurze, präzise Zielbeschreibung (1–2 Sätze). Geführt nach dem **Hybrid-3-Dateien-Standard für Softwareprojekte** gemäß [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]].
> **Lokaler Code-Ordner:** `D:\{{Projektordner}}`
> **Daten- / Output-Ablage:** `G:\Meine Ablage\{{Datenordner}}`
> **Begleitdokumentation für den Benutzer:** `<Projekt>_Benutzeranleitung.md` · `<Projekt>_Architektur.md` im Unterordner `60-PARA/Projects/<Projekt>/`

---

## 1. Ist-Stand (Implementierte Architektur & Features)

*Dokumentiert ausschließlich bereits umgesetzte und verifizierte Funktionen, Schnittstellen, Versionen, CLI-Parameter, Automatisierungen und den aktuellen Produktionsstand.*

### Laufzeitumgebung & Komponenten
- 

### Datenstruktur & Schnittstellen
- 

### Automatisierung & Betrieb
- 

### Verifizierter Produktions- / Releasestand (YYYY-MM-DD)
- 

---

## 2. Invariants & Bekannte Fallstricke (Gotchas)

*Harte Systemgrenzen, bereits gelöste Bugs und verbindliche Verbote, damit künftige KI-Sessions keine bekannten Fehler wiederholen.*

- **Invariant 1:** 
- **Gelöster Fehler / Verbot:** 

---

## 3. Aktive Arbeitsschritte (Current Scope)

> Scope-Lock: Die KI setzt ausschließlich die hier aufgeführten Punkte bzw. die offenen `type: task`-Notizen mit `project: "{{Projektname}}"` um (Vorlage: [[99-System/Templates/Template_Task|Template_Task.md]]).

![[99-System/Views/Tasks.base#{{Projektname}}]]

- *(Noch keine freien Scope-Punkte eingetragen)*

---

## 4. Feature-Backlog (Geplante Ideen & Architektur-Horizont)

*Beim Systemdesign berücksichtigen, aber niemals ohne ausdrückliche Freigabe und Überführung in Abschnitt 3 implementieren.*

- 

---

## 5. Dokumentations- & Change-Trigger-Matrix

*Pflicht-Check vor Abschluss jeder Änderung (Anti-Drift-Regel gemäß [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]]):*

| Änderungstyp | Pflicht-Update in Vault-Dateien |
| :--- | :--- |
| Neues Feature / Bugfix / abgeschlossener Schritt | `60-PARA/Projects/<Projekt>.md` (Abschnitt 1 & ggf. 2/3) + `updated` |
| Änderung an Konfiguration, Parametern, CLI-Flags oder Alltags-Workflow | `<Projekt>_Benutzeranleitung.md` + `<Projekt>.md` |
| Änderung an Skripten, Ordnerstruktur, Cloud-IDs, Scheduler oder Datenfluss | `<Projekt>_Architektur.md` + `<Projekt>.md` |
| Neuer bekannter Bug / Systemlimit / Invariant | `<Projekt>.md` (Abschnitt 2 *Invariants & Gotchas*) |
| Änderung am Projekt-Verweis oder Einstieg auf Cockpit-Ebene | `Home.md` |
