module.exports = async function run_wikizip(tp) {
    // Schutz fuer Android-Tablet: Python-Skripte laufen nur am Windows-PC
    if (typeof tp?.obsidian?.Platform !== "undefined" && !tp.obsidian.Platform.isDesktopApp) {
        new Notice("Vault-Backup (wiki-zip) ist nur am PC verfügbar.", 5000);
        return "";
    }

    const { execFile } = require("child_process");
    const path = require("path");
    const vaultRoot = app.vault.adapter.basePath;
    const pythonExe = path.join(vaultRoot, ".venv", "Scripts", "python.exe");
    const scriptPath = path.join(vaultRoot, "99-System", "Skripte", "wiki-zip.py");

    new Notice("Erstelle LLMWiki_v4.zip Backup...", 3000);

    return new Promise((resolve) => {
        execFile(pythonExe, [scriptPath], { cwd: vaultRoot }, (error, stdout, stderr) => {
            if (error) {
                console.error("wiki-zip Fehler:", error, stderr);
                new Notice("Backup-Fehler: " + (stderr || error.message), 8000);
            } else {
                const summary = (stdout || "Backup erstellt.").trim().split("\n").slice(-3).join(" | ");
                new Notice("Backup OK: " + summary, 6000);
            }
            resolve("");
        });
    });
};
