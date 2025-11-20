import requests
import smtplib
from email.mime.text import MIMEText

class NotificationService:
    def send_webhook(self, url: str, data: dict):
        try:
            requests.post(url, json=data)
        except Exception as e:
            print(f"Failed to send webhook: {e}")

    def send_email(self, to_email: str, subject: str, body: str):
        # Mock implementation - just print
        print(f"Sending email to {to_email}: {subject}")
        # In real implementation, configure SMTP server
