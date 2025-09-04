# backend/app/api/tools.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import requests
from ..config import settings

router = APIRouter()

class CalendlyQuery(BaseModel):
    action: str = "list_event_types"  # or 'create' later
    duration_minutes: int | None = None

@router.post("/calendly")
def calendly_proxy(q: CalendlyQuery):
    """
    Lightweight Calendly proxy that uses configured API key.
    For production: implement OAuth flow and validate all inputs.
    """
    if not settings.CALENDLY_API_KEY:
        raise HTTPException(400, "Calendly not configured")
    headers = {"Authorization": f"Bearer {settings.CALENDLY_API_KEY}"}
    # example GET scheduled_event_types
    r = requests.get("https://api.calendly.com/scheduled_event_types", headers=headers, timeout=10)
    r.raise_for_status()
    return r.json()

class EmailRequest(BaseModel):
    to: str
    subject: str
    body: str
    send: bool = False

@router.post("/email")
def email_send(req: EmailRequest):
    """
    Draft/send email via server SMTP. By default drafts only unless send=True.
    """
    if req.send:
        import smtplib
        from email.message import EmailMessage
        if not all([settings.SMTP_HOST, settings.SMTP_USER, settings.SMTP_PASS, settings.EMAIL_FROM]):
            raise HTTPException(400, "SMTP not configured")
        msg = EmailMessage()
        msg["From"] = settings.EMAIL_FROM
        msg["To"] = req.to
        msg["Subject"] = req.subject
        msg.set_content(req.body)
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT, timeout=30) as s:
            s.starttls()
            s.login(settings.SMTP_USER, settings.SMTP_PASS)
            s.send_message(msg)
        return {"sent": True}
    else:
        return {"draft": req.dict()}
