import requests
from bs4 import BeautifulSoup
from google import genai
from app.config import settings

def scrape_website(url: str) -> str:
    """Scrape basic text from the given URL."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Remove scripts, styles
        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.extract()
            
        text = soup.get_text(separator=" ", strip=True)
        # Limit text length to avoid token limits
        return text[:10000]
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return ""

def enrich_company_data(company_name: str, website: str) -> str:
    """Use Gemini to summarize the company based on its website."""
    website_text = scrape_website(website)
    
    if not settings.GEMINI_API_KEY:
        # Fallback if no API key is provided
        return f"Company Name: {company_name}\nWebsite Data: {website_text[:500]}..."

    try:
        client = genai.Client(api_key=settings.GEMINI_API_KEY)
        prompt = f"""
        Analyze the following text extracted from the website of {company_name} ({website}).
        Provide a concise summary of what the company does, its main products/services, target audience, and potential areas for operational improvement or automation.
        
        Website Content:
        {website_text[:5000]}
        
        Provide the output in a clean, structured text format suitable for a professional report.
        """
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text
    except Exception as e:
        print(f"Error in enrich_company_data: {e}")
        return f"Company Name: {company_name}. Failed to enrich data using AI."
