from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Attachment, FileContent, FileName, FileType, Disposition
import base64
from dotenv import load_dotenv
import os

load_dotenv(override=True)
def send_email_with_attachment(
        to_email: str, subject: str, body: str, attachment_path:str
):
    from_email = "yingjia.liu.770@gmail.com"
    message = Mail(
        from_email=from_email,
        to_emails=to_email,
        subject=subject,
        html_content=body
    )

    with open(attachment_path, 'rb') as f:
        data = f.read()
    api_key = os.getenv('SENDGRID_API_KEY')
    print(api_key[:10] if api_key else None)
    if not api_key:
        raise RuntimeError(
            "SENDGRID_API_KEY not configured"
        )
    encoded = base64.b64encode(data).decode()
    attachment = Attachment(
        FileContent(encoded),
        FileName(attachment_path.split("/")[-1]),
        FileType('text/html'),
        Disposition('attachment')
    )

    message.attachment = attachment
    sg = SendGridAPIClient(api_key)
    sg.send(message)