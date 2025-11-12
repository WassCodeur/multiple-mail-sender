import smtplib, ssl, os
from email.mime.text import MIMEText
from typing import Dict, List, Optional
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from pydantic import BaseModel
from render_html import render_email_template
from logging import basicConfig, getLogger, INFO

basicConfig(level=INFO)
logger = getLogger(__name__)

app = FastAPI()
load_dotenv()


app.mount("/static", StaticFiles(directory="static"),  name="static")

templates = Jinja2Templates("templates")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = os.getenv("SMTP_PORT")
EMAIL_PASS = os.getenv("EMAIL_PASS")
msg = MIMEMultipart("alternative")

class EmailModel(BaseModel):
  """
  Model representing the structure of an email.
  """
  subject: str
  messageHTML: str
  messagePlainText: str
  signature: str
  manualEmails: str = None
  Recipients: List[Dict]
  logoBase64: str = None
  socialLinks: List[Dict] = None


def email_format(email_from, email_to, html_msg, plaintext_msg, subject ):
    """
    Formats the email message.
    Arguments:
        email_from (str): The sender's email address.
        email_to (str): The recipient's email address.
        html_msg (str): The HTML content of the email.
        plaintext_msg (str): The plain text content of the email.
        subject (str): The subject of the email.
    Returns:
        MIMEMultipart: The formatted email message.
    """
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = email_from
    msg["To"] = email_to

    msg_part1 = MIMEText(plaintext_msg, "plain")
    msg_part2 = MIMEText(html_msg, "html")

    msg.attach(msg_part1)
    msg.attach(msg_part2)


    return msg
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """
    Renders the main HTML page.
    Arguments:
        request (Request): The incoming HTTP request.
    Returns:
        HTMLResponse: The rendered HTML page.
    """
    
    return templates.TemplateResponse(
        request=request,
        name="main.html",
        context={}
    )

@app.post("/sendemails")
def sendemails(emailModel: EmailModel):
    """
    Sends emails to the recipients specified in the emailModel.
    Arguments:
        emailModel (EmailModel): The model containing email details.
    """
    context = ssl.create_default_context()
    
    with smtplib.SMTP_SSL(host=SMTP_SERVER, port=SMTP_PORT, context=context) as server:
        for recipient in emailModel.Recipients:
           message = (emailModel.messageHTML).format(firstName=recipient['firstName'], lastName=recipient['lastName'])
           email_html = render_email_template(first_name=recipient['firstName'], last_name=recipient['lastName'], message=message, logo=emailModel.logoBase64)
           mail_plain_text = emailModel.messagePlainText
           msg = email_format(email_from=SENDER_EMAIL, email_to=recipient["email"], html_msg=email_html, plaintext_msg=mail_plain_text, subject=emailModel.subject)
           server.login(user=SENDER_EMAIL, password=EMAIL_PASS)
           try:
               server.sendmail(from_addr=SENDER_EMAIL, to_addrs=recipient["email"], msg=msg.as_string())
               logger.info(f"Email sent to {recipient['email']}")
           except Exception as e:
               logger.error(f"Failed to send email to {recipient['email']}: {e}")
    
    # TODO: add authentication and error handling
          
    return {"status": "Emails sent successfully"}

    

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)