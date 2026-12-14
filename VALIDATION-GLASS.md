# Ordena Glass 1.2.0 — validation (2026-11-28)

- Full Windows engine and Qt UI suite: 51 discovered; 49 passed, 2 skipped. No failures. The skips are hard-link and junction creation unavailable in this sandbox.
- After the final category-widget visibility adjustment: all 7 theme tests passed again.
- Existing tests cover real synthetic-file moves, collision handling, exclusions, cancellation, persistent undo and interrupted-operation reconciliation. Engine modules were not changed for the redesign.
- Added coverage: dark/light persistence, legacy preferences, invalid-theme fallback, preserving plan/item identity and exclusions through theme switches, bilingual theme actions/help, empty state during scans, and literal error strings with braces.
- Rendered native Qt interfaces in both themes and languages at 1380x860 and 1000x700; inspected table scrolling, actions, editor, help and empty state. QA registered Windows Segoe UI fonts in the offscreen renderer; Windows supplies this system face, so it is not redistributed.
- Display typography: bundled Barlow Semi Condensed 600, with OFL notice.
- Screenshot folders and filenames are synthetic; shareable captures use C:\Demo display paths.
- Impeccable mechanical detector reported [] for the changed Python UI sources. Visual verification uses native Qt renders rather than a browser.
- Scope of platform verification: this environment, not a clean Windows installation. No new GitHub CI run or publication is claimed.
- Packaging: PyInstaller 6.19.0 completed successfully with PySide6 6.10.2 / Python 3.12.14.
- Built Windows EXE: all 9 original embedded icon images verified against the source ICO.
- Packaged executable --smoke-test: exit 0; version 1.2.0, icons_loaded=true, language=en. This startup check used the offscreen Qt platform in the sandbox.
