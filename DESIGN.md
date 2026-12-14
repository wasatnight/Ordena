# Ordena · Violeta Líquida

## Authority and scope
The owner requested StreamVox's visual style on 2026-12-14. The reference is the owner's StreamVox studio: its DESIGN.md, apps/web/src/styles.css and the mode-directo screenshot. This replaces the preceding API Sentinel smoke/amber treatment. Keep Ordena's existing file-organization workflow, icon, name, bilingual copy, safe confirmations and native controls.

## Tokens
Dark ground #0b0a0e; graphite surface #28232f; deep surface #17141d; foreground #fcf2ff; muted #e0d4e8; accent #f995d2; button #f09bd9; button ink #260f30; line rgba(229,206,255,.17). The complementary light variant uses pale violet #f3edf7, ink #261b2e and deep rose #8a286f. Default appearance remains dark; persisted choices survive the update.

Barlow 400/700 for body and controls, Barlow Condensed 700 for headings and wordmark. Native TrueType files come from google/fonts and the website uses the matching self-hosted WOFF2 resources used by StreamVox. OFL notices are bundled. Panels 16px, chrome 20px, fields 12px, capsule actions. Focus uses the pink accent; selection pairs a tint with an explicit checkbox, including partial and disabled states.

## Native surface
The existing rail holds category selection and rule editing; the main workspace holds the folder, preview, progress, undo and organization controls. Avoid invented navigation or monitoring metrics. The background is native-painted violet ambient light on black; panel alpha gradients provide depth without accessing the desktop or requiring DWM backdrop blur. No sustained motion is added to the file-management workspace. Keep the original app icon.

## Website
The static bilingual presentation in docs/ follows StreamVox's centered editorial cover, pink action, graphite chrome and abstract violet/rose liquid background. The liquid vector is the existing owner-project background, not an app screenshot or stock product mockup. The actual app screenshots lead the preview. All claims derive from existing behavior. English is initial, Spanish toggle is explicit. Dark/light buttons change the screenshot, not the visitor's operating-system appearance. Download links point to the versioned GitHub release. The static page never organizes user files.

## Verification
Render the native UI in both languages/themes at 1380x860 and 1000x700. Inspect help, editor and empty states. Public screenshots use synthetic files and C:\Demo paths. Test the website at desktop and mobile widths, language switch, screenshot controls, image loading, links, keyboard focus and reduced motion. See VALIDATION-1.3.0.md for measured results and limits.
