from fastapi import FastAPI, BackgroundTasks
from app.config import MailBody
from app.mailer import send_mail

app = FastAPI()

@app.get("/")
def index():
    return {"status": "automação de email está rodando"}

@app.post("/enviar-email")
def schedule_mail(req: MailBody, tasks: BackgroundTasks):
    tasks.add_task(send_mail, req.dict())
    return {"status": 200, "message": "email agendado"}