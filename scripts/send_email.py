import smtplib
from email.mime.text import MIMEText
from pathlib import Path
import os

report_html = Path("results/html/index.html").read_text()

msg = MIMEText(report_html, "html")
msg["Subject"] = "JMeter Performance Report"
msg["From"] = os.environ["EMAIL_USERNAME"]
msg["To"] = os.environ["TO_EMAIL"]

with smtplib.SMTP(os.environ["SMTP_SERVER"], int(os.environ["SMTP_PORT"])) as server:
    server.starttls()
    server.login(os.environ["EMAIL_USERNAME"], os.environ["EMAIL_PASSWORD"])
    server.send_message(msg)

print("Email sent")
