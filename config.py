# Configuration for the generic scraper

# URLs and Target Information
# URLs and Target Information
BASE_URL = "https://data.europa.eu"
START_URL = "https://data.europa.eu/en/publications/studies"

# Selectors (To be adapted for other sites)
# Selector for download links directly in the list cards
DOWNLOAD_SELECTOR = "a.ecl-link.ecl-file__download"

# Selector for the "Next" page button in pagination
PAGINATION_SELECTOR = "a.ecl-pagination__link[aria-label='Go to next page']"


# Paths and Directories
DOWNLOAD_DIR = "download"
ERROR_LOG_FILE = "error_descargas.csv"

# Stealth Settings (Scrapling)
USE_STEALTH = True
ADAPTIVE_MODE = True
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
