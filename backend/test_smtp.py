"""
Test SMTP Email
---------------
Direct test of SMTP email functionality
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

def test_smtp_email():
    """Test SMTP email sending directly"""
    try:
        # Email configuration
        smtp_host = "smtp.gmail.com"
        smtp_port = 587
        smtp_user = "bilalpasha607@gmail.com"
        smtp_password = "zeeb gqvq iqim uqzs"
        to_email = "bilalpasha607@gmail.com"
        
        # Create email message
        msg = MIMEMultipart()
        msg['From'] = smtp_user
        msg['To'] = to_email
        msg['Subject'] = "🧪 SMTP Test - AI Disease Predictor"
        
        # Email body
        body = f"""
🎉 SMTP EMAIL TEST SUCCESSFUL!

This is a test email from the AI Disease Predictor system to verify that SMTP is working correctly.

📅 Test Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
📧 From: {smtp_user}
📧 To: {to_email}
🔐 SMTP Server: {smtp_host}:{smtp_port}

If you receive this email, it means:
✅ SMTP credentials are correct
✅ Gmail App Password is working
✅ Email sending is functional
✅ Contact form will send real emails to your inbox!

🚀 Ready for production use!

---
AI Disease Prediction System
        """.strip()
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email
        print("🔌 Connecting to SMTP server...")
        server = smtplib.SMTP(smtp_host, smtp_port)
        server.starttls()
        print("🔐 Logging in...")
        server.login(smtp_user, smtp_password)
        print("📧 Sending email...")
        server.send_message(msg)
        server.quit()
        
        print("✅ EMAIL SENT SUCCESSFULLY!")
        print(f"📧 Check your inbox: {to_email}")
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing SMTP Email Configuration")
    print("="*50)
    success = test_smtp_email()
    print("="*50)
    if success:
        print("🎉 SMTP test completed successfully!")
    else:
        print("💡 Check your Gmail App Password and settings")
