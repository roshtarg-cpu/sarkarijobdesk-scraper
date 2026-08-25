"""HTML parsing and data extraction utilities."""
import re
from bs4 import BeautifulSoup
from datetime import datetime
from typing import Dict, List, Optional


def extract_job_links(html: str, category: str) -> List[str]:
    """Extract job posting links from category page."""
    soup = BeautifulSoup(html, 'lxml')
    links = []
    
    # Find all links to job posts
    for link in soup.find_all('a', href=True):
        href = link['href']
        if '/post/' in href and 'sarkarijobdesk.com' in href:
            if href not in links:
                links.append(href)
    
    return links


def parse_job_details(html: str, url: str, category: str) -> Optional[Dict]:
    """Extract job details from individual job page."""
    soup = BeautifulSoup(html, 'lxml')
    
    try:
        # Extract title
        title_tag = soup.find('h1')
        job_title = title_tag.text.strip() if title_tag else None
        
        if not job_title:
            return None
        
        # Initialize data
        data = {
            'jobTitle': job_title,
            'postName': None,
            'organization': None,
            'totalPosts': None,
            'category': category,
            'ageLimit': None,
            'salary': None,
            'applicationFee': None,
            'lastDate': None,
            'qualification': None,
            'url': url,
            'scrapedAt': datetime.utcnow().isoformat() + 'Z'
        }
        
        # Extract organization from title
        org_patterns = [
            r'^([A-Z][A-Z\s]+?)\s+(?:Recruitment|Jobs|Notification)',
            r'([A-Z]{2,})\s+',
        ]
        for pattern in org_patterns:
            match = re.search(pattern, job_title)
            if match:
                data['organization'] = match.group(1).strip()
                break
        
        # Extract structured data from page
        text = soup.get_text()
        
        # Last date
        last_date_patterns = [
            r'Last Date[:\s]+(\d{2}/\d{2}/\d{4})',
            r'Apply.*?Last Date[:\s]+(\d{2}/\d{2}/\d{4})',
            r'Last Date for Apply Online[:\s]+(\d{2}/\d{2}/\d{4})',
        ]
        for pattern in last_date_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                data['lastDate'] = match.group(1)
                break
        
        # Total posts/vacancies
        post_patterns = [
            r'Total Post[s]?[:\s]+(\d+)',
            r'(?:Vacancy|Vacancies)[:\s]+(\d+)',
            r'(\d+)\s+Post',
        ]
        for pattern in post_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                data['totalPosts'] = match.group(1)
                break
        
        # Age limit
        age_patterns = [
            r'Age Limit[:\s]+([\d\-\s]+(?:years?|Y(?:ears?)?))',
            r'Age[:\s]+([\d]{2}\s*(?:to|-)\s*[\d]{2})',
        ]
        for pattern in age_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                data['ageLimit'] = match.group(1).strip()
                break
        
        # Application fee
        fee_patterns = [
            r'Application Fee[:\s]+((?:Rs\.?|₹)?\s*[\d,]+(?:/-)?\s*(?:for\s+\w+)?)',
            r'Fee[:\s]+((?:Rs\.?|₹)?\s*[\d,]+)',
        ]
        for pattern in fee_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                data['applicationFee'] = match.group(1).strip()
                break
        
        # Salary
        salary_patterns = [
            r'Salary[:\s]+((?:Rs\.?|₹)?\s*[\d,]+\s*(?:to|-)\s*(?:Rs\.?|₹)?\s*[\d,]+)',
            r'Pay Scale[:\s]+([\d,]+\s*(?:to|-)\s*[\d,]+)',
        ]
        for pattern in salary_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                data['salary'] = match.group(1).strip()
                break
        
        # Qualification
        qual_patterns = [
            r'Qualification[:\s]+([A-Za-z\s,/]+(?:Degree|Graduate|Diploma|12th|10th))',
            r'Educational Qualification[:\s]+([A-Za-z\s,/]+(?:Degree|Graduate))',
        ]
        for pattern in qual_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                data['qualification'] = match.group(1).strip()
                break
        
        # Extract post name from table if available
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all(['td', 'th'])
                if len(cells) >= 2:
                    header = cells[0].get_text(strip=True).lower()
                    if 'post name' in header:
                        data['postName'] = cells[1].get_text(strip=True)
                        break
        
        return data
        
    except Exception as e:
        print(f"Error parsing job {url}: {e}")
        return None


def parse_listing_page(html: str, category: str) -> List[Dict]:
    """Quick parse job listings from category page (lightweight)."""
    soup = BeautifulSoup(html, 'lxml')
    jobs = []
    
    # Find all job links
    for link in soup.find_all('a', href=True):
        href = link['href']
        if '/post/' in href and 'sarkarijobdesk.com' in href:
            title = link.get_text(strip=True)
            if title and len(title) > 10:  # Filter out noise
                jobs.append({
                    'url': href,
                    'title': title
                })
    
    return jobs
