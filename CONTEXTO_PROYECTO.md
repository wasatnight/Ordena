# Ordena — contexto del proyecto

Versión 1.3.0. Aplicación nativa de Windows con Python/PySide6, procesamiento local, inglés inicial y español. Planifica archivos del primer nivel y conserva subcarpetas. No abrir ni ejecutar contenido. No eliminar duplicados, sincronizar con nube, añadir recursión o vigilancia automática durante cambios visuales.

La dirección visual vigente es Violeta Líquida de StreamVox: Barlow/Barlow Condensed, negro/grafito, acento rosa y luz violeta. Se mantienen los temas oscuro/claro y el icono original. Ver DESIGN.md y PRODUCT.md.

El motor utiliza handles de Windows, identidad, metadatos y SHA-256; SQLite persiste intenciones antes de mover. Deshacer conserva conflictos para reintentar. Ejecutar pruebas solo con datos sintéticos. ORDENA_DATA_DIR aísla preferencias e historial. Los scripts setup.ps1 y build.ps1 configuran y empaquetan. GitHub Actions valida Windows; docs/ es el sitio estático de GitHub Pages, no una versión web del organizador. Revisar VALIDATION-1.3.0.md para evidencia y límites.
