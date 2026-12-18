# Caelestia-Obsidian

Tema oscuro para Obsidian de escritorio y Android. Paneles flotantes inspirados en Equibop y Fantasy, títulos por nivel como Royal Velvet y ramas de color como Baseline. Sin fuentes externas ni plugins.

## Instalación

Copiá theme.css y manifest.json a `.obsidian/themes/Caelestia/` en tu bóveda. Elegí modo oscuro y Caelestia en Ajustes → Apariencia. En Android sincronizá esa carpeta o copiá ambos archivos. El fondo móvil es oscuro y los paneles se adaptan al espacio disponible.

En Linux también podés ejecutar `python3 install.py "/ruta/a/la/bóveda"`. El instalador toma la paleta oscura actual de Caelestia si está disponible. Para actualizar automáticamente al cambiar el esquema oscuro, ejecutá `bash linux/sync.sh "/ruta/a/la/bóveda"`. El observador de systemd sigue una bóveda por usuario. Se desactiva con `systemctl --user disable --now obsidian-caelestia.path`. La copia instalada funciona sin Python.

## Transparencia en Hyprland

El CSS deja visibles los espacios entre tarjetas. La opacidad de los paneles se ajusta en --ca-panel. La preferencia de accesibilidad de reducir transparencia usa un fondo sólido.

Para Arch con electron43 y /usr/lib/obsidian/app.asar, cerrá todas las ventanas de Obsidian y arrancá con `./obsidian-caelestia`. Este lanzador experimental adapta la creación de la ventana principal en memoria para solicitar transparencia a Electron. Usa el perfil habitual. Depende de detalles internos de Obsidian 1.15.1 y Electron, que pueden cambiar. Si hay problemas, cerrá y volvé al lanzador normal. No modifica los paquetes del sistema. Mantené la opacidad de Hyprland al 99,9 % en ventanas normales de Hyprland 0.57.1 para conservar el contraste del texto.
