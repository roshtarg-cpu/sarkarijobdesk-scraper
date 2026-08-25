"""Main scraper logic for SarkariJobDesk."""
import asyncio
import httpx
from apify import Actor
from datetime import datetime
from typing import Dict, List, Optional
from .parser import extract_job_links, parse_job_details, parse_listing_page


USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'


async def fetch_page(url: str, timeout: int = 30) -> Optional[str]:
    """Fetch a page with retries."""
    headers = {'User-Agent': USER_AGENT}
    
    for attempt in range(3):
        try:
            async with httpx.AsyncClient(follow_redirects=True, timeout=timeout) as client:
                response = await client.get(url, headers=headers)
                if response.status_code == 200:
                    return response.text
                else:
                    Actor.log.warning(f'HTTP {response.status_code} for {url}')
        except Exception as e:
            Actor.log.warning(f'Attempt {attempt + 1} failed for {url}: {e}')
            if attempt < 2:
                await asyncio.sleep(2 ** attempt)
    
    return None


async def scrape_category(
    category: str,
    search_query: Optional[str],
    include_details: bool,
    max_results: int
) -> List[Dict]:
    """Scrape jobs from a category."""
    base_url = f'https://www.sarkarijobdesk.com/category/{category}'
    
    Actor.log.info(f'Fetching category page: {base_url}')
    html = await fetch_page(base_url)
    
    if not html:
        Actor.log.error(f'Failed to fetch category page: {base_url}')
        return []
    
    # Extract job links
    job_links = extract_job_links(html, category)
    Actor.log.info(f'Found {len(job_links)} job links in category')
    
    # Filter by search query if provided
    if search_query:
        job_links = [
            link for link in job_links
            if search_query.lower() in link.lower()
        ]
        Actor.log.info(f'Filtered to {len(job_links)} links matching "{search_query}"')
    
    # Limit to maxResults
    job_links = job_links[:max_results]
    
    jobs = []
    
    if include_details:
        # Scrape full details for each job
        Actor.log.info(f'Scraping full details for {len(job_links)} jobs...')
        
        for i, url in enumerate(job_links, 1):
            html = await fetch_page(url)
            if html:
                job_data = parse_job_details(html, url, category)
                if job_data:
                    jobs.append(job_data)
                    await Actor.push_data(job_data)
                    
                    if i % 10 == 0:
                        Actor.log.info(f'Scraped {i}/{len(job_links)} jobs')
            
            # Rate limiting
            if i < len(job_links):
                await asyncio.sleep(0.5)
    else:
        # Quick scrape - just titles and URLs
        Actor.log.info(f'Quick scrape mode: extracting {len(job_links)} job listings')
        
        for i, link_data in enumerate(parse_listing_page(html, category)[:max_results], 1):
            job_data = {
                'jobTitle': link_data['title'],
                'postName': None,
                'organization': None,
                'totalPosts': None,
                'category': category,
                'ageLimit': None,
                'salary': None,
                'applicationFee': None,
                'lastDate': None,
                'qualification': None,
                'url': link_data['url'],
                'scrapedAt': datetime.utcnow().isoformat() + 'Z'
            }
            jobs.append(job_data)
            await Actor.push_data(job_data)
    
    return jobs


async def main() -> None:
    """Main actor entry point."""
    async with Actor:
        # Get input
        actor_input = await Actor.get_input() or {}
        
        category = actor_input.get('category', 'latest-jobs')
        search_query = actor_input.get('searchQuery')
        include_details = actor_input.get('includeDetails', True)
        max_results = actor_input.get('maxResults', 50)
        
        Actor.log.info(f'Starting SarkariJobDesk scraper')
        Actor.log.info(f'Category: {category}')
        Actor.log.info(f'Search query: {search_query or "None"}')
        Actor.log.info(f'Include details: {include_details}')
        Actor.log.info(f'Max results: {max_results}')
        
        # Scrape jobs
        jobs = await scrape_category(
            category=category,
            search_query=search_query,
            include_details=include_details,
            max_results=max_results
        )
        
        Actor.log.info(f'✅ Scraping completed: {len(jobs)} jobs extracted')
        
        # Save task context
        await Actor.set_value('SAVED-TASK', {
            'actorId': Actor.get_env().get('actor_id'),
            'actorRunId': Actor.get_env().get('actor_run_id'),
            'defaultDatasetId': Actor.get_env().get('default_dataset_id'),
            'startedAt': Actor.get_env().get('started_at'),
            'input': actor_input,
            'stats': {
                'itemsScraped': len(jobs),
                'category': category,
                'includeDetails': include_details
            }
        })


if __name__ == '__main__':
    asyncio.run(main())
