// news_and_events_form_template.js
// Wiederverwendbare Struktur- & Render-Vorlage für das News- und Veranstaltungs-Bewertungsformular
// Stand: 15.12.2026

export const FORM_STRUCTURE_SPEC = {
  mainTabs: [
    { id: "meldungen", label: "1. Meldungen" },
    { id: "veranstaltungen", label: "2. Veranstaltungen" },
    { id: "regeln", label: "3. Regeln" }
  ],
  newsSubCategories: [
    { id: "weltpolitik", label: "Weltpolitik" },
    { id: "wissenschaft", label: "Wissenschaft (Großes Bild)" },
    { id: "oesterreich", label: "Politik Österreich" },
    { id: "blind-spots-news", label: "Blind Spots / Horizonterweiterung" }
  ],
  eventSubCategories: [
    { id: "wissenschaft-geschichte", label: "Wissenschaft, Natur & Geschichte" },
    { id: "blind-spots-events", label: "Blind Spots / Horizonterweiterung" }
  ],
  ratingScale: [1, 2, 3, 4, 5],
  difficultyOptions: ["zu niedrig", "genau passend", "zu hoch"],
  bookmarkOptions: [
    { key: "tiefenanalyse", label: "Tiefere Analyse" },
    { key: "vergleich-kontrast", label: "Vergleich / Kontrast" },
    { key: "wiki-notiz", label: "Notiz / Wiki-Übernahme" }
  ],
  exportHeaderPrefix: "FEEDBACK-EXPORT"
};

/**
 * Erwartetes Datenformat für `renderNewsAndEventsForm(data, mountElement)`:
 * {
 *   dateLabel: "15.12.2026",
 *   news: [{
 *     id: "n1",
 *     subCategory: "weltpolitik" | "wissenschaft" | "oesterreich" | "blind-spots-news",
 *     shortTabLabel: "Kurzer Beschreibungstitel",
 *     title: "Vollständiger Titel",
 *     source: "Quelle / Rubrik",
 *     date: "15.12.2026",
 *     url: "https://direkter-einzellink-oder-langform.example/artikel",
 *     facts: "Belegte Fakten...",
 *     assessment: "Einordnung / Einschätzung..."
 *   }],
 *   events: [{
 *     id: "e1",
 *     subCategory: "wissenschaft-geschichte" | "blind-spots-events",
 *     shortTabLabel: "Kurzer Veranstaltungstitel",
 *     title: "Vollständiger Veranstaltungstitel",
 *     organizer: "Institution / Ort",
 *     startIso: "2026-12-16T17:15:00",
 *     endIso: "2026-12-16T18:45:00",
 *     dateDisplay: "Mi., 16.12.2026, 17:15 Uhr",
 *     location: "Innsbruck",
 *     url: "https://direkter-link-zur-einzelveranstaltung.example/event",
 *     facts: "Belegte Programmdaten...",
 *     assessment: "Einordnung / Bezug..."
 *   }]
 * }
 */
