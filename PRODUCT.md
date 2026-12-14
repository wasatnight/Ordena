# Ordena

## Platform
Windows desktop, native Qt Widgets. Python 3.12 and PySide6.

## Purpose and workflows
Organize files directly inside one local folder. Choose or drop a folder, inspect proposed destinations, include or exclude files/categories, edit category names/extensions, confirm moves, cancel safely, and undo the last recoverable operation.

## Confirmed constraints
English initially with a persistent Spanish option. All processing is local and requires no account. No recursion, content decoding, AI classification, cloud sync, or duplicate deletion. Preserve existing subfolders and never overwrite files. Background tasks keep the UI responsive. SQLite history supports conservative undo, including after restart.

## Brand commitments
Keep the Ordena name, existing owner-approved icon, and the subtitle Your folders, organized / Tus carpetas ordenadas. The owner requested StreamVox's Violeta Líquida visual language on 2026-12-14. The workflow remains file organization; monitoring metrics and unrelated navigation do not belong here.

## Evidence
Existing engine/UI regression tests, bilingual help and documentation, and synthetic-file previews. Tests must use disposable fixtures, not personal folders. No claims about time saved, active users, or clean-machine certification.
