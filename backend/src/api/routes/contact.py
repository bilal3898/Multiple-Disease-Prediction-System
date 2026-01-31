"""
Contact API Routes
------------------
Endpoints for handling contact form submissions and sending emails
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional
import json
from datetime import datetime
from src.api.services.email_service import send_email_to_admin

router = APIRouter(prefix="/contact", tags=["Contact"])

class ContactForm(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str

@router.post("/send")
async def send_contact_email(contact_data: ContactForm):
    """Send contact form email to the admin"""
    try:
        # Log the submission
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "name": contact_data.name,
            "email": contact_data.email,
            "subject": contact_data.subject,
            "message": contact_data.message
        }
        
        # Save to log file
        with open("contact_submissions.json", "a") as f:
            f.write(json.dumps(log_entry) + "\n")
        
        # Send email notification
        email_result = send_email_to_admin(
            name=contact_data.name,
            email=contact_data.email,
            subject=contact_data.subject,
            message=contact_data.message
        )
        
        if email_result["success"]:
            return {
                "success": True,
                "message": "Your message has been sent successfully. We'll get back to you soon!"
            }
        else:
            # Still return success to user but log the email issue
            print(f"Email service issue: {email_result.get('error', 'Unknown error')}")
            return {
                "success": True,
                "message": "Your message has been received. We'll get back to you soon!"
            }
        
    except Exception as e:
        print(f"Error processing contact form: {e}")
        raise HTTPException(status_code=500, detail="Failed to send message. Please try again later.")