export function buildCompactFeedbackFormHTML(payload) {
  const safeData = JSON.stringify(payload).replace(/</g, "\\u003c");
  return `<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>News & Events — Bewertungsformular (${payload.dateLabel})</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: system-ui, -apple-system, sans-serif; font-size: 13.5px; line-height: 1.45; color: #1a1f24; background: #f5f7f9; padding: 10px; }
  .wrap { max-width: 960px; margin: 0 auto; background: #fff; border: 1px solid #d6dde5; border-radius: 8px; padding: 12px; }
  .main-tabs, .sub-tabs, .item-tabs { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 10px; }
  button.tab { border: 1px solid #c5d0dc; background: #f0f4f8; color: #1a1f24; padding: 5px 10px; border-radius: 6px; cursor: pointer; font-size: 12.5px; }
  button.tab.active { background: #1d4ed8; color: #fff; border-color: #1d4ed8; font-weight: 600; }
  .sub-tabs button.tab.active { background: #0f766e; border-color: #0f766e; }
  .item-tabs button.tab.active { background: #334155; border-color: #334155; }
  .card { border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px; margin-bottom: 10px; background: #fafbfd; }
  .meta { font-size: 12px; color: #475569; margin-bottom: 6px; }
  .field-row { margin-top: 8px; }
  .field-label { display: block; font-weight: 600; font-size: 12px; margin-bottom: 3px; }
  .choices { display: flex; flex-wrap: wrap; gap: 8px; }
  textarea { width: 100%; min-height: 76px; font-family: inherit; font-size: 12.5px; padding: 6px; border: 1px solid #cbd5e1; border-radius: 6px; resize: vertical; }
  .export-box { margin-top: 12px; border-top: 2px solid #cbd5e1; padding-top: 10px; }
  .export-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
  .export-area { width: 100%; min-height: 120px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11.5px; padding: 8px; border: 1px solid #94a3b8; border-radius: 6px; background: #0f172a; color: #e2e8f0; }
  .copy-btn { background: #1d4ed8; color: #fff; border: none; padding: 5px 12px; border-radius: 6px; cursor: pointer; font-size: 12px; }
  .hidden { display: none; }
</style>
</head>
<body>
<div class="wrap" id="app"></div>
<script>
const DATA = ${safeData};
const state = {
  mainTab: "meldungen",
  newsSub: "${FORM_STRUCTURE_SPEC.newsSubCategories[0].id}",
  eventSub: "${FORM_STRUCTURE_SPEC.eventSubCategories[0].id}",
  activeItem: {},
  items: {},
  rulesNote: ""
};

function ensureItemState(id) {
  if (!state.items[id]) {
    state.items[id] = { relevance: "", interest: "", difficulty: "", note: "", bookmarks: [], addToCalendar: false };
  }
  return state.items[id];
}

function buildExportText() {
  const lines = ["[" + "${FORM_STRUCTURE_SPEC.exportHeaderPrefix}" + " | " + DATA.dateLabel + "]"];
  const all = [...(DATA.news || []), ...(DATA.events || [])];
  for (const entry of all) {
    const s = state.items[entry.id];
    if (!s) continue;
    const hasAny = s.relevance || s.interest || s.difficulty || (s.note && s.note.trim()) || (s.bookmarks && s.bookmarks.length) || s.addToCalendar;
    if (!hasAny) continue;
    const calPart = entry.startIso ? " | Kalender=" + (s.addToCalendar ? "JA (" + entry.startIso + " | " + (entry.location || "") + " | " + (entry.url || "") + ")" : "NEIN") : "";
    const bmPart = s.bookmarks.length ? " | Vormerken=" + s.bookmarks.join(",") : "";
    lines.push("- " + entry.title + ": Rel=" + (s.relevance || "-") + "/5 | Int=" + (s.interest || "-") + "/5 | Anspruch=" + (s.difficulty || "-") + calPart + bmPart + " | Notiz: " + (s.note || "").replace(/\n+/g, " ").trim());
  }
  if (state.rulesNote && state.rulesNote.trim()) {
    lines.push("REGELN: " + state.rulesNote.trim());
  }
  return lines.join("\n");
}

function render() {
  const app = document.getElementById("app");
  const mainBar = \`<div class="main-tabs">\${["meldungen","veranstaltungen","regeln"].map(k => {
    const lbl = k === "meldungen" ? "1. Meldungen" : k === "veranstaltungen" ? "2. Veranstaltungen" : "3. Regeln";
    return \`<button class="tab \${state.mainTab===k?"active":""}" onclick="setMain('\${k}')">\${lbl}</button>\`;
  }).join("")}</div>\`;

  let bodyHtml = "";
  if (state.mainTab === "meldungen") {
    const subs = ${JSON.stringify(FORM_STRUCTURE_SPEC.newsSubCategories)};
    const subBar = \`<div class="sub-tabs">\${subs.map(sc => \`<button class="tab \${state.newsSub===sc.id?"active":""}" onclick="setNewsSub('\${sc.id}')">\${sc.label}</button>\`).join("")}</div>\`;
    const list = (DATA.news || []).filter(n => n.subCategory === state.newsSub);
    const curId = state.activeItem["news_" + state.newsSub] || (list[0] && list[0].id);
    const itemBar = \`<div class="item-tabs">\${list.map(n => \`<button class="tab \${curId===n.id?"active":""}" onclick="setItem('news_\${state.newsSub}','\${n.id}')">\${n.shortTabLabel || n.title}</button>\`).join("")}</div>\`;
    const current = list.find(n => n.id === curId) || list[0];
    bodyHtml = subBar + itemBar + (current ? renderCard(current, false) : "<p>Keine Beiträge in diesem Unterreiter.</p>");
  } else if (state.mainTab === "veranstaltungen") {
    const subs = ${JSON.stringify(FORM_STRUCTURE_SPEC.eventSubCategories)};
    const subBar = \`<div class="sub-tabs">\${subs.map(sc => \`<button class="tab \${state.eventSub===sc.id?"active":""}" onclick="setEventSub('\${sc.id}')">\${sc.label}</button>\`).join("")}</div>\`;
    const list = (DATA.events || []).filter(e => e.subCategory === state.eventSub);
    const curId = state.activeItem["ev_" + state.eventSub] || (list[0] && list[0].id);
    const itemBar = \`<div class="item-tabs">\${list.map(e => \`<button class="tab \${curId===e.id?"active":""}" onclick="setItem('ev_\${state.eventSub}','\${e.id}')">\${e.shortTabLabel || e.title}</button>\`).join("")}</div>\`;
    const current = list.find(e => e.id === curId) || list[0];
    bodyHtml = subBar + itemBar + (current ? renderCard(current, true) : "<p>Keine Veranstaltungen in diesem Unterreiter.</p>");
  } else {
    bodyHtml = \`<div class="card"><span class="field-label">Regeln & Filter nachschärfen (4 Zeilen)</span><textarea rows="4" oninput="state.rulesNote=this.value;refreshExport()">\${state.rulesNote}</textarea></div>\`;
  }

  const exportHtml = \`<div class="export-box"><div class="export-header"><strong>Live-Chat-Export</strong><button class="copy-btn" onclick="copyExport()">Kopieren</button></div><textarea class="export-area" id="exportBox" readonly>\${buildExportText()}</textarea></div>\`;
  app.innerHTML = mainBar + bodyHtml + exportHtml;
}

function renderCard(item, isEvent) {
  const s = ensureItemState(item.id);
  const relHtml = [1,2,3,4,5].map(v => \`<label><input type="radio" name="rel_\${item.id}" \${s.relevance===String(v)?"checked":""} onchange="upd('\${item.id}','relevance','\${v}')"> \${v}</label>\`).join("");
  const intHtml = [1,2,3,4,5].map(v => \`<label><input type="radio" name="int_\${item.id}" \${s.interest===String(v)?"checked":""} onchange="upd('\${item.id}','interest','\${v}')"> \${v}</label>\`).join("");
  const diffHtml = ["zu niedrig","genau passend","zu hoch"].map(d => \`<label><input type="radio" name="diff_\${item.id}" \${s.difficulty===d?"checked":""} onchange="upd('\${item.id}','difficulty','\${d}')"> \${d}</label>\`).join("");
  const bmHtml = [["tiefenanalyse","Tiefere Analyse"],["vergleich-kontrast","Vergleich / Kontrast"],["wiki-notiz","Notiz / Wiki-Übernahme"]].map(([k,lbl]) => \`<label><input type="checkbox" \${s.bookmarks.includes(k)?"checked":""} onchange="toggleBm('\${item.id}','\${k}')"> \${lbl}</label>\`).join("");
  const calHtml = isEvent ? \`<div class="field-row"><label><input type="checkbox" \${s.addToCalendar?"checked":""} onchange="upd('\${item.id}','addToCalendar',this.checked)"> <strong>Termin (Datum, Uhrzeit, Ort &amp; Link) in meinen Google Kalender übernehmen</strong></label></div>\` : "";
  return \`<div class="card">
    <h3 style="margin:0 0 4px 0;">\${item.title}</h3>
    <div class="meta">\${item.source || item.organizer || ""} · \${item.date || item.dateDisplay || ""} · \${item.location ? item.location + " · " : ""}<a href="\${item.url}" target="_blank" rel="noopener noreferrer">Direkter Link</a></div>
    <p><strong>Fakten:</strong> \${item.facts}</p>
    <p><strong>Einschätzung:</strong> \${item.assessment}</p>
    <div class="field-row"><span class="field-label">Relevanz / Gesamtwert (1–5)</span><div class="choices">\${relHtml}</div></div>
    <div class="field-row"><span class="field-label">Interesse (1–5)</span><div class="choices">\${intHtml}</div></div>
    <div class="field-row"><span class="field-label">Anspruch / Detailgrad</span><div class="choices">\${diffHtml}</div></div>
    \${calHtml}
    <div class="field-row"><span class="field-label">Kommentar / Notiz (4 Zeilen)</span><textarea rows="4" oninput="upd('\${item.id}','note',this.value)">\${s.note}</textarea></div>
    <div class="field-row"><span class="field-label">Vormerken für</span><div class="choices">\${bmHtml}</div></div>
  </div>\`;
}

window.setMain = k => { state.mainTab = k; render(); };
window.setNewsSub = k => { state.newsSub = k; render(); };
window.setEventSub = k => { state.eventSub = k; render(); };
window.setItem = (group, id) => { state.activeItem[group] = id; render(); };
window.upd = (id, field, val) => { ensureItemState(id)[field] = val; refreshExport(); };
window.toggleBm = (id, k) => {
  const bms = ensureItemState(id).bookmarks;
  const idx = bms.indexOf(k);
  if (idx >= 0) bms.splice(idx, 1); else bms.push(k);
  refreshExport();
};
window.refreshExport = () => {
  const el = document.getElementById("exportBox");
  if (el) el.value = buildExportText();
};
window.copyExport = () => {
  const el = document.getElementById("exportBox");
  if (el && navigator.clipboard) navigator.clipboard.writeText(el.value);
};
render();
</script>
</body>
</html>`;
}
