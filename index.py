import os
import csv
from dotenv import load_dotenv
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

load_dotenv()

API_KEY = os.getenv("SENDGRID_API_KEY")

FROM_EMAIL = 'jonasmakart0913@gmail.com'

SUBJECT = "Hello {name}, a quick update"
BODY = """\
Hi {name},

This is an automated test email sent using Python and SendGrid.
I hope this lands in your inbox and not spam 😊

Best,
"""

sg = SendGridAPIClient(API_KEY)

# Load contacts from CSV
with open("contacts.csv", newline='', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    contacts = list(reader)

# Loop through contacts and send emails
for person in contacts:
    try:
        message = Mail(
            from_email=FROM_EMAIL,
            to_emails=person["email"],
            subject=SUBJECT.format(name=person["name"]),
            plain_text_content=BODY.format(name=person["name"])
        )
        response = sg.send(message)
        print(f"✅ Sent to {person['email']} (status {response.status_code})")
    except Exception as e:
        print(f"❌ Failed to send to {person['email']}: {e}")