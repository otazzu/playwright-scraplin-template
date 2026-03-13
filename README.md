# Scraper Template (Scrapling)

Este proyecto es una plantilla genérica diseñada para realizar web scraping de forma eficiente y segura utilizando la biblioteca `scrapling`. Está configurado por defecto para extraer publicaciones de Eurofound, pero puede adaptarse fácilmente a otros sitios web.

## Características

- **Motor Scrapling**: Utiliza `scrapling` para un scraping rápido y con capacidades de sigilo (stealth).
- **Modo Adaptativo**: Configurado para ajustarse a diferentes estructuras de página.
- **Descarga de PDFs**: Incluye lógica para identificar y descargar archivos PDF automáticamente.
- **Registro de Errores**: Guarda cualquier fallo de descarga o navegación en un archivo CSV (`error_descargas.csv`).
- **Barra de Progreso**: Utiliza `tqdm` para visualizar el avance del scraping.

## Estructura del Proyecto

- `scraper.py`: El script principal con la lógica de navegación y descarga.
- `config.py`: Archivo de configuración para URLs, selectores y rutas.
- `logger.py`: Utilidad para inicializar y escribir en el log de errores.
- `requirements.txt`: Lista de dependencias del proyecto.
- `download/`: Carpeta (creada automáticamente) donde se guardan los archivos descargados.

## Requisitos

- Python 3.7+
- Dependencias listadas en `requirements.txt`

## Instalación

1. Clona o copia este repositorio en tu máquina local.
2. Instala las dependencias necesarias:

   ```bash
   pip install -r requirements.txt
   ```

3. Instala los navegadores necesarios para Playwright (requerido por scrapling):

   ```bash
   playwright install
   ```

## Configuración (`config.py`)

Puedes adaptar el scraper modificando los siguientes valores en `config.py`:

- **URLs**:
  - `BASE_URL`: Dominio base del sitio.
  - `START_URL`: URL donde comienza la extracción (ej. listado de artículos).
- **Selectores**:
  - `LIST_LINKS_SELECTOR`: Selector CSS para encontrar los enlaces a las páginas de detalle.
  - `LINK_FILTER_TEXT`: Filtro de texto opcional para los enlaces encontrados.
  - `DOWNLOAD_SELECTOR`: Selector para el botón o enlace de descarga en la página de detalle.
- **Rutas**:
  - `DOWNLOAD_DIR`: Nombre de la carpeta de descargas.
  - `ERROR_LOG_FILE`: Nombre del archivo CSV para el registro de errores.

## Uso

Para ejecutar el scraper, simplemente ejecuta el script principal:

```bash
python scraper.py
```

El script creará la carpeta de descargas si no existe, procesará los enlaces encontrados y descargará los archivos PDF correspondientes.

## Manejo de Errores

Si durante la ejecución ocurre algún problema (error de conexión, selector no encontrado, fallo en descarga), la información se guardará en `error_descargas.csv` con el siguiente formato:
- `URL`: La dirección donde ocurrió el error.
- `Error`: Descripción o mensaje de error capturado.
