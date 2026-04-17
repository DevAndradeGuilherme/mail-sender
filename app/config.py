import os
from dotenv import load_dotenv
from pydantic import BaseModel, EmailStr
from typing import List

load_dotenv()

HOST = os.environ.get("MAIL_HOST")
USERNAME = os.environ.get("MAIL_USERNAME")
PASSWORD = os.environ.get("MAIL_PASSWORD")
PORT = 587

class MailBody(BaseModel):
    subject: str
    message: str
    to: List[EmailStr]