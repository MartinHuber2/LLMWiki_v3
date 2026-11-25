---
description: Alle Markdown-Dateien des Vaults unter Beibehaltung der Verzeichnisstruktur in LLMWiki_v4.zip zippen (Vault-Backup).
agent: build
---

# wiki-zip — Delegation Wrapper

This file is a **thin wrapper**. The authoritative, complete skill instructions are maintained in the vault at:

```
99-System/Skills/wiki-zip.md
```

## What to do when this command is invoked

1. **Read the vault-local skill file** at the path above. It contains the complete workflow (script path, invocation, quality rules).
2. **Follow that file's instructions exactly.**
3. Then execute the script from the vault root: `.venv/Scripts/python.exe 99-System/Skripte/wiki-zip.py` and report the result (file count, archive size, path).

## Why this wrapper exists

The vault-local skill file at `99-System/Skills/wiki-zip.md` is git-tracked and editable in Obsidian, so every KI working with the vault shares the same authoritative instructions. This wrapper only registers the command name.