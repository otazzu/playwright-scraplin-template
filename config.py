# Configuration for the generic scraper

# URLs and Target Information
BASE_URL = "https://www.eurofound.europa.eu"
START_URL = "https://www.eurofound.europa.eu/en/publications/all"

# Selectors (To be adapted for other sites)
# Selector for article links in the list page
LIST_LINKS_SELECTOR = 'a[href^="/en/publications/all/"]'
# Text to filter links (e.g., 'Read more') - Set to None if not needed
LINK_FILTER_TEXT = "Read more"

# Selector for the download button/link in the detail page
DOWNLOAD_SELECTOR = "button.bg-sky-500:has-text('Download')"
# Alternative: fallback to direct PDF links
PDF_FALLBACK_SELECTOR = "a"

# Paths and Directories
DOWNLOAD_DIR = "download"
ERROR_LOG_FILE = "error_descargas.csv"

# Stealth Settings (Scrapling)
USE_STEALTH = True
ADAPTIVE_MODE = True
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
