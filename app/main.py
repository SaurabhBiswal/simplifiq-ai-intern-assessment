from fastapi import FastAPI, BackgroundTasks, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.schemas import LeadCreate
from app.services.enrichment import enrich_company_data
from app.services.report_generator import generate_pdf
from app.services.email_service import send_email_with_pdf
from app.services.sheets_service import append_to_sheets
from app.services.drive_service import upload_to_drive
import os

app = FastAPI(title="SimplifIQ Lead Automation Prototype")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

async def process_lead_workflow(lead: LeadCreate):
    """End-to-end background workflow."""
    status = "Processing"
    try:
        # 1. Enrich data
        print(f"Starting enrichment for {lead.company_name}...")
        enriched_data = enrich_company_data(lead.company_name, str(lead.company_website))
        
        # 2. Generate PDF
        print("Generating PDF report...")
        pdf_path = await generate_pdf(lead.name, lead.company_name, enriched_data)
        
        # 3. Send Email
        print("Sending email...")
        email_sent = await send_email_with_pdf(lead.email, lead.name, pdf_path)
        status = "Completed" if email_sent else "Email Failed"
        
        # 4. Archiving and Logging (Bonus)
        print("Archiving and logging...")
        upload_to_drive(pdf_path)
        
    except Exception as e:
        print(f"Error in workflow: {e}")
        status = f"Failed: {str(e)[:50]}"
    finally:
        append_to_sheets(lead.name, lead.email, lead.company_name, status)


@app.get("/", response_class=HTMLResponse)
async def get_form(request: Request):
    """Serve the frontend lead capture form."""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/submit-lead")
async def submit_lead(
    background_tasks: BackgroundTasks,
    name: str = Form(...),
    email: str = Form(...),
    company_name: str = Form(...),
    company_website: str = Form(...)
):
    """Handles lead submission and triggers background automation."""
    try:
        lead = LeadCreate(
            name=name, 
            email=email, 
            company_name=company_name, 
            company_website=company_website
        )
        
        # Enqueue the background task
        background_tasks.add_task(process_lead_workflow, lead)
        
        return {"message": "Lead submitted successfully. The automated workflow has started."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
