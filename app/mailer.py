from app.config import HOST, USERNAME, PASSWORD, PORT, MailBody
from ssl import create_default_context
from email.mime.text import MIMEText
from smtplib import SMTP

def send_mail(data: dict | None = None):
    msg = MailBody(**data)

    message = MIMEText(msg.message, "html")
    message["From"] = USERNAME
    message["To"] = ", ".join(msg.to)
    message["Subject"] = msg.subject

    ctx = create_default_context()

    try:
        with SMTP(HOST, PORT) as server:
            server.ehlo()
            server.starttls(context=ctx)
            server.ehlo()
            server.login(USERNAME, PASSWORD)
            server.sendmail(
                USERNAME,
                msg.to,
                message.as_string()
            )

        print("EMAIL ENVIADO COM SUCESSO")
        return {"status": 200, "errors": None}

    except Exception as e:
        print("ERRO AO ENVIAR EMAIL:", e)
        raise e