import requests
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class NotificationService:
    def send_webhook(self, url: str, data: dict):
        try:
            print(f"Sending webhook to {url}...")
            response = requests.post(url, json=data, timeout=10)
            response.raise_for_status()
            print("Webhook sent successfully.")
        except Exception as e:
            print(f"Failed to send webhook: {e}")

    def send_email(self, to_email: str, subject: str, body: str):
        smtp_server = os.getenv("SMTP_SERVER")
        smtp_port = os.getenv("SMTP_PORT")
        smtp_username = os.getenv("SMTP_USERNAME")
        smtp_password = os.getenv("SMTP_PASSWORD")
        from_email = os.getenv("SMTP_FROM_EMAIL")

        if not all([smtp_server, smtp_port, smtp_username, smtp_password, from_email]):
            print("SMTP configuration missing. Skipping email notification.")
            return

        try:
            print(f"Sending email to {to_email}...")
            msg = MIMEMultipart()
            msg['From'] = from_email
            msg['To'] = to_email
            msg['Subject'] = subject

            msg.attach(MIMEText(body, 'plain'))

            with smtplib.SMTP(smtp_server, int(smtp_port)) as server:
                server.starttls()
                server.login(smtp_username, smtp_password)
                server.send_message(msg)
            
            print(f"Email sent successfully to {to_email}")
        except Exception as e:
            print(f"Failed to send email: {e}")

