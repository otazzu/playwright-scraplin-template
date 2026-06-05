# Playwright & Scrapling Scraper Template (Premium)

Este proyecto es un template de scraper avanzado y robusto diseñado para ser fácilmente adaptable a cualquier sitio web. Utiliza la potente biblioteca `scrapling` y ofrece una interfaz moderna y características de sigilo (stealth) para garantizar una recolección de datos fluida y profesional.

## Características "Premium"

- **Interfaz Visual Moderna**: Utiliza la biblioteca `rich` para mostrar paneles, barras de progreso dinámicas y resúmenes de estado coloridos en la terminal.
- **Evasión de Bloqueos (Stealth)**:
  - **Throttling Humano**: Introduce esperas aleatorias (2-5 segundos) entre descargas para evitar ser detectado como bot.
  - **Cabeceras Inteligentes**: Emulación de un navegador real (User-Agent, Referer, Accept-Language).
- **Verificación de Integridad (Magic Bytes)**: No se fía solo de las cabeceras del servidor; verifica el contenido real del archivo buscando la firma `%PDF-` para asegurar que cada descarga sea un documento válido.
- **Descargas Incrementales**: Comprueba si un archivo ya existe en la carpeta local antes de descargarlo, permitiendo reanudar sesiones o actualizar catálogos de forma instantánea.
- **Limpieza de Nombres**: Los nombres de los PDFs se limpian automáticamente (unquoting de URL y filtrado de caracteres especiales) para que sean legibles por humanos.
- **Registro de Errores Preciso**: Guarda fallos reales (errores HTTP o contenido no PDF) en `error_descargas.csv`.

## Requisitos

- [uv](https://docs.astral.sh/uv/) (Recomendado para la gestión de Python y dependencias)
- Python 3.10+ (gestionado automáticamente por uv)
- Dependencias principales: `scrapling`, `playwright`, `rich`, `tqdm`.

## Instalación

1. Instala las dependencias y prepara el entorno con `uv`:
   ```bash
   uv sync
   ```

2. Instala los navegadores para Playwright (requerido por scrapling):
   ```bash
   uv run playwright install
   ```

## Estructura del Proyecto

- `scraper.py`: El corazón del proyecto con la lógica avanzada de navegación, sigilo y descarga.
- `config.py`: Configuración centralizada de URLs, selectores CSS y parámetros de sigilo.
- `logger.py`: Gestión del log de errores en CSV.
- `requirements.txt`: Dependencias del sistema.
- `download/`: Carpeta (gestionada automáticamente) para los archivos PDFs.

## Uso

Simplemente ejecuta el script principal usando `uv`:

```bash
uv run scraper.py
```

El scraper iniciará una sesión con interfaz visual en la terminal, navegará por las páginas de forma automática y gestionará las descargas de forma inteligente.

## Registro de Errores

Si ocurre algún problema genuino, se registrará en `error_descargas.csv`:
- `URL`: La dirección del archivo que falló.
- `Error`: El motivo específico (ej. "HTTP Error Status: 404" o "Non-PDF content received").
