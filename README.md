# Ordena

**Your folders, organized.** A local Windows desktop app for reviewing and organizing files, with English and Spanish interfaces.

[Visit the website](https://wasatnight.github.io/Ordena/) · [Download Windows v1.3.0](https://github.com/wasatnight/Ordena/releases/download/v1.3.0/Ordena-1.3.0-Windows-portable.zip) · [Español](README.es.md)

![Ordena 1.3.0 in English, dark theme](assets/ordena-dark-en.png)

## Violeta Líquida — v1.3.0

Ordena now follows the visual language of StreamVox: black and graphite surfaces, soft violet light, pink actions, Barlow text and Barlow Condensed headings. The dark theme follows the StreamVox studio; a complementary light theme remains available through the sun/moon button. Appearance and language preferences persist between sessions.

The website on GitHub Pages presents the app and its downloads. File organization happens in the Windows application, locally.

## Review, select, organize

1. Choose a folder or drag one into the app.
2. Review filenames, sizes, categories, destinations and conflict-safe names.
3. Include or exclude individual files or entire categories. Customize category names and extensions.
4. Click **Organize**, then confirm the selected moves.
5. Use **Undo last organization** to restore the latest recoverable operation, including after restarting.

Only files directly inside the chosen folder are considered. Existing subfolders remain intact. Changing the interface language never renames physical destination folders.

## Safeguards

- The preview does not move files or create folders.
- Existing files are never overwritten. Conflicts detected during planning use a proposed available name; conflicts that appear later are skipped.
- Incomplete downloads, hidden/system/protected files, locked or changed files, and unsupported links are skipped.
- Classification uses extensions. Content is never decoded, opened or executed; SHA-256 checks only detect changes.
- Windows handles and filesystem identity checks protect moves. SQLite records intent before each move for conservative recovery.
- Cancellation stops safely before the next file. Undo checks identity, metadata and hash before restoring, without overwriting a newly occupied original location.

## Screenshots

All screenshots show the actual Qt application with synthetic files and example paths.

<details><summary>Light theme</summary>

![Ordena light theme](assets/ordena-light-en.png)

</details>

<details><summary>Built-in help</summary>

![English help and examples](assets/help-dark-en.png)

</details>

<details><summary>Editable categories</summary>

![Category editor](assets/rules-dark-en.png)

</details>

## Run on Windows

Download the portable ZIP from the release, extract the **entire** `Ordena` folder, and open `Ordena.exe`. Keep `_internal` beside the executable. No Python installation or terminal is needed. The build is unsigned; clean-machine certification is not claimed.

Preferences and the undo journal are saved locally under the per-user Qt application data directory (`IvanSolano/Ordena`). `ORDENA_DATA_DIR` selects an isolated data directory for testing. Keep the history if you still need undo.

## Develop and test

Python 3.12 x64 and Windows are required for the filesystem safety implementation.

```powershell
.\setup.ps1
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\build.ps1
```

The Windows workflow tests the engine and UI, builds the portable app, verifies the embedded icon and checks startup, version, fonts and packaged resources without Python on PATH. The tests create disposable synthetic files. See [validation](VALIDATION-1.3.0.md) for the scope and results of this version.

## Website

`docs/` contains the static bilingual GitHub Pages site, self-hosted fonts and real app screenshots. It has no backend and does not access visitors' files. GitHub Pages serves `main:/docs`.

## Third-party software

Python, PySide6/Qt and bundled fonts retain their respective licenses. Barlow and Barlow Condensed use the SIL Open Font License; notices are included in `third-party-licenses/`. See [third-party notices](TERCEROS.md). The original Ordena app icon is preserved.
