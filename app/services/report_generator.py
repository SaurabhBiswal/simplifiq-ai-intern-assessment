import os
from jinja2 import Environment, FileSystemLoader
from playwright.async_api import async_playwright
import markdown

async def generate_pdf(name: str, company_name: str, enriched_data: str) -> str:
    """Generate a personalized PDF report using HTML templates and Playwright."""
    
    # Convert markdown from Gemini to HTML
    enriched_html = markdown.markdown(enriched_data)
    
    # Render HTML template
    env = Environment(loader=FileSystemLoader("app/templates"))
    template = env.get_template("report_template.html")
    
    html_out = template.render(
        name=name,
        company_name=company_name,
        enriched_html=enriched_html
    )
    
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    pdf_path = os.path.join(output_dir, f"{company_name.replace(' ', '_')}_Report.pdf")
    
    # Generate PDF using playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.set_content(html_out)
        await page.pdf(path=pdf_path, format="A4", margin={"top": "20px", "bottom": "20px", "left": "20px", "right": "20px"})
        await browser.close()
        
    return pdf_path
