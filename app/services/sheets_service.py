import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
from app.config import settings

def append_to_sheets(name: str, email: str, company: str, status: str):
    """Appends lead data to a Google Sheet."""
    if not settings.GOOGLE_SHEETS_CREDENTIALS_FILE or not settings.SPREADSHEET_ID:
        print("Google Sheets credentials or Spreadsheet ID not configured.")
        return

    try:
        scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
        creds = ServiceAccountCredentials.from_json_keyfile_name(settings.GOOGLE_SHEETS_CREDENTIALS_FILE, scope)
        client = gspread.authorize(creds)
        
        sheet = client.open_by_key(settings.SPREADSHEET_ID).sheet1
        
        row = [name, email, company, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), status]
        sheet.append_row(row)
        print(f"Successfully appended {company} to Google Sheets.")
    except Exception as e:
        print(f"Failed to append to Google Sheets: {e}")
