# Validation — Ordena 1.3.0

## Local Windows validation (2026-12-14)
- 53 automated engine/UI tests discovered: 51 passed, 2 skipped (hard-link and junction creation restricted by the sandbox).
- Existing tests cover synthetic-file organization, exclusions, collision handling, cancellation, interrupted-operation recovery and persistent undo.
- Appearance tests cover dark/light migration and persistence, selection/item identity, bilingual help/theme actions, StreamVox font/palette resources and an actual theme-button click.
- Native UI rendered and inspected in English/Spanish, dark/light, at 1380x860 and 1000x700. Public captures use synthetic files and C:\Demo paths.
- PyInstaller build completed. PE verification matched all 9 original icon images. Packaged startup exited 0 with version=1.3.0, icons_loaded=true, fonts_loaded=true and language=en. This local startup used Qt offscreen rendering.
- File-operation engine modules were not changed for the new appearance.

## Website validation
- Tested in the browser at widths 1380, 1000, 390 and 320, in both languages: no horizontal overflow and no broken loaded images.
- Language control works with click and keyboard Enter; screenshot appearance controls update the image and its full-size link.
- Help disclosure opens the correct screenshot for its theme and language. No browser console errors were captured.
- Content/images/fonts are local static assets, compatible with the repository Pages prefix. Reduced-motion CSS disables smooth scrolling/transitions; keyboard focus and skip link are provided.
- Impeccable detector returned no findings for the changed sources.

## Limits
This is not a certification on a clean personal Windows installation. The static website does not organize visitors' files. Independent GitHub Actions results are recorded in the release once completed.
