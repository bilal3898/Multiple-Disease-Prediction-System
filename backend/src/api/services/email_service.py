"""
Email Service
-------------
Email service using SMTP to send real emails
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from src.config.settings import settings

def send_email_to_admin(name: str, email: str, subject: str, message: str):
    """Send actual email notification to admin using SMTP"""
    try:
        # Create email message
        msg = MIMEMultipart()
        msg['From'] = settings.FROM_EMAIL
        msg['To'] = settings.CONTACT_EMAIL
        msg['Subject'] = f"AI Disease Predictor - {subject}"
        msg['Reply-To'] = email
        
        # Email body
        body = f"""
New Contact Form Submission from AI Disease Predictor System

📅 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
👤 Name: {name}
📧 Email: {email}
📋 Subject: {subject}

💬 Message:
{message}

---
This message was sent from the AI Disease Prediction System contact form.
Reply directly to this email to contact the user.
        """.strip()
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email using SMTP
        server = smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT)
        server.starttls()
        server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        # Log successful email
        print(f"\n📧 EMAIL SENT SUCCESSFULLY!")
        print(f"📧 To: {settings.CONTACT_EMAIL}")
        print(f"👤 From: {name} ({email})")
        print(f"📋 Subject: {subject}")
        print(f"📅 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*50)
        
        return {
            "success": True,
            "message": "Email sent successfully!",
            "email_sent": True
        }
        
    except Exception as e:
        print(f"Error sending email: {e}")
        
        # Fallback: save notification for later
        notification = {
            "to": settings.CONTACT_EMAIL,
            "from_name": name,
            "from_email": email,
            "subject": f"AI Disease Predictor - {subject}",
            "message": f"""
New Contact Form Submission from AI Disease Predictor System

📅 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
👤 Name: {name}
📧 Email: {email}
📋 Subject: {subject}

💬 Message:
{message}

---
This message was sent from the AI Disease Prediction System contact form.
Reply directly to this email to contact the user.
            """.strip(),
            "timestamp": datetime.now().isoformat(),
            "error": str(e)
        }
        
        # Save failed notification
        with open("failed_email_notifications.json", "a") as f:
            import json
            f.write(json.dumps(notification) + "\n")
        
        return {
            "success": False,
            "message": "Failed to send email, but notification saved.",
            "error": str(e),
            "notification_saved": True
        }
