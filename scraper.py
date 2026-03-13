import os
import re
import asyncio
import random
from urllib.parse import urljoin, unquote
from scrapling import AsyncFetcher
import config
from logger import log_error
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich import print as rprint

console = Console()

def clean_filename(filename, title=None):
    """Cleans the filename for storage."""
    # First, unquote URL encoding (like %20)
    if not title:
        filename = unquote(filename)
    
    if title:
        base = unquote(title)
        base = re.sub(r'[^a-zA-Z0-9\-_]', '_', base)
        base = base.strip()[:100]
        return f"{base}.pdf"
    
    # Allow only alphanumeric, hyphen, and underscore
    filename = re.sub(r'[^a-zA-Z0-9\-_.]', '_', filename)
    # Ensure it's not just underscores and remove duplicates
    filename = re.sub(r'_+', '_', filename)
    return filename.strip('_')

async def download_pdf(fetcher, url, filename):
    """Downloads a PDF using the provided fetcher with verification."""
    file_path = os.path.join(config.DOWNLOAD_DIR, filename)
    
    # Skip if already downloaded
    if os.path.exists(file_path):
        return "skipped"

    try:
        # Add random delay to avoid bot detection (2-5 seconds)
        await asyncio.sleep(random.uniform(2, 5))
        
        response = await fetcher.get(url)
        
        # Check if the response is actually a PDF
        # Some servers don't send the Content-Type header correctly
        content_type = (response.headers.get('Content-Type') or '').lower()
        is_pdf_header = 'application/pdf' in content_type
        is_pdf_content = response.body.startswith(b'%PDF-')
        
        if response.status == 200:
            if is_pdf_header or is_pdf_content:
                with open(file_path, 'wb') as f:
                    f.write(response.body)
                return "downloaded"
            else:
                # Definitely not a PDF
                log_error(config.ERROR_LOG_FILE, url, f"Non-PDF content received. Type: {content_type}, Size: {len(response.body)}")
                return "failed"
        else:
            log_error(config.ERROR_LOG_FILE, url, f"HTTP Error Status: {response.status}")
    except Exception as e:
        log_error(config.ERROR_LOG_FILE, url, f"Exception: {str(e)}")
    return "failed"

async def main():
    console.print(Panel.fit("[bold blue]EU Publications Scraper[/bold blue]\n[italic]Premium Edition[/italic]", border_style="bright_blue"))
    
    # Ensure directory exists with absolute path for robustness
    if not os.path.exists(config.DOWNLOAD_DIR):
        os.makedirs(config.DOWNLOAD_DIR, exist_ok=True)
        console.print(f"[green]✔[/green] Directory '{config.DOWNLOAD_DIR}' created.")
    else:
        console.print(f"[green]✔[/green] Directory '{config.DOWNLOAD_DIR}' ready.")

    # Initialize AsyncFetcher with User-Agent
    fetcher = AsyncFetcher(user_agent=config.USER_AGENT)

    console.print(f"🚀 Starting scraper at: [cyan]{config.START_URL}[/cyan]")
    
    current_url = config.START_URL
    page_count = 0
    
    try:
        while current_url:
            page_count += 1
            console.print(f"\n[bold green]➜[/bold green] [bold]Processing Page {page_count}[/bold]: [dim]{current_url}[/dim]")
            
            response = await fetcher.get(current_url)
            
            # Find download links
            download_links = response.css(config.DOWNLOAD_SELECTOR + "::attr(href)").getall()
            
            if not download_links:
                console.print("[yellow]⚠ No download links found on this page.[/yellow]")
            else:
                download_links = list(set(download_links)) # Remove duplicates
                console.print(f"Found [bold]{len(download_links)}[/bold] unique download links.")
                
                with Progress(
                    SpinnerColumn(),
                    TextColumn("[progress.description]{task.description}"),
                    BarColumn(),
                    TaskProgressColumn(),
                    console=console,
                    transient=True 
                ) as progress:
                    download_task = progress.add_task("[cyan]Downloading...", total=len(download_links))
                    
                    for pdf_url in download_links:
                        full_pdf_url = urljoin(config.BASE_URL, pdf_url)
                        filename_part = pdf_url.split('/')[-1].split('?')[0]
                        filename = clean_filename(filename_part)
                        if not filename.endswith('.pdf'):
                            filename += ".pdf"
                            
                        status = await download_pdf(fetcher, full_pdf_url, filename)
                        
                        if status == "skipped":
                            desc = f"[yellow]Skipped:[/] [dim]{filename[:30]}...[/dim]"
                        elif status == "downloaded":
                            desc = f"[green]Success:[/] [white]{filename[:30]}...[/white]"
                        else:
                            desc = f"[red]Failed:[/] [white]{filename[:30]}...[/white]"
                            
                        progress.update(download_task, advance=1, description=desc)
            
            # Find the next page link
            next_page_link = response.css(config.PAGINATION_SELECTOR + "::attr(href)").getall()
            if next_page_link:
                current_url = urljoin(current_url, next_page_link[0])
                # Small pause between pages
                await asyncio.sleep(random.uniform(1, 4))
            else:
                console.print("\n[bold blue]🏁 No more pages to process.[/bold blue]")
                current_url = None

    except Exception as e:
        log_error(config.ERROR_LOG_FILE, config.START_URL, f"Error during scraping process: {e}")
        console.print(f"[bold red]Critical error:[/] {e}")

if __name__ == "__main__":
    asyncio.run(main())
