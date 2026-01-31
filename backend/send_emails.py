"""
Simple Email Sender
--------------------
A simple script to send email notifications from the contact form
"""

import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

def send_pending_emails():
    """Send all pending email notifications"""
    try:
        # Read pending notifications
        notifications = []
        try:
            with open("email_notifications.json", "r") as f:
                for line in f:
                    notifications.append(json.loads(line.strip()))
        except FileNotFoundError:
            print("No pending email notifications found.")
            return
        
        if not notifications:
            print("No pending email notifications found.")
            return
        
        print(f"Found {len(notifications)} pending email notifications...")
        
        # For now, just display the emails that would be sent
        # In production, you would configure SMTP here
        for i, notification in enumerate(notifications, 1):
            print(f"\n{'='*50}")
            print(f"Email #{i} - Ready to Send")
            print(f"{'='*50}")
            print(f"To: {notification['to']}")
            print(f"From: {notification['from_name']} ({notification['from_email']})")
            print(f"Subject: {notification['subject']}")
            print(f"Time: {notification['timestamp']}")
            print(f"\nMessage Preview:")
            print(notification['message'][:200] + "..." if len(notification['message']) > 200 else notification['message'])
            print(f"{'='*50}")
        
        print(f"\n📧 {len(notifications)} email notifications are ready to be sent!")
        print("💡 To enable actual email sending:")
        print("   1. Set up Gmail App Password")
        print("   2. Add SMTP_PASSWORD to environment variables")
        print("   3. Update the email_service.py to use actual SMTP")
        
    except Exception as e:
        print(f"Error processing pending emails: {e}")

if __name__ == "__main__":
    send_pending_emails()
