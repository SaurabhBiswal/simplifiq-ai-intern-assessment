from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from oauth2client.service_account import ServiceAccountCredentials
from app.config import settings
import os

def upload_to_drive(pdf_path: str):
    """Uploads the generated PDF to a specific Google Drive folder."""
    if not settings.GOOGLE_SHEETS_CREDENTIALS_FILE or not settings.DRIVE_FOLDER_ID:
        print("Google Drive credentials or Folder ID not configured.")
        return

    try:
        scope = ["https://www.googleapis.com/auth/drive.file"]
        creds = ServiceAccountCredentials.from_json_keyfile_name(settings.GOOGLE_SHEETS_CREDENTIALS_FILE, scope)
        service = build('drive', 'v3', credentials=creds)
        
        file_metadata = {
            'name': os.path.basename(pdf_path),
            'parents': [settings.DRIVE_FOLDER_ID]
        }
        media = MediaFileUpload(pdf_path, mimetype='application/pdf')
        
        file = service.files().create(body=file_metadata, media_body=media, fields='id').execute()
        print(f"File uploaded successfully to Google Drive. File ID: {file.get('id')}")
    except Exception as e:
        print(f"Failed to upload to Google Drive: {e}")
