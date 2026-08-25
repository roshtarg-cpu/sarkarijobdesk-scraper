# 🇮🇳 SarkariJobDesk Scraper - Indian Government Jobs

[![Apify](https://img.shields.io/badge/Apify-Actor-06f?style=flat-square)](https://apify.com)
[![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-Apache%202.0-green?style=flat-square)](https://opensource.org/licenses/Apache-2.0)

Automate **Indian government job** data collection from **SarkariJobDesk.com** — the comprehensive portal for **Sarkari Naukri** (सरकारी नौकरी), exam results, admit cards, and recruitment notifications across **UPSC, SSC, Railway, Banking, Police**, and more.

Perfect for **AI agents**, **ChatGPT plugins**, **Claude integrations**, **job aggregators**, **recruitment automation**, and **career portals** tracking Indian government opportunities.

---

## 🎯 Features

✅ **Zero Configuration** – Scrape latest government jobs instantly  
✅ **Category Filters** – Target UPSC, SSC, Railway, Banking, Police, IBPS, TET, State PSCs  
✅ **Rich Structured Data** – Post names, vacancies, age limits, salaries, fees, deadlines  
✅ **Result & Admit Card Tracking** – Monitor exam results and admit card releases  
✅ **No Bot Protection** – Fast, reliable extraction with simple HTTP requests  
✅ **AI-Ready Output** – Clean JSON for Claude, ChatGPT, MCP servers, and automation workflows  
✅ **Affordable Pricing** – From **$0.005/job** + $0.05 start fee

---

## 📊 Output Schema

Each job listing includes:

| Field | Type | Description |
|-------|------|-------------|
| `jobTitle` | string | Full job/recruitment notification title |
| `postName` | string | Position/post name |
| `organization` | string | Recruiting organization (e.g., SBI, Railways) |
| `totalPosts` | string | Number of vacancies |
| `category` | string | Job category (UPSC, SSC, Railway, etc.) |
| `ageLimit` | string | Age eligibility criteria |
| `salary` | string | Salary/pay scale |
| `applicationFee` | string | Application fee details |
| `lastDate` | string | Application deadline |
| `url` | string | Direct link to job posting |
| `scrapedAt` | string | Extraction timestamp (ISO 8601) |

---

## 🚀 Quick Start

### Simple Search
```json
{
  "category": "railway",
  "maxResults": 50
}
```

### Advanced Filtering
```json
{
  "category": "ssc",
  "searchQuery": "junior engineer",
  "includeDetails": true,
  "maxResults": 100
}
```

### Categories Available
- `latest-jobs` – All recent postings
- `upsc` – Union Public Service Commission
- `ssc` – Staff Selection Commission
- `railway` – Indian Railways recruitment
- `ibps` – Banking (IBPS)
- `police` – Police & Force jobs
- `tet` – Teacher Eligibility Test
- `bpsc`, `uppsc`, `rpsc` – State PSCs
- `results` – Exam results
- `admit-card` – Admit card downloads

---

## 🤖 AI Integration Examples

### Use with Claude MCP
```bash
# In your Claude MCP server configuration
{
  "apify": {
    "actorId": "YOUR_USERNAME/sarkarijobdesk-scraper",
    "input": {
      "category": "upsc",
      "maxResults": 20
    }
  }
}
```

### ChatGPT Plugin / GPT Actions
```python
import requests

response = requests.post(
    "https://api.apify.com/v2/acts/YOUR_USERNAME/sarkarijobdesk-scraper/runs",
    json={
        "category": "railway",
        "searchQuery": "ticket collector",
        "maxResults": 30
    },
    headers={"Authorization": f"Bearer {APIFY_TOKEN}"}
)
```

### Python Automation
```python
from apify_client import ApifyClient

client = ApifyClient(token="YOUR_TOKEN")
run = client.actor("YOUR_USERNAME/sarkarijobdesk-scraper").call(
    run_input={
        "category": "banking",
        "includeDetails": True,
        "maxResults": 50
    }
)

for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"{job['jobTitle']} - {job['lastDate']}")
```

---

## 💡 Use Cases

🔹 **Job Aggregators** – Power Indian government job portals with real-time data  
🔹 **Career Advisors** – Track opportunities for clients across all categories  
🔹 **Recruitment Automation** – Auto-notify candidates about matching positions  
🔹 **Research & Analytics** – Analyze government hiring trends, deadlines, salary scales  
🔹 **AI Assistants** – Enable ChatGPT/Claude to answer "What are the latest UPSC jobs?"  
🔹 **Notification Services** – Alert users to new postings and deadlines

---

## 📈 Pricing

| Volume | Cost per Job | Total |
|--------|--------------|-------|
| 1-1,000 | $0.005 | $0.05 + $5 |
| 1,000-10,000 | $0.004 | $0.05 + $40 |
| 10,000+ | $0.003 | Contact for enterprise |

**Includes**: Start fee $0.05/run + per-result pricing

---

## 🔧 Configuration

### Input Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `category` | string | No | `latest-jobs` | Job category filter (upsc, ssc, railway, etc.) |
| `searchQuery` | string | No | – | Search for specific keywords in job titles |
| `includeDetails` | boolean | No | `true` | Extract full job details (vacancies, fees, etc.) |
| `maxResults` | integer | Yes | `50` | Maximum jobs to scrape (1-500) |
| `proxyConfiguration` | object | No | Apify proxy | Proxy settings (usually not needed) |

---

## ⚡ Performance

- **Speed**: ~200 jobs/minute on default settings  
- **Reliability**: 99%+ success rate (no CAPTCHA/Cloudflare)  
- **Memory**: 1024 MB recommended  
- **Platform**: Runs on Apify's cloud infrastructure

---

## 🛠️ Technical Details

- **Technology**: Python 3.11, httpx, BeautifulSoup4  
- **Data Extraction**: HTML parsing with fallback selectors  
- **Error Handling**: 3 automatic retries with exponential backoff  
- **Output Format**: JSON, CSV, Excel, XML (via Apify)

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/roshtarg-cpu/sarkarijobdesk-scraper/issues)  
- **Apify Console**: Monitor runs in [Apify Console](https://console.apify.com)  
- **Documentation**: [Apify Docs](https://docs.apify.com)

---

## 📄 License

Apache 2.0 — Free for commercial and personal use

---

**Built with ❤️ for Indian job seekers | Ready for AI agents & automation**
