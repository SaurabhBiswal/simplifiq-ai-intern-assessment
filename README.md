# SimplifIQ Lead Intake Automation

This is a working prototype for the SimplifIQ AI Software Developer Intern Assessment. It automates the workflow of capturing lead information, enriching company data using AI, generating a personalized PDF report, and emailing it to the prospect.

## Features Completed
1. **Lead Intake Form**: A premium, visually appealing UI built with Tailwind CSS.
2. **Data Enrichment**: Scrapes the company website and uses Google Gemini to generate a structured AI summary.
3. **PDF Generation**: Renders a visually appealing HTML template and converts it to PDF using Playwright.
4. **Email Delivery**: Uses `aiosmtplib` to send the generated PDF to the submitted email.
5. **Bonus - Sheets Logging**: Appends lead data to a Google Sheet using the Google Sheets API.
6. **Bonus - Drive Archiving**: Uploads the generated PDF to a Google Drive folder using the Google Drive API.

## Architecture & System Design
- **Backend Framework**: FastAPI. Chosen for its native asynchronous support (`BackgroundTasks`) which is critical for long-running workflows like web scraping, AI generation, and PDF rendering without blocking the UI.
- **AI Model**: Google Gemini (`google-genai`). Fast, efficient, and great at summarizing HTML/text scraped from websites.
- **PDF Generation**: Playwright + Jinja2. Creating HTML templates allows for complex, beautiful designs (unlike basic PDF libraries). Playwright's headless browser ensures the PDF looks exactly like the HTML template.
- **Resilience**: The workflow is wrapped in `try-except` blocks. If one component fails (e.g., API key invalid), sensible fallbacks ensure the process handles errors gracefully and logs the status to Google Sheets.

## Setup Instructions

### 1. Prerequisites
- Python 3.10+
- Google Gemini API Key
- Gmail App Password (for SMTP)
- Google Cloud Service Account Credentials (for Sheets and Drive APIs)

### 2. Installation

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On Mac/Linux
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install fastapi uvicorn pydantic pydantic-settings requests beautifulsoup4 jinja2 playwright python-dotenv google-genai aiosmtplib gspread google-api-python-client oauth2client markdown
   ```

3. Install Playwright browser binaries (for PDF generation):
   ```bash
   playwright install chromium
   ```

### 3. Configuration
1. Rename `.env.example` to `.env`.
2. Fill in your API keys and credentials:
   - `GEMINI_API_KEY`: Your Google AI API key.
   - `SMTP_USERNAME`: Your Gmail address.
   - `SMTP_PASSWORD`: Your 16-character Gmail App Password.
   - `GOOGLE_SHEETS_CREDENTIALS_FILE`: Path to your `credentials.json` (Service Account JSON key).
   - `SPREADSHEET_ID`: The ID of your Google Sheet (from the URL).
   - `DRIVE_FOLDER_ID`: The ID of your Google Drive folder.

### 4. Running the Application
Start the FastAPI server:
```bash
uvicorn app.main:app --reload
```
Navigate to `http://localhost:8000` to view and interact with the Lead Intake Form.

## Known Limitations / Tradeoffs
- **Scraping Limitations**: The current scraper uses `requests` and `BeautifulSoup`. It works well for static sites but will not execute JavaScript. A more robust implementation would use Playwright to scrape SPA (Single Page Application) websites.
- **Token Limits**: Website text is truncated before sending to Gemini to avoid exceeding context window limits.
