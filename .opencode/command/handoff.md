---
description: Save the current Antigravity session state as a structured handoff Markdown note in 99-System/Handoff_Aktuell.md so work can continue seamlessly on another PC via Google Drive.
agent: build
---

# Session Handoff — Save State for PC Switch

Create or overwrite `99-System/Handoff_Aktuell.md` with the current session state so work can resume on another PC via Google Drive.

## Format
Use exact YAML frontmatter (`type: session-handoff`, `date: YYYY-MM-DD`, `source_pc`, `status: open`) followed by four concise sections:
1. **Ziel & Kontext** (goal of the current session)
2. **Bereits erledigt & verifiziert** (modified/created files, executed commands, verified outcomes)
3. **Offene Punkte & nächster unmittelbarer Schritt** (exact next step to execute on the target PC)
4. **Wichtige Hinweise / Stolpersteine** (paths, open errors, dependencies, things not to repeat)

Confirm once `99-System/Handoff_Aktuell.md` is written.
