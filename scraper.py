import os
import re
import asyncio
from urllib.parse import urljoin
from scrapling import Fetcher, StealthyFetcher
from tqdm import tqdm
import config
from logger import log_error

def clean_filename(filename, title=None):
    """Cleans the filename for storage."""
    if title:
        base = re.sub(r'[<>:"/\\|?*]', '_', title)
        base = base.strip()[:100]
        return f"{base}.pdf"
    
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    return filename.strip()

async def download_pdf(fetcher, url, filename):
    """Downloads a PDF using the provided fetcher."""
    try:
        response = fetcher.get(url)
        if response.status == 200:
            with open(os.path.join(config.DOWNLOAD_DIR, filename), 'wb') as f:
                f.write(response.content)
            return True
        else:
            log_error(config.ERROR_LOG_FILE, url, f"Status code: {response.status}")
    except Exception as e:
        log_error(config.ERROR_LOG_FILE, url, str(e))
    return False

async def main():
    if not os.path.exists(config.DOWNLOAD_DIR):
        os.makedirs(config.DOWNLOAD_DIR)
        print(f"Directory '{config.DOWNLOAD_DIR}' created.")

    # Select the fetcher based on stealth settings
    if config.USE_STEALTH:
        fetcher = StealthyFetcher()
        if config.ADAPTIVE_MODE:
            fetcher.adaptive = True
    else:
        fetcher = Fetcher()

    print(f"Starting scraper at: {config.START_URL}")
    
    # Placeholder for pagination and detail logic
    # This is a template, users can adapt the loop below
    try:
        response = fetcher.get(config.START_URL)
        # Adaptor can be used for parsing if needed: 
        # from scrapling import Adaptor
        # adaptor = Adaptor(response.text)
        
        # Example logic for Eurofound (can be generalized more with custom functions)
        article_links = response.css(config.LIST_LINKS_SELECTOR).attribs('href')
        article_links = [urljoin(config.BASE_URL, link) for link in article_links]
        
        if config.LINK_FILTER_TEXT:
            # Simple text filter example
            article_links = [link for link in article_links if config.LINK_FILTER_TEXT.lower() in link.lower() or "publications" in link.lower()]

        print(f"Found {len(article_links)} potential articles.")

        for url in tqdm(article_links, desc="Processing Articles"):
            # Detail page processing
            try:
                detail_resp = fetcher.get(url)
                # Logic to find download button or link
                # This depends heavily on the target site
                # For SPA/JS heavy sites, use DynamicFetcher or handle with StealthyFetcher's capabilities
                
                # Simple example: look for PDFs in anchors
                pdf_links = detail_resp.css('a[href$=".pdf"]').attribs('href')
                for pdf_url in pdf_links:
                    full_pdf_url = urljoin(config.BASE_URL, pdf_url)
                    filename = clean_filename(pdf_url.split('/')[-1])
                    if await download_pdf(fetcher, full_pdf_url, filename):
                        print(f"Downloaded: {filename}")
            except Exception as e:
                log_error(config.ERROR_LOG_FILE, url, f"Error processing detail page: {e}")

    except Exception as e:
        log_error(config.ERROR_LOG_FILE, config.START_URL, f"Failed to load start URL: {e}")

if __name__ == "__main__":
    asyncio.run(main())
