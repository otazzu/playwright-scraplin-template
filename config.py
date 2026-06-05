# Configuration for the generic scraper

# URLs and Target Information
BASE_URL = "https://example.com"
START_URL = "https://example.com/list-page"

# Selectors (To be adapted for other sites)
# Selector for download links directly in the list cards
DOWNLOAD_SELECTOR = "a.download-link-selector"

# Selector for the "Next" page button in pagination
PAGINATION_SELECTOR = "a.next-page-selector"


# Paths and Directories
DOWNLOAD_DIR = "download"
ERROR_LOG_FILE = "error_descargas.csv"

# Stealth Settings (Scrapling)
USE_STEALTH = True
ADAPTIVE_MODE = True
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
