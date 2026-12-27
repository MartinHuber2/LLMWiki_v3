---
type: meta
tags:
  - meta/index
created: 2026-12-09 15:08:00
updated: 2026-12-09 15:15:00
---

# 00-Dashboard — LLMWiki_V4

> [!abstract] Schnellnavigation
> [[99-System/Config/Lernprofil|Lernprofil]] · [[50-MOC/_Index MOC|_Index MOC]] · [[99-System/Views/Tasks.base|Kanban-Board]] · [[60-PARA/Projects/DA-2026-27_HTLearn/_Uebersicht_HTLearn|DA HTLearn]] · [[60-PARA/Projects/DA-2026-27_Feynman/_Uebersicht_Feynman|DA Feynman]] · [[60-PARA/Areas/Vault-Ausbau/Vault-Ausbau|Vault-Ausbau]] · [[70-Meta/Benutzerhandbuch-Workflows|Benutzerhandbuch]]

---

## Bereich 1 — KI-Impuls-Input

![[99-System/Status/KI-Impulse]]

> [!tip] Schnell-Trigger für Dialog & Aktualisierung
> - **Sonntagabend-Check (20:00 Uhr):** *„Aktualisiere `99-System/Status/KI-Impulse.md` anhand der DA-Akten, `60-PARA/Tasks/`, `10-Raw/Waiting_For_Ingestion/` und `Lernprofil.md`.“*
> - **Neuen Schülerbericht / Protokoll einarbeiten:** Datei in `10-Raw/Waiting_For_Ingestion/` ablegen und `/zk-ingest` starten (aktualisiert Akte, Tasks und `KI-Impulse.md` automatisch).
> - **Direkt öffnen:** [[99-System/Status/KI-Impulse|KI-Impulse.md]]

---

## Bereich 2 — Lern- & Entdeckungs-Cockpit

**Direkteinstieg:** [[99-System/Config/Lernprofil|Metakognitives Lernprofil]] · [[50-MOC/_Index MOC|Themen-Index (_Index MOC)]] · [[50-MOC/Geologie|Geologie]] · [[50-MOC/Trilobiten als Fossilgruppe|Trilobiten]] · [[50-MOC/KI-Wissensmanagement und LLM-Wikis|KI-Wissensmanagement]]

```dataviewjs
// LLMWiki_V4 Lern- & Entdeckungs-Cockpit
// Hinweis zur Rel_AI-Skala (KI-Anweisungen.md): Rel_AI = 1 ist höchste Relevanz (Kernbaustein), 5 = marginales Detail.
try {
  // (a) Fällige & aktive Themen aus 99-System/Config/Lernprofil.md
  const lpFile = app.vault.getAbstractFileByPath("99-System/Config/Lernprofil.md");
  const lpRows = [];
  if (lpFile) {
    const content = await app.vault.cachedRead(lpFile);
    for (const line of content.split("\n")) {
      if (!line.startsWith("|")) continue;
      const cols = line.split("|").map(c => c.trim()).filter((_, idx, arr) => idx > 0 && idx < arr.length - 1);
      if (cols.length >= 7 && /^(Fällig|Aktiv)$/i.test(cols[6])) {
        lpRows.push([cols[0], cols[2], cols[4], cols[6]]);
      }
    }
  }

  dv.header(3, "a) Fällige & aktive Themen (Lernprofil)");
  if (lpRows.length > 0) {
    dv.table(["Thema", "Bloom", "Fälligkeit", "Status"], lpRows);
  } else {
    dv.paragraph("Keine fälligen oder aktiven Einträge im Lernprofil gefunden.");
  }

  // (b) Kernnotizen aus 40-Permanent/ mit hoher KI-Relevanz (Rel_AI <= 2) ohne Rel_User
  const permPages = dv.pages('"40-Permanent"').where(p => p.type === "permanent" || p.Rel_AI !== undefined);
  const unreadCore = permPages
    .where(p => {
      const relAi = Number(p.Rel_AI);
      const hasUser = p.Rel_User !== null && p.Rel_User !== undefined && String(p.Rel_User).trim() !== "";
      return !Number.isNaN(relAi) && relAi >= 1 && relAi <= 2 && !hasUser;
    })
    .sort(p => [Number(p.Rel_AI), p.file.name], "asc");

  dv.header(3, "b) Unbewertete Kernnotizen (Rel_AI 1–2, ohne Rel_User)");
  const coreSample = unreadCore.array().slice(0, 6);
  if (coreSample.length > 0) {
    dv.table(
      ["Notiz", "Rel_AI", "Kurzbeschreibung", "Tags"],
      coreSample.map(p => [
        p.file.link,
        p.Rel_AI,
        p.summary ? String(p.summary).slice(0, 140) : "–",
        (p.file.etags?.array() ?? []).slice(0, 3).join(" ")
      ])
    );
  } else {
    dv.paragraph("Alle Kernnotizen (`Rel_AI` 1–2) haben bereits eine `Rel_User`-Bewertung.");
  }

  // (c) 3 zufällige Entdecken-Notizen aus 40-Permanent/
  const allPerm = permPages.array();
  const shuffled = [...allPerm].sort(() => Math.random() - 0.5).slice(0, 3);

  dv.header(3, "c) Zufällig entdecken (40-Permanent)");
  if (shuffled.length > 0) {
    dv.table(
      ["Notiz", "Rel_AI", "Summary", "Tags"],
      shuffled.map(p => [
        p.file.link,
        p.Rel_AI ?? "–",
        p.summary ? String(p.summary).slice(0, 160) : "–",
        (p.file.etags?.array() ?? []).slice(0, 3).join(" ")
      ])
    );
  }
} catch (err) {
  dv.paragraph(`Hinweis: DataviewJS-Cockpit konnte nicht geladen werden (${err.message}). Nutze die Fallback-Ansicht darunter.`);
}
```

> [!note]- Schnellzugriff / Fallback (falls DataviewJS nicht geladen ist)
> *Falls der obige `dataviewjs`-Block einmal nicht rendert, prüfe unter **Einstellungen → Community-Plugins → Dataview**, ob **Enable JavaScript Queries** aktiv ist, oder nutze direkt diese Einstiege:*
> - **Alpine Geologie & Tektonik** → [[50-MOC/Tauernfenster und Ostalpen|Tauernfenster und Ostalpen]], [[40-Permanent/Tauernfenster|Tauernfenster]]
> - **Habsburger Macht- & Salzkammergut-Politik** → [[50-MOC/Kulturgeschichte des Ausseerlandes|Kulturgeschichte des Ausseerlandes]], [[50-MOC/Salinenlogistik und Montangeschichte|Salinenlogistik und Montangeschichte]]
> - **Ennstal & Montanwesen** → [[40-Permanent/Schladminger Bergbrief|Schladminger Bergbrief]], [[40-Permanent/Hauptdolomit|Hauptdolomit]], [[40-Permanent/Dachsteinkalk|Dachsteinkalk]], [[40-Permanent/Haselgebirge (Oberostalpin)|Haselgebirge (Oberostalpin)]]

---

## Bereich 3 — Projektübergreifendes Kanban-Board

![[99-System/Views/Tasks.base#Kanban]]
