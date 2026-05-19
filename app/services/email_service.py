import aiosmtplib
from email.message import EmailMessage
import os
from app.config import settings

async def send_email_with_pdf(to_email: str, name: str, pdf_path: str):
    """Sends an email with the generated PDF report attached."""
    if not settings.SMTP_USERNAME or not settings.SMTP_PASSWORD:
        print(f"SMTP credentials not configured. Skipping email to {to_email}.")
        return False

    message = EmailMessage()
    message["From"] = settings.SMTP_USERNAME
    message["To"] = to_email
    message["Subject"] = "Your Personalized Company Audit Report"
    
    body = f"""
    Hi {name},
    
    Thank you for submitting your lead information. We have generated a personalized audit report for your company.
    Please find the report attached to this email.
    
    Best regards,
    SimplifIQ Team
    """
    message.set_content(body)

    with open(pdf_path, "rb") as f:
        pdf_data = f.read()
    
    message.add_attachment(
        pdf_data, 
        maintype="application", 
        subtype="pdf", 
        filename=os.path.basename(pdf_path)
    )

    try:
        await aiosmtplib.send(
            message,
            hostname=settings.SMTP_SERVER,
            port=settings.SMTP_PORT,
            username=settings.SMTP_USERNAME,
            password=settings.SMTP_PASSWORD,
            use_tls=False,
            start_tls=True
        )
        print(f"Email sent successfully to {to_email}")
        return True
    except Exception as e:
        print(f"Failed to send email to {to_email}: {e}")
        return False
