# Ordena

**Tus carpetas ordenadas.** Aplicación de escritorio para Windows que permite revisar y organizar archivos localmente, con interfaz en inglés y español.

[Visitar la web](https://wasatnight.github.io/Ordena/) · [Descargar Windows v1.3.0](https://github.com/wasatnight/Ordena/releases/download/v1.3.0/Ordena-1.3.0-Windows-portable.zip) · [English](README.md)

![Ordena 1.3.0 en español, tema oscuro](assets/ordena-dark-es.png)

## Violeta Líquida — v1.3.0

Ordena adopta el lenguaje visual de StreamVox: superficies negras y grafito, luz violeta suave, acciones rosas, textos Barlow y titulares Barlow Condensed. El tema oscuro sigue al estudio de StreamVox y conserva una variante clara complementaria mediante el botón sol/luna. El idioma y la apariencia se guardan entre sesiones.

GitHub Pages aloja la presentación y las descargas. La organización de archivos sucede en la app de Windows, localmente.

## Revisa, selecciona y organiza

1. Selecciona una carpeta o arrástrala a la aplicación.
2. Revisa nombres, tamaños, categorías, destinos y nombres propuestos para evitar conflictos.
3. Incluye o excluye archivos o categorías completas. Personaliza los nombres de las categorías y sus extensiones.
4. Pulsa **Organizar** y confirma los movimientos seleccionados.
5. Usa **Deshacer última organización** para restaurar la última operación recuperable, incluso después de reiniciar.

Solo se consideran los archivos del primer nivel. Las subcarpetas existentes se conservan. Cambiar el idioma de la interfaz nunca renombra las carpetas físicas de destino.

## Protecciones

- La vista previa no mueve archivos ni crea carpetas.
- No se sobrescriben archivos existentes. Los nombres alternativos se revisan antes de mover; los conflictos que aparecen después se omiten.
- Se omiten descargas incompletas, archivos ocultos/de sistema/protegidos, bloqueados o modificados, y enlaces no admitidos.
- La clasificación utiliza extensiones. No se decodifica, abre ni ejecuta el contenido; SHA-256 comprueba cambios.
- Los movimientos verifican identificadores del sistema de archivos con handles de Windows. SQLite registra la intención antes de mover.
- Cancelar se detiene de forma segura antes del siguiente archivo. Deshacer comprueba identidad, metadatos y hash antes de restaurar, sin sobrescribir una ubicación original ocupada.

## Capturas

Todas las capturas muestran la aplicación Qt real con archivos sintéticos y rutas de ejemplo.

<details><summary>Tema claro</summary>

![Ordena con tema claro](assets/ordena-light-es.png)

</details>

<details><summary>Ayuda integrada</summary>

![Ayuda en español con ejemplos](assets/help-dark-es.png)

</details>

<details><summary>Categorías editables</summary>

![Editor de categorías](assets/rules-dark-es.png)

</details>

## Ejecutar en Windows

Descarga el ZIP portable de la versión, extrae **toda** la carpeta `Ordena` y abre `Ordena.exe`. Conserva `_internal` junto al ejecutable. No necesitas instalar Python ni utilizar una terminal. Esta compilación no está firmada y no se presenta como certificada en un Windows limpio.

Las preferencias y el historial de deshacer se guardan en el directorio de datos de la aplicación Qt para el usuario (`IvanSolano/Ordena`). `ORDENA_DATA_DIR` permite aislar los datos de prueba. Conserva el historial si todavía necesitas deshacer.

## Desarrollo y pruebas

La implementación de seguridad del sistema de archivos requiere Windows y Python 3.12 x64.

```powershell
.\setup.ps1
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\build.ps1
```

El flujo de Windows prueba motor e interfaz, compila la app portable, verifica su icono y comprueba arranque, versión, fuentes y recursos sin Python en PATH. Las pruebas utilizan archivos sintéticos desechables. Consulta el [alcance y resultados](VALIDATION-1.3.0.md).

## Sitio web

`docs/` contiene la página bilingüe de GitHub Pages con fuentes locales y capturas reales. No tiene backend ni accede a los archivos de sus visitantes. GitHub Pages sirve `main:/docs`.

## Software de terceros

Python, PySide6/Qt y las fuentes conservan sus licencias. Barlow y Barlow Condensed utilizan SIL Open Font License y sus avisos están incluidos en `third-party-licenses/`. Consulta [TERCEROS.md](TERCEROS.md). Se conserva el icono original de Ordena.
