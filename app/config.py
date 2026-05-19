from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GEMINI_API_KEY: str = ""
    SMTP_SERVER: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    GOOGLE_SHEETS_CREDENTIALS_FILE: str = "credentials.json"
    SPREADSHEET_ID: str = ""
    DRIVE_FOLDER_ID: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
