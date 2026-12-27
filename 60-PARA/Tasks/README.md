---
type: meta
tags:
  - meta/index
  - meta/task
created: 2026-12-09
updated: 2026-12-09
---

# Aufgaben-Notizen (`60-PARA/Tasks/`)

> **Zweck:** Zentraler Ablageort für alle atomaren Aufgaben-Notizen (`type: task`) im Vault `LLMWiki_V4`. Statt verstreuter `- [ ]`-Checklisten in Projektakten und Protokollen werden konkrete Arbeitsaufträge, Einforderungen und nächste Schritte als eigene Notizen geführt und über das Kanban-Board [[99-System/Views/Tasks.base|Tasks.base]] projektübergreifend oder projektgefiltert eingeblendet.

## Schema & Vorlage

- **Vorlage:** [[99-System/Templates/Template_Task|Template_Task.md]]
- **Pflichtfelder im Frontmatter:** `type: task`, `title`, `project`, `status`, `priority`, `due`, `assignee`, `source_note`, `created`
- **Status-Werte:** `Backlog` | `In Arbeit` | `Warten` | `Erledigt`
- **Prioritäts-Werte:** `niedrig` | `mittel` | `hoch`
- **Projekt-Werte (Farbcodierung via `.obsidian/snippets/kanban-project-colors.css`):** `HTLearn`, `Feynman`, `Vault-Ausbau`, `Unterricht`, `Allgemein`

## Live-Ansicht (Alle Aufgaben)

![[99-System/Views/Tasks.base#Kanban]]
