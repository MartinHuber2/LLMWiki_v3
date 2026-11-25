module.exports = async function run_cleanup(tp) {
    // Schutz fuer Android-Tablet: Python-Skripte laufen nur am Windows-PC
    if (typeof tp?.obsidian?.Platform !== "undefined" && !tp.obsidian.Platform.isDesktopApp) {
        new Notice("Vault-Cleanup ist nur am PC verfügbar (benötigt Python .venv).", 5000);
        return "";
    }

    const { execFile } = require("child_process");
    const path = require("path");
    const vaultRoot = app.vault.adapter.basePath;
    const pythonExe = path.join(vaultRoot, ".venv", "Scripts", "python.exe");
    const scriptPath = path.join(vaultRoot, "99-System", "Skripte", "cleanup_temp.py");

    new Notice("Starte Vault-Cleanup (_DELETE_ME_*)...", 3000);

    return new Promise((resolve) => {
        execFile(pythonExe, [scriptPath, "--force"], { cwd: vaultRoot }, (error, stdout, stderr) => {
            if (error) {
                console.error("Vault-Cleanup Fehler:", error, stderr);
                new Notice("Cleanup-Fehler: " + (stderr || error.message), 8000);
            } else {
                const summary = (stdout || "Cleanup abgeschlossen.").trim().split("\n").slice(-3).join(" | ");
                new Notice("Cleanup OK: " + summary, 6000);
            }
            resolve("");
        });
    });
};
