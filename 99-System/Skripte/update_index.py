#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Deterministischer Index-Generator fuer LLMWiki_V4
=================================================
Erzeugt `index.md` im Vault-Wurzelverzeichnis deterministisch und UTF-8-sicher
aus allen relevanten Markdown-Bereichen (inkl. `60-PARA/`, `70-Meta/` und
`99-System/`). Filtert Sync-Konflikt-Duplikate (` (1).md` etc.), Archive,
Templates, Skriptordner und veraltete Altkopien automatisch aus.

Ablage:   99-System/Skripte/update_index.py
Ausgabe:  index.md (Vault-Wurzelverzeichnis)

Verwendung:
    python update_index.py                  # Standard-Vault und -Ausgabe
    python update_index.py --vault <PFAD>   # anderer Vault
    python update_index.py --out <PFAD>     # andere Ausgabedatei
    python update_index.py --check          # prueft Aktualitaet (Exit 0/1)
"""

import argparse
import datetime
import re
import sys
from collections import Counter
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_VAULT = SCRIPT_DIR.parents[1]  # 99-System/Skripte -> Vault-Wurzel
DEFAULT_OUT = DEFAULT_VAULT / "index.md"

INCLUDE_DIRS = [
    "20-Literature",
    "30-Narrative",
    "40-Permanent",
    "50-MOC",
    "60-PARA",
    "70-Meta",
    "99-System",
]

EXCLUDE_DIR_NAMES = {
    ".obsidian",
    ".git",
    ".tmp.driveupload",
    ".venv",
    "80-Assets",
    "90-Archive",
    "Templates",
    "Skripte",
    "Templater-Skripte",
    "Alte_KI-Anweisungen",
    "Agent-Queue",
    "Views",
}

EXCLUDE_REL_PATHS = {
    "index.md",
    "log.md",
    "hot.md",
    "60-PARA/Resources/Vault-Inventar.md",
    "60-PARA/Resources/Vault-Fulltext.md",
    "70-Meta/KI-Anweisungen.md",
    "70-Meta/System-Skills-Register.md",
}

SYNC_DUP_RE = re.compile(r" \(\d+\)\.md$")

SECTION_META = {
    "20-Literature": ("20-Literature (Literature Notes)", ("Datei", "Typ", "Beschreibung")),
    "30-Narrative": ("30-Narrative (Narrative Notes)", ("Datei", "Beschreibung")),
    "40-Permanent": ("40-Permanent (Permanent Notes)", ("Datei", "Tags", "Beschreibung")),
    "50-MOC": ("50-MOC (Maps of Content)", ("Datei", "Thema")),
    "60-PARA": ("60-PARA (Projects, Areas, Resources & Tasks)", ("Datei", "Bereich", "Typ", "Beschreibung")),
    "70-Meta": ("70-Meta (Guides, Nutzerprofil & Taxonomie)", ("Datei", "Typ", "Beschreibung")),
    "99-System": ("99-System (Konfiguration, Skills & Handbuch)", ("Datei", "Bereich", "Typ", "Beschreibung")),
}


def read_text_safe(path: Path) -> str:
    """Liest UTF-8 (optional BOM), faellt bei Bedarf sauber auf cp1252 zurueck."""
    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return path.read_text(encoding="cp1252", errors="replace")


def parse_frontmatter(text: str) -> dict:
    """Parst skalare YAML-Felder und `tags:`-Listen aus dem Frontmatter."""
    result = {"type": "", "source-type": "", "summary": "", "tags": []}
    m = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.DOTALL)
    if not m:
        return result

    lines = m.group(1).splitlines()
    in_tags = False
    for line in lines:
        if in_tags:
            item = re.match(r"^\s*-\s+(.*)$", line)
            if item:
                tag = item.group(1).strip().strip('"').strip("'").lstrip("#")
                if tag:
                    result["tags"].append(tag)
                continue
            if line.strip() == "":
                continue
            in_tags = False

        fm = re.match(r"^([A-Za-z_-][A-Za-z0-9_-]*):\s*(.*)$", line)
        if not fm:
            continue
        key = fm.group(1).strip().lower()
        val = fm.group(2).strip()
        if key == "tags":
            if val.startswith("[") and val.endswith("]"):
                inner = val[1:-1].strip()
                if inner:
                    for part in inner.split(","):
                        tag = part.strip().strip('"').strip("'").lstrip("#")
                        if tag:
                            result["tags"].append(tag)
            elif val == "":
                in_tags = True
            else:
                tag = val.strip('"').strip("'").lstrip("#")
                if tag:
                    result["tags"].append(tag)
        elif key in ("type", "source-type", "summary"):
            result[key] = val.strip('"').strip("'")
    return result


def clean_markdown(s: str) -> str:
    """Bereinigt Markdown/HTML fuer einzeilige Tabellenbeschreibungen."""
    s = re.sub(r"^\s*(?:>\s*)+", "", s)
    s = re.sub(r"^\s*\*\*(?:Zweck|Ziel|Zielgruppe|Geltungsbereich|Hinweis|Kurzbeschreibung):\*\*\s*", "", s, flags=re.IGNORECASE)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*_`~]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def truncate_words(s: str, limit: int = 180) -> str:
    if len(s) <= limit:
        return s
    cut = s[:limit].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return (cut if cut else s[:limit]) + "…"


def escape_cell(s: str) -> str:
    s = s.replace("\r", " ").replace("\n", " ").replace("|", "–")
    return re.sub(r"\s+", " ", s).strip()


def extract_summary(text: str, fm: dict) -> str:
    if fm.get("summary"):
        return escape_cell(truncate_words(clean_markdown(fm["summary"])))

    m = re.match(r"^---\r?\n.*?\r?\n---(?:\r?\n|$)(.*)$", text, re.DOTALL)
    body = m.group(1) if m else text

    in_code = False
    candidates = []
    heading_fallback = ""
    for raw_line in body.splitlines():
        stripped = raw_line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not stripped:
            continue
        if stripped.startswith("#"):
            if not heading_fallback and stripped.startswith("# "):
                heading_fallback = clean_markdown(stripped[2:])
            continue
        if stripped in ("---", "***") or stripped.startswith("|") or stripped.startswith("![["):
            continue
        if stripped.startswith("> [!"):
            continue
        cleaned = clean_markdown(stripped)
        if cleaned and len(cleaned) >= 12:
            candidates.append(cleaned)

    for c in candidates:
        if len(c) >= 40:
            return escape_cell(truncate_words(c))
    if candidates:
        return escape_cell(truncate_words(candidates[0]))
    if heading_fallback:
        return escape_cell(truncate_words(heading_fallback))
    return "(keine Beschreibung)"


def should_exclude(rel: Path, md: Path) -> bool:
    rel_posix = rel.as_posix()
    if rel_posix in EXCLUDE_REL_PATHS:
        return True
    rel_parts = rel.parts[:-1]  # nur Ordnernamen unterhalb des Vault-Roots
    if any(p in EXCLUDE_DIR_NAMES for p in rel_parts):
        return True
    # Veraltete Skill-Altkopien in 70-Meta/Skills/ ausschliessen (Original: 99-System/Skills/)
    if len(rel_parts) >= 2 and rel_parts[0] == "70-Meta" and rel_parts[1] == "Skills":
        return True
    return False


def collect_entries(vault: Path) -> tuple[list[dict], int]:
    entries = []
    skipped_sync_dups = 0

    for folder in INCLUDE_DIRS:
        base = vault / folder
        if not base.is_dir():
            continue
        for md in sorted(base.rglob("*.md"), key=lambda p: p.relative_to(vault).as_posix().casefold()):
            rel = md.relative_to(vault)
            if should_exclude(rel, md):
                continue
            if SYNC_DUP_RE.search(md.name):
                skipped_sync_dups += 1
                continue

            text = read_text_safe(md)
            fm = parse_frontmatter(text)
            rel_posix = rel.as_posix()
            parts = rel.parts
            sub_area = parts[1] if len(parts) >= 3 else "-"
            summary = extract_summary(text, fm)
            entries.append({
                "folder": folder,
                "sub_area": sub_area,
                "rel_posix": rel_posix,
                "rel_no_ext": rel.with_suffix("").as_posix(),
                "stem": md.stem,
                "type": fm.get("type") or "",
                "source_type": fm.get("source-type") or "",
                "tags": fm.get("tags") or [],
                "summary": summary,
            })

    return entries, skipped_sync_dups


def format_wikilink(entry: dict, stem_counts: Counter) -> str:
    stem = entry["stem"]
    if entry["folder"] in ("60-PARA", "70-Meta", "99-System") or stem_counts[stem] > 1:
        return f"[[{entry['rel_no_ext']}|{escape_cell(stem)}]]"
    return f"[[{stem}]]"


def render_index(entries: list[dict], timestamp: str) -> str:
    stem_counts = Counter(e["stem"] for e in entries)
    grouped = {folder: [] for folder in INCLUDE_DIRS}
    for e in entries:
        grouped[e["folder"]].append(e)

    lines = [
        "---",
        "type: index",
        "title: Vault-Index",
        "generated_by: 99-System/Skripte/update_index.py",
        f"updated: {timestamp}",
        "status: auto",
        "tags:",
        "  - meta/index",
        "---",
        "",
        "# Vault-Index (`LLMWiki_V4`)",
        "",
        "> **Hinweis:** Dieses Gesamtverzeichnis wird deterministisch durch `99-System/Skripte/update_index.py` erzeugt (UTF-8-sicher, ohne Sync-Duplikate, Archive, Templates, Skriptordner und veraltete Altkopien). Nach jeder Datei-Anlage, -Umbenennung, -Verschiebung oder -Löschung im Vault aktualisiert Antigravity diese Datei ausschließlich über das Skript (kein manuelles LLM-Umschreiben).",
        "",
        "## Bestandsübersicht",
        "",
        "| Bereich | Einträge |",
        "| :--- | ---: |",
    ]
    for folder in INCLUDE_DIRS:
        lines.append(f"| `{folder}` | {len(grouped[folder])} |")
    lines.append(f"| **Gesamt** | **{len(entries)}** |")
    lines.append("")

    for folder in INCLUDE_DIRS:
        heading, cols = SECTION_META[folder]
        items = grouped[folder]
        lines.append(f"## {heading}")
        lines.append("")
        if not items:
            lines.append("*(Keine Einträge)*")
            lines.append("")
            continue
        lines.append("| " + " | ".join(cols) + " |")
        lines.append("| " + " | ".join("---" for _ in cols) + " |")
        for e in items:
            link = format_wikilink(e, stem_counts)
            if folder == "20-Literature":
                typ = escape_cell(e["source_type"] or e["type"] or "-")
                lines.append(f"| {link} | {typ} | {e['summary']} |")
            elif folder == "30-Narrative":
                lines.append(f"| {link} | {e['summary']} |")
            elif folder == "40-Permanent":
                tags_str = escape_cell(", ".join(e["tags"]) if e["tags"] else "-")
                lines.append(f"| {link} | {tags_str} | {e['summary']} |")
            elif folder == "50-MOC":
                lines.append(f"| {link} | {e['summary']} |")
            elif folder == "60-PARA":
                typ = escape_cell(e["type"] or "-")
                lines.append(f"| {link} | `{e['sub_area']}` | {typ} | {e['summary']} |")
            elif folder == "70-Meta":
                typ = escape_cell(e["type"] or "-")
                lines.append(f"| {link} | {typ} | {e['summary']} |")
            elif folder == "99-System":
                typ = escape_cell(e["type"] or "-")
                lines.append(f"| {link} | `{e['sub_area']}` | {typ} | {e['summary']} |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def strip_updated_line(text: str) -> str:
    return re.sub(r"^updated:\s*.*$", "updated: <IGNORED>", text, count=1, flags=re.MULTILINE)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generiert index.md deterministisch fuer LLMWiki_V4")
    parser.add_argument("--vault", type=Path, default=DEFAULT_VAULT, help="Pfad zum Vault-Root")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Ausgabedatei (Standard: <vault>/index.md)")
    parser.add_argument("--check", action="store_true", help="Nur pruefen, ob index.md aktuell ist (Exit 0/1)")
    args = parser.parse_args()

    vault = args.vault.resolve()
    out = args.out.resolve()
    if not vault.is_dir():
        print(f"FEHLER: Vault nicht gefunden: {vault}", file=sys.stderr)
        return 1

    entries, skipped_sync_dups = collect_entries(vault)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    content = render_index(entries, timestamp)

    if args.check:
        if not out.is_file():
            print(f"INDEX VERALTET: {out} existiert nicht.", file=sys.stderr)
            return 1
        existing = out.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
        if strip_updated_line(existing) == strip_updated_line(content):
            print(f"INDEX AKTUELL: {out} ({len(entries)} Einträge, übersprungene Sync-Duplikate: {skipped_sync_dups})")
            return 0
        print(f"INDEX VERALTET: {out} weicht vom aktuellen Vault-Stand ab.", file=sys.stderr)
        return 1

    out.write_text(content, encoding="utf-8", newline="\n")
    counts = Counter(e["folder"] for e in entries)
    print(f"index.md geschrieben: {out}")
    for folder in INCLUDE_DIRS:
        print(f"  {folder}: {counts[folder]}")
    print(f"  Gesamt: {len(entries)}")
    print(f"  Übersprungene Sync-Duplikate: {skipped_sync_dups}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
